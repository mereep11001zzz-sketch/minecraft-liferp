"""Read the trial JAR's geometry back and compare the actual five bare stems to the review views."""
import argparse
import hashlib
from pathlib import Path
import io
import json
from zipfile import ZipFile

import numpy as np
from PIL import Image

from prepare_meadow import DESIGN, read_json
from review_geometry import REVIEW, trunks, repair, inner_groups
from render import camera, layer


def check(jar):
    config = read_json(REVIEW/"source/scene.json")
    widths = read_json(REVIEW/"revision-4/source/widths.json")
    ref = read_json(REVIEW/"revision-4/metrics.json")
    records = json.loads(np.load(DESIGN/"meadow/plants/source-inputs-delta.npz")["f4"].tobytes())["objects"]
    basin = dict(np.load(DESIGN.parents[1]/"09.1-01/futaiwa/terrain/basin.npz"))
    images = REVIEW/"revision-4/images"
    results = {}
    def view(xyz, eye, target, size, fov, name):
        cam = camera(eye,target,{**config,"size":size,"vfov":fov},2)
        layer(cam, xyz.astype("f4"), np.full(len(xyz),9,"i2"))
        reference = np.array(Image.open(images/name).convert("RGB"))
        diff = np.abs(reference.astype(int)-cam["col"])
        results[name] = dict(pixels_differ=int(np.any(diff,axis=2).sum()), maximum_rgb=int(diff.max()))
        # Floating-point matrix evaluation on different CPU backends can shift an edge by a pixel.
        assert results[name]["pixels_differ"] <= 8, (name, results[name])
    def mesh(archive,name):
        rows = np.frombuffer(archive.read("assets/liferp/basin/"+name+".mesh"),"<f4").reshape(-1,20)
        assert np.isfinite(rows).all() and np.array_equal(rows[:,3:8],rows[:,15:20])
        return rows[:,:15]
    with ZipFile(jar) as archive:
        assert archive.testzip() is None
        original, joined, varied = [mesh(archive,"wood-"+label) for label in ("original","joined","widths")]
        o = j = 0
        for key in sorted(set(config["veterans"]) | set(widths)):
            tree=records[key]
            origin=np.array(tree["origin"])
            n=24*len(tree["segments"])
            src=original[o:o+n]
            after_n=n
            if key in config["veterans"]:
                height=lambda x,z: trunks.ground_height(basin,x,z)
                groups,pivot,stats=trunks.repair_leader(tree,key,src,config,height,repair)
                after_n=3*stats["triangles"][1]
                candidate=joined[j:j+after_n,:3].reshape(-1,3,3)-origin
                np.testing.assert_array_equal(candidate,groups[1])
                # Twelve side bands and just the terminal two triangles.
                end=j+after_n-6
                bands=joined[end-12*24:end].reshape(12,4,6,15)
                original_seam=src.reshape(-1,4,6,15)[stats["segment_indices"][0]]
                np.testing.assert_array_equal(bands[0,:,[0,5],6:8].transpose(1,0,2),
                                              original_seam[:,[0,5],6:8])
                np.testing.assert_array_equal(bands[:-1,:,[1,2],:3],bands[1:,:,[0,5],:3])
                np.testing.assert_array_equal(bands[:-1,:,[1,2],6:8],bands[1:,:,[0,5],6:8])
                assert (bands[:,:,1,7] < bands[:,:,0,7]).all()
                for axis_name,axis in (("front",np.array([0.,0.,1.])),("oblique",np.array([.70710678,0,.70710678]))):
                    for zoom in ("whole","detail"):
                        target=np.array([0.,6.8,0.]) if zoom=="whole" else pivot+np.array([0.,-.15,0.])
                        eye=target+axis*(22.5 if zoom=="whole" else 3.5)
                        for label,xyz in (("before",groups[0]),("after",candidate)):
                            view(xyz,eye,target,[442,550],46 if zoom=="whole" else 48,
                                 f"{key}-{axis_name}-{zoom}-{label}.png")
            else:
                np.testing.assert_array_equal(joined[j:j+n],src)
            if key in widths:
                xyz,_=trunks.vary(tree,src[:,:3],widths[key],basin,repair)
                np.testing.assert_array_equal(varied[o:o+n,:3],xyz)
                old=src.reshape(-1,4,6,15)
                new=varied[o:o+n].reshape(-1,4,6,15)
                for left,right in ((0,5),(1,2)):
                    def density(sides):
                        width=np.linalg.norm(sides[:,:,right,:3]-sides[:,:,left,:3],axis=2)
                        return (sides[:,:,right,6]-sides[:,:,left,6])/width
                    np.testing.assert_allclose(density(new),density(old),atol=2e-5,rtol=2e-5)
                for label,xyz in (("before",src[:,:3]),("after",varied[o:o+n,:3])):
                    view((xyz-origin).reshape(-1,3,3),[2,3.6,10.8],[0,3.6,0],[470,500],46,
                         f"{key}-width-{label}.png")
            else:
                np.testing.assert_array_equal(varied[o:o+n],src)
            o+=n
            j+=after_n
        assert o==len(original)==len(varied) and j==len(joined)
        ref3=read_json(REVIEW/"revision-3/metrics.json")
        added={}
        leaf_rows=[]
        total=ref3["triangles"]["A"]
        for label in ("M","H"):
            rows=mesh(archive,"leaves-"+label)
            leaf_rows.append(rows)
            assert np.isin(rows[:,8],(11,12,13,23,24,25)).all()
            added[label]=len(rows)//3
            total+=added[label]
            assert total==ref3["triangles"][label]
        shared=mesh(archive,"wood")
        index=np.frombuffer(archive.read("assets/liferp/basin/wood-original.indices"),"<i4")
        wood=np.empty((len(index)+len(shared),15),dtype="<f4")
        keep=np.ones(len(wood),dtype=bool)
        keep[index]=False
        wood[index]=original
        wood[keep]=shared
        offset=[0,0]
        def check_leaf(level, source, points, rotation):
            emitted=leaf_rows[level][offset[level]:offset[level]+len(source)]
            np.testing.assert_array_equal(emitted[:,:3],points.reshape(-1,3))
            np.testing.assert_array_equal(emitted[:,6:],source[:,6:])
            np.testing.assert_allclose(emitted[:,3:6],source[:,3:6] @ rotation.T,atol=1e-6)
            offset[level]+=len(source)
        inner_groups(wood,records,read_json(DESIGN/"foot/wood/model/interval.json"),check_leaf)
        assert offset==[len(rows) for rows in leaf_rows]
        mask=np.array(Image.open(io.BytesIO(archive.read("assets/liferp/textures/finish.png"))))
        assert mask.shape==(2048,1792)
        sites=read_json(REVIEW/"revision-2/source/settings.json")["sites"]
        z,x=np.nonzero(mask)
        site_counts={}
        for key,site in sites.items():
            tx,tz=site["target"]
            site_counts[key]=int(np.count_nonzero(((x+.5)/16-tx)**2+((z+.5)/16-tz)**2<site["radius"]**2))
        assert site_counts==ref3["changed_surface_texels"] and sum(site_counts.values())==len(x)
        roles=np.load(DESIGN/"materials/edge-fields.npz")["code"]
        assert not np.isin(roles[z,x],(1,11,12)).any()
        assert not (basin["water_kind"][z//16,x//16]>0).any()
        assert not (basin["path_distance"][z//16,x//16]<=.65).any()
        for key,asset in (("corners","corners.bin"),("water","water-level.bin")):
            assert archive.read("assets/liferp/basin/"+asset)==basin[key].astype(">f4").tobytes()
    return dict(jar_sha256=hashlib.file_digest(jar.open("rb"),"sha256").hexdigest(),
                joined_stems=list(ref["connections"]), trunk_views=results, added_leaf_triangles=added,
                surface_changes=site_counts)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jar",type=Path)
    print(json.dumps(check(parser.parse_args().jar),indent=2))
