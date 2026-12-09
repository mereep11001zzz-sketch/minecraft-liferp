"""Render every page and decode every frame; make contact sheets for visual reading."""
from pathlib import Path
import argparse,hashlib,json,subprocess
from PIL import Image,ImageDraw
import fitz
from shore_inputs import HERE,DESIGN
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
    (HERE/'full-frame-check.json').write_text(json.dumps(dict(pdf_pages=page_records,films=films),indent=2)+'\n')
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('stage',type=Path);verify(parser.parse_args().stage)
