"""Compare three retained C specimens against the old and new visible ground."""
import argparse
import ctypes
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from PIL import Image, ImageDraw

from plates import DARK, HERE, MUTED, SAVED, TREES, draw, norm, text

CHOICES = [("grass",949,"束草949"),("grass",4249,"束草4249"),("flowers",367,"輪花367")]
SAMPLES = HERE/"C-samples.npz"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def recover(plants):
    table=np.load(plants/"plants.npz")
    payload={"rgba":np.load(plants/"plant-rgba.npy")}
    records=[]
    for kind,index,label in CHOICES:
        vertices=np.load(plants/(kind+".npy"),mmap_mode="r").reshape(-1,3,15)
        owners=np.load(plants/(kind+"-owners.npy"))
        sample=np.array(vertices[owners==index],copy=True)
        key=kind+str(index)
        payload[key]=sample
        payload[key+"-row"]=table[kind][index]
        records.append({"name":label,"plant_index":index,"family":kind,
                        "source_array_sha256":digest(plants/(kind+".npy")),
                        "source_owners_sha256":digest(plants/(kind+"-owners.npy")),
                        "selected_triangles_sha256":hashlib.sha256(sample.tobytes()).hexdigest()})
    np.savez_compressed(SAMPLES,**payload)
    (HERE/"C-source-registration.json").write_text(json.dumps(records,ensure_ascii=False,indent=2)+"\n")


def heights(x,z,triangles):
    planar=triangles[:,:,[0,2]]
    within=((planar.min(1)<=[x+1e-7,z+1e-7])&(planar.max(1)>=[x-1e-7,z-1e-7])).all(1)
    selected=triangles[within]
    a,b,c=selected[:,0][:,[0,2]],selected[:,1][:,[0,2]],selected[:,2][:,[0,2]]
    e1,e2,delta=b-a,c-a,np.array([x,z])-a
    denominator=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]
    valid=np.abs(denominator)>1e-9
    safe=np.where(valid,denominator,1)
    u=(delta[:,0]*e2[:,1]-delta[:,1]*e2[:,0])/safe
    v=(e1[:,0]*delta[:,1]-e1[:,1]*delta[:,0])/safe
    hit=valid&(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)
    y=selected[:,0,1]*(1-u-v)+selected[:,1,1]*u+selected[:,2,1]*v
    return y[hit]


def terrain_patch(x,z,triangles,origin):
    centers=triangles.mean(1)
    points=triangles[(np.abs(centers[:,0]-x)<2.2)&(np.abs(centers[:,2]-z)<2.2)]-origin
    mesh=np.zeros((len(points),3,15),dtype="f4")
    mesh[:,:,:3]=points
    mesh[:,:,3:6]=norm(np.cross(points[:,1]-points[:,0],points[:,2]-points[:,0]))[:,None,:]
    mesh[:,:,8]=11
    mesh[:,:,9:12]=1
    return mesh


def camera(scale,w,h,base_height):
    direction=norm([.35,-.16,1])
    right=norm(np.cross([0,1,0],direction))
    up=np.cross(direction,right)
    aim=np.array([0,base_height,0])
    return np.r_[aim-direction*1024,right,up,direction,1000,scale].astype("d")


def main(plants):
    if plants:
        recover(plants)
    samples=np.load(SAMPLES)
    native=np.tile(samples["rgba"],(1,4,4,1))
    soil=np.zeros((1,256,256,4),dtype="u1")
    soil[:,:,:,:3]=[142,126,94]
    soil[:,:,:,3]=255
    atlas=np.concatenate((native,soil))
    ground_paths=[HERE.parent/"terrain"/("futaiwa-"+v+".npz") for v in ("old","new")]
    ground=[np.load(path)["xyz"] for path in ground_paths]
    prepared=[]
    registrations=[]
    for kind,index,label in CHOICES:
        key=kind+str(index)
        original=samples[key]
        x,z=samples[key+"-row"][:2]
        old_y=float(heights(x,z,ground[0]).max())
        new_y=float(heights(x,z,ground[1]).max())
        assert abs(old_y-new_y)<1e-6, (label,old_y,new_y)
        origin=np.array([x,old_y,z])
        mesh=original.copy()
        mesh[:,:,:3]-=origin
        mesh[:,:,6:8]/=4
        mesh[:,:,8]-=205
        prepared.append([np.concatenate((mesh,terrain_patch(x,z,g,origin))) for g in ground])
        registrations.append({"plant":label,"x":float(x),"z":float(z),"support_old_m":old_y,
                              "visible_new_m":new_y,"height_difference_m":new_y-old_y,
                              "original_vertices_unchanged":True,"height_m":float(original[:,:,1].max()-old_y)})
    with tempfile.TemporaryDirectory() as directory:
        tmp=Path(directory)
        with ZipFile(TREES/"figure-source.zip") as archive:
            (tmp/"raster.cpp").write_bytes(archive.read("raster.cpp"))
        subprocess.run(["c++","-std=c++17","-O3","-shared","-fPIC",str(tmp/"raster.cpp"),"-o",str(tmp/"raster.so")],check=True)
        lib=ctypes.CDLL(str(tmp/"raster.so")).draw
        ptr=ctypes.c_void_p
        lib.argtypes=[ptr,ctypes.c_int,ptr,ctypes.c_int,ctypes.c_int,ptr,ptr,ptr,ptr]
        for filename,title,scale,base_height in [
            ("C-registered.jpg","草花Cを採用位置・原寸比で照合",420,.46),
            ("C-contact.jpg","草花Cの株元と新地表の接点",1800,.065)]:
            w,h,gap=520,425,16
            board=Image.new("RGB",(3*w+4*gap,140+2*(h+64)+58),DARK)
            text(board,(20,14),title,36,bold=True)
            text(board,(20,65),"同じC原本を元位置に置く。3列の縮尺・光・視点が一致。上段は旧地表、下段は新地表。",23,MUTED)
            cam=camera(scale,w,h,base_height)
            for row in range(2):
                for col,((_,_,label),meshes,record) in enumerate(zip(CHOICES,prepared,registrations)):
                    x,y=gap+col*(w+gap),140+row*(h+64)
                    caption=label+f"   高さ{record['height_m']:.3f} m" if row==0 else label+"   新地表との組合せ"
                    text(board,(x,y),caption,23,bold=True)
                    pic,_=draw((meshes[row],atlas),"material",cam,w,h,lib)
                    ImageDraw.Draw(pic).line((20,h-22,20+scale*.1,h-22),fill=DARK,width=3)
                    text(pic,(20,h-59),"10 cm",19,DARK)
                    board.paste(pic,(x,y+40))
                    text(board,(x,y+h+43),f"X{record['x']:.3f}・Z{record['z']:.3f} m",18,MUTED)
            text(board,(20,board.height-40),"株元の新旧地表高は3株とも一致。風・踏圧変形・靴底・横移動時の接触は実機検証へ。",22,MUTED)
            board.save(HERE/filename,quality=95,subsampling=0)
    report={"samples_sha256":digest(SAMPLES),"native_pixels_retained":True,
            "ground_inputs":{p.name:digest(p) for p in ground_paths},"registrations":registrations,
            "image_sha256":{name:digest(HERE/name) for name in ("C-registered.jpg","C-contact.jpg")},
            "runtime":"unverified"}
    (HERE/"C-contact-verification.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--plants",type=Path)
    main(parser.parse_args().plants)
