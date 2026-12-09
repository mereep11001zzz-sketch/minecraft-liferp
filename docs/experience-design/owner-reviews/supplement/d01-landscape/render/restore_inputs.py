"""Restore the archived source arrays through the repository's verified entry points."""
from pathlib import Path
import argparse
import subprocess
import sys

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[5]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    out=args.output.resolve()
    base=REPO/'docs/progress/09.1-02/futaiwa'
    tasks=[
       [base/'joins-base/github-geometry/restore_f7.py','--out',out/'parents'],
       [REPO/'tools/futaiwa/prepare_meadow.py','--out',out/'plants'],
       [base/'joins-base/assemble_adopted.py',out/'parents/F7_SCENE',out/'parents/BASE_RUN',out/'plants',out/'geometry']
    ]
    for task in tasks:
        subprocess.run([sys.executable,*map(str,task)],check=True)

if __name__=='__main__':main()
