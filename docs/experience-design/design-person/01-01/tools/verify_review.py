#!/usr/bin/env python3
"""Verify the saved PDF, not only the HTML. Does not replace visual review."""
from pathlib import Path
from collections import Counter
import hashlib, json, re
import fitz
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]

def main():
    pdf = ROOT / 'review.pdf'
    doc = fitz.open(pdf)
    pages = json.loads((ROOT / 'page-map.json').read_text())['pages']
    candidates = json.loads((ROOT / 'candidates.json').read_text())['all_candidates']
    assert len(doc) == len(pages) == 30
    placements = 0
    page_checks = []
    for page, expected in zip(doc, pages):
        text = page.get_text()
        assert '採用未判定' in text and 'Blockbench未確認' in text
        assert f'{expected["page"]:02d} / P01-01-R1' in text
        infos = page.get_image_info(hashes=True, xrefs=True)
        expected_digests = Counter()
        for name in expected['figures']:
            im = Image.open(ROOT / name).convert('RGB')
            expected_digests[hashlib.md5(im.tobytes()).hexdigest()] += 1
        actual_digests = Counter(i['digest'].hex() for i in infos)
        assert actual_digests == expected_digests, f'image content mismatch p{page.number+1}'
        placements += len(infos)
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines', []):
                for span in line.get('spans', []):
                    r = fitz.Rect(span['bbox'])
                    assert r.x0 >= -0.1 and r.y0 >= -0.1 and r.x1 <= page.rect.width+0.1 and r.y1 <= page.rect.height+0.1, ('text outside page', page.number+1, span['text'])
        sizes = [(fitz.Rect(i['bbox']).width, fitz.Rect(i['bbox']).height) for i in infos]
        if 3 <= page.number+1 <= 8:
            assert max(s[0] for s in sizes)-min(s[0] for s in sizes) < 0.001
            assert max(s[1] for s in sizes)-min(s[1] for s in sizes) < 0.001
        if 10 <= page.number+1 <= 24:
            orthographic = [s for s,i in zip(sizes,infos) if (i['width'],i['height']) == (700,800)]
            assert len(orthographic) == 5
            assert all(abs(w-210)<0.001 and abs(h-240)<0.001 for w,h in orthographic)
            perspective = [s for s,i in zip(sizes,infos) if (i['width'],i['height']) == (1280,720)]
            assert len(perspective) == 2
            assert all(abs(w-222.6666667)<0.001 and abs(h-125.25)<0.001 for w,h in perspective)
        page_checks.append({'page':page.number+1,'image_placements':len(infos),'source_pixels_match':True,'footer_present':True,'text_inside_page':True})

    labels = [('身体高','height'),('目線高','eye_height'),('肩中心間','shoulder_center_span'),
              ('肩周り最大外幅','shoulder_outer_width'),('胸部外幅','chest_width'),('胸部奥行','chest_depth'),
              ('骨盤部外幅','pelvis_width'),('骨盤部奥行','pelvis_depth'),('腰部外幅','waist_width'),
              ('腰部奥行','waist_depth'),('上腕幅','upper_arm_width'),('太腿幅','thigh_width'),
              ('股関節高','hip_y'),('膝高','knee_y'),('肩から指先','arm_to_fingertip')]
    numeric_cells = 0
    for candidate, page in zip(candidates, list(doc)[9:24]):
        lines = page.get_text().splitlines()
        for label,key in labels:
            pos = lines.index(label)
            actual = [float(lines[pos+1]), float(lines[pos+2])]
            expected = [candidate['metrics_u'][key],candidate['metrics_m'][key]]
            assert abs(actual[0]-expected[0]) <= 0.000050001, (candidate['id'],key,'u')
            assert abs(actual[1]-expected[1]) <= 0.000005001, (candidate['id'],key,'m')
            numeric_cells += 2

    result = {'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),
              'pages':len(doc),'image_placements_verified':placements,
              'candidate_dimension_cells_verified':numeric_cells,
              'comparison_display_scale':'p03-p08: each image same physical size within page',
              'detail_orthographic_display_pt':[210,240],
              'detail_perspective_display_pt':[222.6666667,125.25],
              'page_checks':page_checks,
              'scope':'Saved PDF content and layout checks. Visual review is recorded in qa-pages-*.md. No adoption, Blockbench, or game-runtime verification.'}
    (ROOT/'pdf-content-check.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='page_checks'},ensure_ascii=False))

if __name__ == '__main__':
    main()
