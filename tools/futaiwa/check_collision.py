"""Bound the pointwise vertical error of the runtime subcolumns, including both sides of every edge."""
import json
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parents[2]
survey = root / "docs/progress/09.1-01/futaiwa/terrain"
with np.load(survey / "basin.npz") as data:
    corners = data["corners"].astype(float)
    path_distance = data["path_distance"]

a, b, c, d = corners.transpose(2, 0, 1)
route = np.genfromtxt(survey / "route.csv", delimiter=",", names=True)
masks = {"basin": np.ones(a.shape, bool), "path_distance_le_1_5m": path_distance <= 1.5}
for label, x, z in (("shoulder", 37.59, 75.86), ("gravel", 65.28, 85.85), ("shelf", 67.35, 86.5)):
    footprint = np.zeros_like(a, dtype=bool)
    footprint[int(z-.3):int(z+.3)+1, int(x-.3):int(x+.3)+1] = True
    masks[label + "_overlapping_cells"] = footprint

def height(u, v):
    if u >= v:
        return a + (b-a)*u + (d-b)*v
    return a + (d-c)*u + (c-a)*v

result = {}
for ix in range(32):
    for iz in range(32):
        mid = height((ix+.5)/32, (iz+.5)/32)
        solid = np.floor(mid * 256 + .5) / 256
        # NW-SE only crosses diagonal subcells. All clipped triangle extrema are at these vertices.
        for u in (ix/32, (ix+1)/32):
            for v in (iz/32, (iz+1)/32):
                visual = height(u,v)
                delta = solid - visual
                for label, mask in masks.items():
                    j,i = np.unravel_index(np.argmax(np.where(mask,np.abs(delta),-1)), a.shape)
                    if label not in result or abs(delta[j,i]) > abs(result[label]["collision_minus_surface_m"]):
                        result[label] = dict(cell_x=int(i), cell_z=int(j), subcolumn=[ix,iz],
                                             limit_x=i+u, limit_z=j+v, visual_y=visual[j,i],
                                             collision_y=solid[j,i], collision_minus_surface_m=delta[j,i])
print(json.dumps({"width":112,"length":128,"subcolumns_per_m":32,"y_units_per_m":256,
                  "route_m":route["s"][-1],"support_drop_m":route["support_y"][0]-route["support_y"][-1],
                  "pointwise_extrema":result}, indent=2))
