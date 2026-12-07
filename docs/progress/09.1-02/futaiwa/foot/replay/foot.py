"""Recreate the T076-121 design surface from the three portable source files; no game libraries."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,tempfile
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',required=True,type=Path)
    args=parser.parse_args();kit=Path(__file__).resolve().parents[1];src=kit/'inputs';dst=args.out.resolve();dst.mkdir(parents=True,exist_ok=True)
    original=json.loads((kit/'data/replay-inputs.json').read_text());assert [name for name,x in original['inputs'].items() if sha(src/name)!=x]==[]
    subprocess.run([sys.executable,str(kit/'wood/build.py'),'--archive',str(src/'J-tree.npy'),'--record',str(src/'T076-121.json'),'--basin',str(src/'basin.npz'),'--out',str(dst)],check=True)
    for f in ['foot.npy','body.npy']:
        assert sha(dst/f)==original['expected_result'][f],f
    print('Local joint and tree-body meshes exactly reproduced.')
if __name__=='__main__':main()
