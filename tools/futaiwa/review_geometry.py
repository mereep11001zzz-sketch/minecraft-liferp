"""Export the reviewed tree geometry with the original atlas, vertex attributes and UV scale."""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from prepare_meadow import DESIGN, read_json

REVIEW = DESIGN / "review"
sys.path[:0] = [str(REVIEW / "revision-4/source"), str(DESIGN / "joins-base/joins")]
import figures as trunks
import repair
from thickness import inner_groups

sys.path.insert(0, str(REVIEW / "revision-2/source"))
from finish import finish
from surface import world_fields


def gpu_rows(rows):
    return np.column_stack((rows, rows[:, 3:8])).astype("<f4", copy=False)


def map_section(ring, v, u0):
    widths = np.linalg.norm(np.roll(ring, -1, axis=0) - ring, axis=1)
    return np.column_stack((u0 + np.r_[0, np.cumsum(widths)] / 4, np.full(5, v)))


def bark_rows(points, uv, source):
    rows = np.tile(source, (points.size // 3, 1))
    rows[:, :3] = points.reshape(-1, 3)
    rows[:, 6:8] = np.asarray(uv).reshape(-1, 2)
    repair.recompute(rows, np.ones(len(rows), dtype=bool))
    return rows


def leader_rows(rings, original):
    """Unwrap each successive band at the archived 4 m/tile, with one shared UV seam."""
    first = original.reshape(4, 6, 15)
    # Match every corner of the adjoining authored band exactly at the lower seam.
    lower = np.vstack((first[:, 0, 6:8], first[-1, 5, 6:8]))
    v = lower[0, 1]
    coords = []
    for bottom, top in zip(rings, rings[1:]):
        v -= np.linalg.norm(top.mean(0) - bottom.mean(0)) / 4
        upper = map_section(top, v, lower[0, 0])
        for j in range(4):
            k = j + 1
            coords.extend((lower[j], upper[j], upper[k], lower[j], upper[k], lower[k]))
        lower = upper
    coords.extend(rings[-1][[0,1,2,0,2,3]][:, [0,2]] / 4)
    return bark_rows(trunks.profile_strip(rings), coords, original[0])


def prism_rows(prisms, source):
    groups = []
    for prism in prisms.reshape(-1, 12, 3, 3):
        bottom, top = [prism[i:i+2].reshape(6,3)[[0,1,2,5]] for i in (0,2)]
        distance = np.linalg.norm(top.mean(0) - bottom.mean(0))
        lo = map_section(bottom, 0, source[6])
        hi = map_section(top, -distance/4, source[6])
        uv = []
        for ring in (bottom, top):
            u = ring[1]-ring[0]
            w = ring[3]-ring[0]
            basis = np.column_stack((u/np.linalg.norm(u), w/np.linalg.norm(w)))
            uv.extend(((ring-ring[0]) @ basis / 4)[[0,1,2,0,2,3]])
        for j in range(4):
            k = j+1
            uv.extend((lo[j],lo[k],hi[k],lo[j],hi[k],hi[j]))
        groups.append(bark_rows(prism, uv, source))
    return np.concatenate(groups)


def close_metrics(actual, reference):
    if isinstance(reference, dict):
        for key, value in reference.items():
            close_metrics(actual[key], value)
    else:
        np.testing.assert_allclose(actual, reference, rtol=1e-5, atol=1e-5)


def write_wood(out, wood, trees, basin, interval):
    config = read_json(REVIEW / "source/scene.json")
    widths = read_json(REVIEW / "revision-4/source/widths.json")
    reference = read_json(REVIEW / "revision-4/metrics.json")
    indices, joined, varied = [], [], []
    for key in sorted(set(config["veterans"]) | set(widths)):
        tree = trees[key]
        idx = trunks.tree_rows(wood, tree, *interval["replace_rows"])
        original = wood[idx]
        indices.append(idx)
        rows = original
        if key in config["veterans"]:
            height = lambda x,z: trunks.ground_height(basin, x, z)
            old, rings, designed, stats = trunks.repair_leader(
                tree, key, original, config, height, repair, world=True)
            close_metrics(stats, reference["connections"][key])
            i, j = stats["segment_indices"]
            segments = original.reshape(-1,24,15)
            rows = np.concatenate((np.delete(segments,[i,j],axis=0).reshape(-1,15),
                                   prism_rows(np.concatenate((old[:48],old[60:])), segments[i,0]),
                                   leader_rows(rings, segments[i])))
            np.testing.assert_array_equal(rows[:,:3], designed.reshape(-1,3))
        joined.append(rows)
        rows = original
        if key in widths:
            xyz, stats = trunks.vary(tree, original[:,:3], widths[key], basin, repair)
            close_metrics(stats[1], reference["widths"][key]["after"])
            rows = original.copy()
            changed = (rows[:,:3] != xyz).any(1)
            rows[:,:3] = xyz
            if changed.any():
                repair.recompute(rows, changed)
        varied.append(rows)
    idx = np.concatenate(indices)
    common = np.ones(len(wood), dtype=bool)
    common[idx] = False
    assert np.count_nonzero(~common) == len(idx)
    idx.astype("<i4").tofile(out / "wood-original.indices")
    for name, rows in (("wood",wood[common]), ("wood-original",wood[idx]),
                       ("wood-joined",np.concatenate(joined)), ("wood-widths",np.concatenate(varied))):
        gpu_rows(rows).tofile(out / (name+".mesh"))


def write_review(out, scene, plants):
    wood = np.load(scene / "wood.npy", mmap_mode="r")
    trees = json.loads(np.load(DESIGN / "meadow/plants/source-inputs-delta.npz")["f4"].tobytes())["objects"]
    basin = dict(np.load(DESIGN.parents[1] / "09.1-01/futaiwa/terrain/basin.npz"))
    interval = read_json(DESIGN / "foot/wood/model/interval.json")
    write_wood(out, wood, trees, basin, interval)
    reference = read_json(REVIEW / "revision-3/metrics.json")
    with (out/"leaves-M.mesh").open("wb") as modest, (out/"leaves-H.mesh").open("wb") as heavy:
        def emit(level, source, points, rotation):
            rows = source.copy()
            rows[:,:3] = points.reshape(-1,3)
            rows[:,3:6] = source[:,3:6] @ rotation.T
            gpu_rows(rows).tofile((modest,heavy)[level])
        _, counts = inner_groups(wood, trees, interval, emit)
        totals = reference["additional_terminals"]
        assert counts == [totals["M"], totals["H"]-totals["M"]]
        tri = reference["triangles"]
        assert modest.tell() == (tri["M"]-tri["A"])*240 and heavy.tell() == (tri["H"]-tri["M"])*240
    roles = np.load(DESIGN / "materials/edge-fields.npz")["code"]
    forest = dict(np.load(DESIGN / "materials/generated/fields.npz"))
    sites = read_json(REVIEW / "revision-2/source/settings.json")["sites"]
    with np.load(plants) as records:
        fields = world_fields(basin, roles, forest, records, sites)
        (before, after, _, _), counts = finish(basin, roles, records, fields, sites)
    assert counts == reference["changed_surface_texels"]
    # Store class selectors only. The game samples its existing material atlas.
    mask = np.where(after != before, after.astype(int)-233, 0).astype("uint8")
    assert np.max(mask) <= 4
    dest = out.parent / "textures"
    dest.mkdir(exist_ok=True)
    Image.fromarray(mask).save(dest / "finish.png")
