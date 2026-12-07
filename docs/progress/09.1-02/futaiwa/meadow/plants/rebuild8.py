"""Rebuild and independently verify plant geometry with the design inputs bundled in this review."""
from pathlib import Path
import argparse,hashlib,sys,subprocess,tempfile
import numpy as np
HERE=Path(__file__).resolve().parent
FILES=['eco3/floor/output/floor-fields.npz','forest7/floor/generated/diagnostic-fields.npz','palette/clean-run/wash-prepared/earth/basin.npz','palette/clean-run/wash-prepared/earth/route.csv','form4/wood/wood-record.json']
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--specimens',action='store_true');args=p.parse_args()
 out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(prefix='futaiwa-inputs-') as folder,np.load(HERE/'source-inputs.npz',allow_pickle=False) as src:
  work=Path(folder)
  for i,name in enumerate(FILES):
   path=work/name;path.parent.mkdir(parents=True,exist_ok=True);blob=src['f'+str(i)].tobytes()
   if hashlib.sha256(blob).hexdigest()!=str(src['hash'+str(i)]):raise ValueError('Unexpected member '+name)
   path.write_bytes(blob)
  for tool in ['generate8.py','verify8.py']+(['specimens8.py'] if args.specimens else []):
   subprocess.run([sys.executable,str(HERE/tool),'--work',str(work),'--out',str(out)],check=True)
  expected=HERE/'generated/reproduction-check.json'
  if expected.exists():
   import json
   for name,sha in json.loads(expected.read_text())['full_file_sha256'].items():
    with open(out/name,'rb')as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
    if actual!=sha:raise ValueError('Different regenerated geometry '+name)
if __name__=='__main__':main()
