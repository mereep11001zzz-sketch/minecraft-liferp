"""Render every page and decode every frame; make contact sheets for visual reading."""
from pathlib import Path
import argparse,hashlib,json,subprocess
from PIL import Image,ImageDraw
import fitz
from shore_inputs import HERE,DESIGN

def check_source_and_navigation(doc):
    baseline = "3301c22bca498cd1b86d4e422cd4f809310d1ad0"
    path = 'docs/experience-design/owner-reviews/d02.pdf'
    data = subprocess.check_output(['git', 'show', f'{baseline}:{path}'], cwd=HERE)
    original = fitz.open(stream=data, filetype='pdf')
    updated = {1, 4, 5, 6}
    preserved = []
    for number, old_page in enumerate(original, start=1):
        if number in updated:
            continue
        new_page = doc[number - 1]
        def targets(page):
            return [(link['kind'], tuple(link['from']), link.get('page'), link.get('uri'))
                    for link in page.get_links()]
        if targets(old_page) != targets(new_page):
            raise ValueError(f'Changed links on preserved page {number}')
        matrix = fitz.Matrix(0.55, 0.55)
        if old_page.get_pixmap(matrix=matrix).samples != new_page.get_pixmap(matrix=matrix).samples:
            raise ValueError(f'Changed appearance on preserved page {number}')
        preserved.append(number)
    original.close()

    expected_images = {
        4: ['sand-offshore', 'sand-shoal', 'rock-offshore', 'rock-shoal'],
        5: ['sand-strike', 'sand-retreat', 'rock-strike', 'rock-retreat'],
        6: ['../d05-v/surface-r2/contact-pair'],
        98: ['river-before', 'river-after'],
        99: ['sand-hit', 'sand-after', 'rock-hit', 'rock-after'],
        100: ['sand-exit', 'rock-exit'],
        101: ['clock-000', 'clock-048', 'clock-093', 'clock-143', 'clock-192'],
        102: ['clock-125', 'clock-143', 'clock-153'],
        103: ['weather-clear', 'weather-cloud', 'weather-front'],
        104: ['sand-optical-base', 'sand-after', 'rock-optical-base', 'rock-after'],
        105: ['weather-baseline', 'weather-clear'],
    }
    originals = []
    for number, stems in expected_images.items():
        exported = {hashlib.sha256(doc.extract_image(item[0])['image']).hexdigest()
                    for item in doc[number - 1].get_images()}
        for stem in stems:
            name = stem + '.jpg'
            digest = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
            if digest not in exported:
                raise ValueError(f'Missing original image on page {number}: {name}')
            originals.append({'page': number, 'source': name, 'sha256': digest})

    links = [link for page in doc for link in page.get_links()]
    if any(link['kind'] == fitz.LINK_GOTO and not 0 <= link['page'] < len(doc) for link in links):
        raise ValueError('Internal destination out of range')
    return {'baseline': baseline, 'visually_and_navigationally_unchanged': preserved,
            'links': len(links), 'full_images_as_original_bytes': originals}

def verify(stage):
    stage.mkdir(parents=True,exist_ok=True)
    doc=fitz.open(HERE.parents[1]/'d02.pdf')
    page_records=[]
    for i,page in enumerate(doc):
        pix=page.get_pixmap(matrix=fitz.Matrix(.55,.55),alpha=False)
        im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        if i%12==0:sheet=Image.new('RGB',(4*260,3*200),'white');draw=ImageDraw.Draw(sheet)
        tile=im.copy();tile.thumbnail((253,175));col=i%4;row=(i%12)//4;sheet.paste(tile,(260*col,200*row));draw.text((260*col,200*row+175),str(i+1),fill='black')
        if i%12==11 or i==len(doc)-1:sheet.save(stage/f'pages-{i//12:02}.jpg')
        page_records.append(dict(page=i+1,pix_sha256=hashlib.sha256(pix.samples).hexdigest(),images=len(page.get_images()),width=round(page.rect.width),height=round(page.rect.height)))
    films=[]
    for path in sorted(DESIGN.glob('phase-02-*.mp4'))+sorted(HERE.glob('*.mp4')):
        probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration,width,height,r_frame_rate,nb_frames','-of','json',path]))['streams'][0]
        decoded=subprocess.check_output(['ffmpeg','-v','error','-i',path,'-map','0:v:0','-vf','scale=160:-2','-f','framemd5','-']).decode().splitlines()
        frames=[row for row in decoded if row and not row.startswith('#')]
        if len(frames)!=int(probe['nb_frames']):raise RuntimeError(f'Incomplete video decode {path}')
        thumbs=subprocess.check_output(['ffmpeg','-v','error','-i',path,'-vf','scale=160:90','-f','rawvideo','-pix_fmt','rgb24','-'])
        w,h=160,90;tiles=min(len(frames),20)
        grid=Image.new('RGB',(5*w,((tiles+4)//5)*(h+16)),'white');draw=ImageDraw.Draw(grid)
        for j in range(tiles):
            k=round(j*(len(frames)-1)/(tiles-1));start=w*h*3*k
            frame=Image.frombytes('RGB',(w,h),thumbs[start:start+w*h*3]);x=(j%5)*w;y=(j//5)*(h+16);grid.paste(frame,(x,y));draw.text((x,y+h),f'{k}',fill='black')
        grid.save(stage/(path.stem+'.jpg'))
        films.append(dict(path=str(path.relative_to(DESIGN)),**probe,decoded_frames=len(frames),decoded_sha256=hashlib.sha256('\n'.join(frames).encode()).hexdigest()))
    (HERE/'full-frame-check.json').write_text(json.dumps(dict(pdf_pages=page_records,films=films,source_check=check_source_and_navigation(doc)),indent=2)+'\n')
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('stage',type=Path);verify(parser.parse_args().stage)
