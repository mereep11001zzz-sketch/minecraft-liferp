"""Inventory and decode the design-index PDFs and films after the final export."""
import csv
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import subprocess
import fitz

HERE=Path(__file__).resolve().parent
OWNER=HERE.parents[1]
DESIGN=OWNER.parent
BASE='3301c22bca498cd1b86d4e422cd4f809310d1ad0'

def main():
    records=[]
    pdfs=sorted(OWNER.glob('*.pdf'))+sorted(DESIGN.glob('phase-*-comparison.pdf'))
    for f in pdfs:
        page_links=0
        with fitz.open(f) as d:
            for i,p in enumerate(d):
                pix=p.get_pixmap(matrix=fitz.Matrix(.55,.55),alpha=False)
                assert pix.width>300 and pix.height>200,(f,i)
                assert max(pix.samples)-min(pix.samples)>30,(f,i)
                for link in p.get_links():
                    if link['kind']==fitz.LINK_GOTO:
                        assert 0<=link['page']<len(d),(f,i,link)
                        page_links+=1
            records.append([str(f.relative_to(DESIGN)),hashlib.sha256(f.read_bytes()).hexdigest(),'PDF',len(d),'','',page_links])
    for f in sorted(DESIGN.rglob('*.mp4')):
        probe=subprocess.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames,avg_frame_rate','-of','json',str(f)])
        video=json.loads(probe)['streams'][0]
        count=int(video['nb_read_frames']); rate=Fraction(video['avg_frame_rate'])
        subprocess.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',str(f),'-f','null','-'],check=True)
        records.append([str(f.relative_to(DESIGN)),hashlib.sha256(f.read_bytes()).hexdigest(),'MP4',count,str(rate),f'{float(count/rate):.3f}',''])
    with (HERE/'media-inventory.tsv').open('w',newline='') as file:
        writer=csv.writer(file,delimiter='\t',lineterminator='\n')
        writer.writerow(['file_from_experience_design','sha256','format','pages_or_frames','fps','seconds','internal_links_checked'])
        writer.writerows(records)
if __name__=='__main__':main()
