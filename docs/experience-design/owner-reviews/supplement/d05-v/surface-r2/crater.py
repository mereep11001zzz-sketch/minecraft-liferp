"""Separate D01 support proposal. It is deliberately not consumed by the active R2 scene."""
from pathlib import Path
import argparse
import inspect
import sys
import numpy as np
from PIL import Image
import render as r

HERE=Path(__file__).resolve().parent

def make(work):
    src=work/'volcano'
    sys.path.insert(0,str(src))
    import study
    # Recover the exact pre-tributary height from the named source assignment, including seed 21.
    before,sep,_=inspect.getsource(study).partition('land=np.where(side,')
    if not sep:raise ValueError('Unexpected volcano source version.')
    code={'__file__':str(src/'study.py')}
    exec(compile(before,str(src/'study.py'),'exec'),code)
    old=study.land; natural=code['land']
    assert np.max(np.abs(old[~study.side]-natural[~study.side]))==0
    # Restrict this proposal to the remote crater. Near the channel keep its existing floor.
    region=r.unit_interval((study.z-19.)/9.)*r.unit_interval((60.-study.z)/11.)
    away=r.unit_interval((study.wd-1.4)/2.8)
    candidate=old+region*away*(natural-old)
    assert np.array_equal(candidate[study.z<19.],old[study.z<19.])
    study.land=candidate
    skin=r.render_land(study);color=r.terrain(study,skin)
    r.draw(src,skin,color,0,0,work/'separate-proposal.jpg',np.zeros_like(old,dtype='uint8'))
    study.land=old
    pair=Image.new('RGB',(1920,519),'#eeeae4')
    for i,path in enumerate([HERE/'fixed-basin.jpg',work/'separate-proposal.jpg']):
        pair.paste(Image.open(path).resize((958,519),Image.Resampling.LANCZOS),(962*i,0))
    pair.save(HERE/'crater-proposal.jpg',quality=91,subsampling=0,optimize=True)
    row=int((40.+20)*16)
    xs=study.x[row]
    selection=(xs>=-5)&(xs<=15)
    np.savetxt(HERE/'crater-z40.csv',np.column_stack([xs[selection],old[row,selection],candidate[row,selection]]),
               delimiter=',',fmt='%.5f',header='x_m,old_y_m,separate_proposal_y_m',comments='')
    delta=candidate-old; largest=np.unravel_index(np.argmax(delta),delta.shape)
    print('Largest full-field difference (m; x,y,z)',delta[largest],study.x[largest],candidate[largest],study.z[largest])
    print('Largest Z40 difference (m)',delta[row,selection].max(),'at x',xs[selection][delta[row,selection].argmax()])

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('rendered',type=Path)
    make(ap.parse_args().rendered.resolve())
