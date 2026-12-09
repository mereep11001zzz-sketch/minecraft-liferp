"""Check the saved D01 page register against current source and capture records."""
from io import BytesIO
from pathlib import Path
import hashlib
import json

import fitz
from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]


def read(relative):
    return json.loads((HERE / relative).read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rgb_hash(data):
    with Image.open(BytesIO(data)) as image:
        return hashlib.sha256(image.convert('RGB').tobytes()).hexdigest()


def main():
    register = read('book.json')
    render = read('render/render-verification.json')
    flora = read('flora/media-manifest.json')
    snapshot = read('render/final-input-snapshot.json')
    scenes = read('render/scene-manifest.json')
    require(render['source_inputs_unchanged'], 'Render inputs changed')
    require('pending_revision' not in render, 'Render revision remains pending')
    for relative, expected in snapshot.items():
        require(sha(HERE / relative) == expected, 'Input hash differs ' + relative)
    camera_pairs = []
    for manifest in ['render/shot-manifest.json', 'render/registered-shot-manifest.json']:
        shots = read(manifest)
        for name, old in shots.items():
            if not name.endswith('-old.jpg'):
                continue
            new_name = name.replace('-old.jpg', '-new.jpg')
            require(new_name in shots, 'Missing new comparison ' + new_name)
            new = shots[new_name]
            for field in ['eye_m', 'target_m', 'hfov_deg', 'width', 'height', 'mode', 'flat_normals']:
                require(old[field] == new[field], 'Comparison condition differs ' + name + '/' + field)
            camera_pairs.append({'old': name, 'new': new_name, 'same_camera_and_mode': True})
    for name, expected in flora['models'].items():
        require(sha(HERE / 'flora' / (name + '.bbmodel')) == expected, 'Flora hash differs ' + name)

    render_images = {row['filename']: row for row in render['images']}
    for name, record in render_images.items():
        require(sha(HERE / 'render' / name) == record['sha256'], 'Rendered image differs ' + name)
    for name, record in flora['images'].items():
        require(sha(HERE / 'flora' / name) == record['sha256'], 'Flora image differs ' + name)
        require(record['inputs_match_current_files'], 'Flora capture inputs differ ' + name)

    for source in read('baseline.json')['sources']:
        require(sha(REPO / source['path']) == source['sha256'], 'Retained source differs ' + source['path'])
    history_pdf = HERE.parents[1] / 'history/d01-a3666fb.pdf'
    require(sha(history_pdf) == sha(HERE.parents[1] / 'd01.pdf'), '49-page history differs')

    scene_checks = {}
    for name, scene in scenes.items():
        if not name.endswith('-new'):
            continue
        for relative, expected in scene['source_code_hashes'].items():
            require(expected == snapshot[relative], 'Scene input differs ' + name + '/' + relative)
        for tree in scene['tree_instances']:
            require(tree['model'].startswith('flora/'), 'Unregistered new tree source')
            require(sha(HERE / tree['model']) == tree['model_sha256'], 'Tree instance source differs')
            require(tree['scale'] == 1 and tree['leaf_uv_scale'] == 1, 'Tree scale or leaf UV differs')
        scene_checks[name] = {
            'geometry_sha256': scene['geometry_sha256'],
            'tree_count': len(scene['tree_instances']),
            'new_model_hashes_match': True,
            'instance_scale': 1,
            'leaf_uv_scale': 1,
            'retained_parts': ['C original plants and materials', 'J lower root in registered ridge pine'],
        }

    pages = []
    for number, entry in enumerate(register['pages'], 1):
        images = entry.get('images', [entry['image']] if 'image' in entry else [])
        records = []
        for relative in images:
            path = HERE / relative
            require(path.is_file(), 'Missing page image ' + relative)
            record = {'file': relative, 'sha256': sha(path)}
            if relative.startswith('render/'):
                capture = render_images[path.name]
                record['capture_manifest'] = capture['metadata_source']
                record['comparison_status'] = capture['role']
                record['source_hashes_checked'] = True
            elif relative.startswith('flora/'):
                capture = flora['images'][path.name]
                record['capture_manifest'] = 'flora/' + capture['capture_record']
                record['comparison_status'] = capture['adoption']
                record['source_hashes_checked'] = capture['inputs_match_current_files']
            else:
                record['capture_manifest'] = 'terrain/section-check.json'
                record['comparison_status'] = 'visible land and retained support, candidate adoption pending'
                record['current_terrain_npz_sha256'] = sha(HERE / 'terrain/futaiwa-new.npz')
            records.append(record)
        pages.append({
            'page': number, 'title': entry['title'],
            'status': entry.get('status', '設計見本・採用待ち'),
            'images': records,
            'whole_frame_scope': 'foreground, subject, terrain and vegetation in background',
            'old_content_role': 'labelled old comparison, retained C/J, and young-pine reference only',
        })

    video_path = HERE / 'render/landscape-lateral.mp4'
    require(sha(video_path) == render['video']['sha256'], 'Video differs from verified capture')
    require(render['video']['decoded_frames'] == 240, 'Video frame count differs')
    result = {
        'base_commit': register['baseline'],
        'page_count': len(pages),
        'retained_source_hashes_match': True,
        'capture_inputs_match': True,
        'new_scenes': scene_checks,
        'comparison_pairs': camera_pairs,
        'pages': pages,
        'draft_pages': [row['page'] for row in pages if '下書き' in row['status']],
        'video': {'file': 'render/landscape-lateral.mp4', **render['video']},
        'runtime_verification': 'pending',
        'adoption': 'pending',
    }
    (HERE / 'page-audit.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')

    pdf_path = HERE.parents[1] / 'd01-landscape.pdf'
    pdf = fitz.open(pdf_path)
    require(len(pdf) == len(pages), 'PDF page count differs')
    require(len(pdf.get_toc()) == len(pages), 'PDF contents count differs')
    page_checks = []
    for index, page in enumerate(pdf):
        text = page.get_text()
        require('\ufffd' not in text, 'Invalid text glyph on page ' + str(index + 1))
        required_images = pages[index]['images']
        embedded = page.get_images(full=True)
        require(len(embedded) == len(required_images), 'PDF image count differs on page ' + str(index + 1))
        embedded_rgb = [rgb_hash(pdf.extract_image(item[0])['image']) for item in embedded]
        for record in required_images:
            require(rgb_hash((HERE / record['file']).read_bytes()) in embedded_rgb,
                    'PDF embeds a different image on page ' + str(index + 1))
        page_checks.append({'page': index + 1, 'embedded_images_match': True,
                            'text_glyphs_checked': True, 'links': len(page.get_links())})
    visual_path = HERE / 'visual-review.json'
    visual = json.loads(visual_path.read_text()) if visual_path.exists() else {'status': 'pending'}
    if visual.get('status') == 'reviewed':
        require(visual['pdf_sha256'] == sha(pdf_path), 'Visual review is for another PDF')
        require(visual['pages_reviewed'] == list(range(1, len(pages) + 1)), 'Visual page review incomplete')
    verification = {'pdf': '../../d01-landscape.pdf', 'sha256': sha(pdf_path),
                    'bytes': pdf_path.stat().st_size, 'pages': len(pdf),
                    'source_image_pixels_match': True, 'checks': page_checks, 'visual_review': visual}
    (HERE / 'pdf-verification.json').write_text(json.dumps(verification, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'pages': len(pages), 'draft_pages': result['draft_pages'],
                      'video_frames': render['video']['decoded_frames'],
                      'visual_review': visual.get('status')}, ensure_ascii=False))


if __name__ == '__main__':
    main()
