"""Measure a recorded trial against the two relief triangles under the actual player's footprint."""
import csv
import json
import math
import sys
from pathlib import Path
import numpy as np

def height(corners, u, v):
    a,b,c,d = corners
    return a+(b-a)*u+(d-b)*v if u>=v else a+(d-c)*u+(c-a)*v

def footprint(x, z, terrain, water):
    top = -math.inf
    wet = False
    for j in range(math.floor(z-.3), math.ceil(z+.3)):
        for i in range(math.floor(x-.3), math.ceil(x+.3)):
            u0,u1 = max(0,x-.3-i), min(1,x+.3-i)
            v0,v1 = max(0,z-.3-j), min(1,z+.3-j)
            points = [(u,v) for u in (u0,u1) for v in (v0,v1)]
            t0,t1 = max(u0,v0),min(u1,v1)
            if t0<=t1: points.extend(((t0,t0),(t1,t1)))
            h = terrain[j,i]
            w = water[j:j+2,i:i+2].ravel()
            water_face = np.isfinite(w).all() and np.max(w-h)>.01
            for u,v in points:
                y = height(h,u,v)
                top = max(top,y)
                wet |= bool(water_face and height(w,u,v)-y>.005)
    return top,wet

def main():
    rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
    with np.load(Path(__file__).resolve().parents[2] / "docs/progress/09.1-01/futaiwa/terrain/basin.npz") as basin:
        terrain, water = basin["corners"].astype(float), basin["water"].astype(float)
    observed = []
    for row in rows:
        x,y,z = [float(row[k]) for k in ("x","feet_y","z")]
        top,wet = footprint(x,z,terrain,water)
        observed.append((y-top,wet))
    diffs = np.array([item[0] for item in observed])
    maximum = int(np.abs(diffs).argmax())
    flags = ("jump","sprint","sneak","auto_jump")
    print(json.dumps(dict(ticks=len(rows), duration_s=(int(rows[-1]["utc_ms"])-int(rows[0]["utc_ms"]))/1000,
                          flag_ticks={k:sum(r[k]=="true" for r in rows) for k in flags},
                          wet_footprint_ticks=sum(v for _,v in observed),
                          airborne_ticks=sum(r["on_ground"]=="false" for r in rows),
                          support_delta_min_m=diffs.min(), support_delta_max_m=diffs.max(),
                          peak=rows[maximum],
                          largest_tick_eye_delta_m=max(abs(np.diff([float(r["eye_y"]) for r in rows])))),indent=2))

if __name__=="__main__":
    main()
