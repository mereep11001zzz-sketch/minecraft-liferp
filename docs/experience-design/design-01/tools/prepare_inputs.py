"""Recover adopted C inputs from committed sources without editing those sources."""
from pathlib import Path
import hashlib,importlib.util,os,shutil,subprocess,sys,tempfile
import numpy as np
HERE=Path(__file__).resolve().parent;OUT=HERE.parent;REPO=OUT.parents[2]
WORK=Path(os.environ.get('P01_WORK',str(REPO/'build/design01-work')))
TERRAIN=REPO/'docs/progress/09.1-01/futaiwa/terrain'
TEMPLATES=REPO/'docs/progress/09.1-02/futaiwa/meadow/plants'

def main():
    WORK.mkdir(parents=True,exist_ok=True)
    # Exact fixed comparison tiles are already in this publication.
    tiles=WORK/'minecraft-materials/tiles-256';tiles.mkdir(parents=True,exist_ok=True)
    for p in (OUT/'materials/repeat256').glob('*.png'):shutil.copyfile(p,tiles/p.name)
    target=WORK/'adopted-meadow'
    with tempfile.TemporaryDirectory(prefix='p01-adopted-c-') as folder:
        kit=Path(folder)/'plants';shutil.copytree(TEMPLATES,kit)
        with np.load(kit/'source-inputs-delta.npz',allow_pickle=False) as d:inputs=dict(d)
        for i,name,expected in [(2,'basin.npz','de911c27d835f0a31386b010935ce33e405f361a477fe5d0506f36317341c90a'),(3,'route.csv','86a198f788246ce91f4dd7565c3b523a5bcfbe7a8ee875e9d1e404bb371ad49e')]:
            blob=(TERRAIN/name).read_bytes()
            if hashlib.sha256(blob).hexdigest()!=expected:raise ValueError('Adopted source differs: '+name)
            inputs[f'f{i}']=np.frombuffer(blob,dtype=np.uint8);inputs[f'hash{i}']=expected
        np.savez(kit/'source-inputs.npz',**inputs)
        subprocess.run([sys.executable,str(kit/'rebuild8.py'),'--out',str(target)],check=True)
        sys.path.insert(0,str(kit));from plants8 import apply_atlas
        rgba=apply_atlas(np.empty((0,64,64,4),dtype=np.uint8))[205:216]
        if hashlib.sha256(rgba.tobytes()).hexdigest()!='c7c347cb15c214540caecb422c68d80312835c06a4e5efb1ea4ba092ab64550d':raise ValueError('Adopted C material mismatch')
        np.save(target/'plant-rgba.npy',rgba)
    print('Prepared exact adopted C and fixed native comparison tiles in '+str(WORK))

if __name__=='__main__':main()
