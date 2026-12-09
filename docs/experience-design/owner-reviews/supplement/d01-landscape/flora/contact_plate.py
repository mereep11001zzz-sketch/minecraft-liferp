"""Show the J-root join from oblique sides, including the original local terrain."""
import ctypes
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from PIL import Image

from plates import DARK, DESIGN, HERE, MUTED, PALE, SAVED, TREES, draw, load, norm, text


def local_ground(version):
    source=np.load(HERE.parent/"terrain"/("futaiwa-"+version+".npz"))
    origin = np.array([76.5,77.9375,121.5])
    points=source["xyz"]-origin
    centers=points.mean(axis=1)
    points=points[(np.abs(centers[:,0])<3.4)&(np.abs(centers[:,2])<3.4)]
    triangles=np.zeros((len(points),3,15),dtype="f4")
    triangles[:,:,:3]=points
    normals=norm(np.cross(points[:,1]-points[:,0],points[:,2]-points[:,0]))
    triangles[:,:,3:6]=normals[:,None,:]
    triangles[:,:,8]=2
    triangles[:,:,9:12]=1
    return triangles


def main():
    w,h,gap = 840,430,16
    board = Image.new("RGB",(2*w+3*gap,154+3*(h+46)+56),DARK)
    text(board,(18,14),"根元Jと新しい幹の接続を斜めから追う",36,bold=True)
    text(board,(18,63),"旧・新の地形正本から幹周囲を切出し。元位置 X76.50・Y77.9375・Z121.50 m を共有。",23,MUTED)
    text(board,(16,108),"旧 49頁版の原本",25,bold=True)
    text(board,(w+32,108),"新 J下部を保存して上部を変更",25,bold=True)
    models = [load(SAVED["ridge-pine"]),load(HERE/"ridge-pine.bbmodel")]
    grounds=[local_ground(v) for v in ("old","new")]
    directions=[("東側から 地表と根の接点",[.65,.12,1],True),
                ("西側から 地表と根の接点",[-1,.1,.55],True),
                ("地表を外した接続 共有する4頂点は幹元原点から約0.62～0.66 m",[.65,.12,1],False)]
    records=[]
    with tempfile.TemporaryDirectory() as d:
        tmp=Path(d)
        with ZipFile(TREES/"figure-source.zip") as archive:
            (tmp/"raster.cpp").write_bytes(archive.read("raster.cpp"))
        subprocess.run(["c++","-std=c++17","-O3","-shared","-fPIC",str(tmp/"raster.cpp"),"-o",str(tmp/"raster.so")],check=True)
        lib=ctypes.CDLL(str(tmp/"raster.so")).draw
        p=ctypes.c_void_p
        lib.argtypes=[p,ctypes.c_int,p,ctypes.c_int,ctypes.c_int,p,p,p,p]
        for row,(label,direction,with_ground) in enumerate(directions):
            direction=norm(direction)
            right=norm(np.cross([0,1,0],direction))
            up=np.cross(direction,right)
            aim=np.array([0,.70,0])
            cam=np.r_[aim-direction*1024,right,up,direction,1000,172].astype("d")
            y=154+row*(h+46)
            text(board,(16,y),label,23,MUTED)
            for col,(a,atlas) in enumerate(models):
                wood=a[a[:,0,8]==0]
                # The same crop excludes crowns beyond this joint study.
                wood=wood[np.min(wood[:,:,1],axis=1)<2.3]
                ground_texture=np.zeros((1,256,256,4),dtype="u1")
                ground_texture[:,:,:,:3]=[147,141,117]
                ground_texture[:,:,:,3]=255
                atlas=np.concatenate((atlas,ground_texture))
                parts=np.concatenate((wood,grounds[col])) if with_ground else wood
                pic,_=draw((parts,atlas),"material",cam,w,h,lib)
                board.paste(pic,(gap+col*(w+gap),y+35))
            records.append({"label":label,"camera":cam.tolist(),"ground":with_ground})
    text(board,(18,board.height-38),"幹の共有輪郭と土への入りを図で照合。斜面反対側の全周・靴底接地・実際の遮蔽は実機検証へ。",21,MUTED)
    board.save(HERE/"J-root-contact.jpg",quality=95,subsampling=0)
    (HERE/"J-contact-cameras.json").write_text(json.dumps(records,ensure_ascii=False,indent=2)+"\n")
    inputs=[SAVED["ridge-pine"],HERE/"ridge-pine.bbmodel"]
    inputs += [HERE.parent/"terrain"/("futaiwa-"+v+".npz") for v in ("old","new")]
    provenance={"inputs":{str(p.relative_to(DESIGN)):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
                "outputs":{"J-root-contact.jpg":hashlib.sha256((HERE/"J-root-contact.jpg").read_bytes()).hexdigest()}}
    (HERE/"J-contact-provenance.json").write_text(json.dumps(provenance,ensure_ascii=False,indent=2)+"\n")


if __name__=="__main__":
    main()
