"""Same-camera specimen plates using the saved design rasterizer."""
import base64
import ctypes
import hashlib
import io
import json
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parents[3]
TREES = DESIGN / "review-sources/tree-revision"
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
DARK = (29, 45, 42)
PALE = (239, 242, 233)
MUTED = (190, 208, 198)
SAVED = {
    "coast127": DESIGN / "owner-reviews/supplement/d01-ridge-shore/coast127.bbmodel",
    "ridge-pine": TREES / "T076-121.bbmodel", "alder": TREES / "T061-094.bbmodel"}
LABELS = {"coast127": "海岸の風衝木127", "ridge-pine": "尾根のマツ T076-121", "alder": "水辺のハンノキ T061-094"}


def norm(v):
    v = np.asarray(v, dtype=float)
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def text(im, xy, value, size=24, fill=PALE, bold=False):
    ImageDraw.Draw(im).text(xy, value, font=ImageFont.truetype(BOLD if bold else FONT, size), fill=fill)


def load(path):
    model = json.loads(path.read_text())
    images = [np.asarray(Image.open(io.BytesIO(base64.b64decode(t["source"].split(",",1)[1]))).convert("RGBA")) for t in model["textures"]]
    triangles = []
    for mesh in model["elements"]:
        for face in mesh["faces"].values():
            ids = face["vertices"]
            xyz = np.array([mesh["vertices"][v] for v in ids]) / 16
            uv = np.array([face["uv"][v] for v in ids]) / 256
            normal = norm(np.cross(xyz[1]-xyz[0], xyz[2]-xyz[0]))
            material = face["texture"]
            if material == 1 and normal[1] < 0:
                normal = -normal
            rows = np.zeros((len(ids), 15), dtype="f4")
            rows[:, :3] = xyz
            rows[:, 3:6] = normal
            rows[:, 6:8] = uv
            rows[:, 8] = material
            rows[:, 9:12] = 1
            triangles.extend(rows[[0, j, j+1]] for j in range(1, len(ids)-1))
    return np.array(triangles, dtype="f4"), np.array(images, dtype="u1")


def camera(models, direction, w, h):
    direction = norm(direction)
    right = norm(np.cross([0, 1, 0], direction))
    up = np.cross(direction, right)
    vertices = np.concatenate([a[:, :, :3].reshape(-1, 3) for a, _ in models])
    plane = np.column_stack((vertices@right, vertices@up))
    mid = (plane.min(0)+plane.max(0))/2
    target = right*mid[0]+up*mid[1]+direction*np.mean(vertices@direction)
    scale = min((w-55)/np.ptp(plane[:, 0]), (h-35)/np.ptp(plane[:, 1]))
    return np.r_[target-direction*1024, right, up, direction, 1000, scale].astype("d")


def draw(model, mode, cam, w, h, lib):
    triangles, atlas = model
    atlas = atlas.copy()
    if mode in ("clay", "skeleton"):
        atlas[:, :, :, :3] = 177
    if mode == "silhouette":
        atlas[:, :, :, :3] = 38
    if mode == "skeleton":
        triangles = triangles[triangles[:, 0, 8] == 0]
    if mode == "silhouette":
        triangles = triangles[triangles[:, 0, 8] == 1]
    triangles = np.ascontiguousarray(triangles, "f4")
    atlas = np.ascontiguousarray(atlas)
    rgb = np.full((h,w,3), (229,234,226), dtype="u1")
    depth = np.zeros((h,w), dtype="f4")
    materials = np.full((h,w), -1, dtype="i2")
    lib(triangles.ctypes.data, triangles.size//15, atlas.ctypes.data, w, h,
        cam.ctypes.data, depth.ctypes.data, materials.ctypes.data, rgb.ctypes.data)
    return Image.fromarray(rgb), {"wood_pixels": int((materials==0).sum()), "leaf_pixels": int((materials==1).sum())}


def pair_plate(name, rows, title, subtitle, footer, lib, filename):
    w, h, gap = 840, 480, 16
    before, after = load(SAVED[name]), load(HERE/(name+".bbmodel"))
    board = Image.new("RGB", (2*w+3*gap, 144+len(rows)*(h+51)+65), DARK)
    text(board, (20,13), title, 36, bold=True)
    text(board, (20,64), subtitle, 23, MUTED)
    text(board, (gap,105), "旧 49頁版の原本", 25, bold=True)
    text(board, (w+2*gap,105), "新 D01全体再設計の候補", 25, bold=True)
    cameras = []
    for r, (label, mode, direction) in enumerate(rows):
        cam = camera([before, after], direction, w, h)
        y = 144+r*(h+51)
        text(board, (gap,y), label, 24, MUTED)
        metrics = []
        for c, model in enumerate([before,after]):
            pic, stats = draw(model,mode,cam,w,h,lib)
            board.paste(pic,(gap+c*(w+gap),y+36))
            metrics.append(stats)
        cameras.append({"label":label,"mode":mode,"camera":cam.tolist(),"metrics":metrics})
    text(board,(20,board.height-46),footer,21,MUTED)
    board.save(HERE/filename,quality=94,subsampling=0)
    return cameras


def main():
    specs = [
      ("coast127", [("骨格 斜め正面", "skeleton", [-.22,.04,1]),("無地 透過輪郭を保持", "clay", [-.22,.04,1])],
       "海岸木127 根・幹・主枝から比べる", "高さ・視点・光は左右共通。幹元の原点で合わせ、葉を外して主枝の分かれ方を確認。",
       "新は低い初枝と陸側への偏りを形にした。葉の材は保存済みの同じ画素を使用。採用待ち。", "coast-form.jpg"),
      ("coast127", [("正面", "material", [0,0,1]),("横 90°", "material", [1,0,0]),("下から 60°", "material", [0,.866,.5])],
       "海岸木127 材と厚みを三方向で確認", "各段の左右で視点・光・縮尺が一致。材を入れた樹冠と枝の接続を読む。",
       "単独原本の設計図。風による揺れ・透過ちらつき・LODは実機未検証。", "coast-material.jpg"),
      ("ridge-pine", [("骨格 正面", "skeleton", [0,.02,1]),("無地 透過輪郭を保持", "clay", [0,.02,1])],
       "尾根のマツ 根元Jから上の骨格を更新", "Jの下部466面は元の頂点・UVを保持。主枝の高さ・角度・樹冠の芯は設計し直した。",
       "採用済み根元と新しい幹の接続を含む。背景と足元の判定は全景の同条件図で行う。", "pine-form.jpg"),
      ("alder", [("骨格 正面", "skeleton", [0,.02,1]),("無地 透過輪郭を保持", "clay", [0,.02,1])],
       "ハンノキ 低い二又と上向きの広葉樹冠", "水辺の立地に合わせ、太さ・分岐位置・伸びる方向から更新。正面の抜けを確認。",
       "幹の二又と主枝の方向は木部、葉先の切れ込みは透過画素。成長の時間仕様はD03の担当。", "alder-form.jpg")]
    records = {}
    with tempfile.TemporaryDirectory() as directory:
        temp = Path(directory)
        with ZipFile(TREES / "figure-source.zip") as archive:
            (temp/"raster.cpp").write_bytes(archive.read("raster.cpp"))
        subprocess.run(["c++","-std=c++17","-O3","-shared","-fPIC",str(temp/"raster.cpp"),"-o",str(temp/"raster.so")],check=True)
        lib = ctypes.CDLL(str(temp/"raster.so")).draw
        ptr = ctypes.c_void_p
        lib.argtypes = [ptr,ctypes.c_int,ptr,ctypes.c_int,ctypes.c_int,ptr,ptr,ptr,ptr]
        for name, rows, title, subtitle, footer, filename in specs:
            records[filename] = pair_plate(name, rows, title, subtitle, footer, lib, filename)
        for name in ("ridge-pine","alder"):
            rows = [("正面", "material", [0,0,1]),("横 90°", "material", [1,0,0]),("下から 60°", "material", [0,.866,.5])]
            filename = name+"-material.jpg"
            records[filename] = pair_plate(name,rows,LABELS[name]+" 材と厚み", "保存済みの木部・葉テクスチャを継承。各段の左右で視点・光・縮尺を合わせる。", "幹と主枝の高さ・葉群の間隔を形の図と照合。葉先の重なり・実機での遮蔽は検証待ち。",lib,filename)
        for name in SAVED:
            rows = [("正面", "silhouette", [0,0,1]),("横 90°", "silhouette", [1,0,0]),("下から 60°", "silhouette", [0,.866,.5])]
            filename = name+"-alpha.jpg"
            records[filename] = pair_plate(name,rows,LABELS[name]+" 葉の透過輪郭", "木部を外し、同じ葉の画素を二値表示。葉の広がりと空の抜けを同条件で確認。", "白い領域は葉の空き。厚みは材の三方向図と合わせて読む。葉面の裏表・実機の遮蔽は未検証。",lib,filename)
        shrub=load(HERE/"shrub.bbmodel")
        shrub_views=[("骨格 正面","skeleton",[0,0,1]),("無地 正面","clay",[0,0,1]),
                     ("材 正面","material",[0,0,1]),("材 横90°","material",[1,0,0])]
        shrub_cams=[camera([shrub],direction,840,430) for _,_,direction in shrub_views]
        shrub_scale=min(c[13] for c in shrub_cams)
        shrub_board=Image.new("RGB",(1728,1144),DARK)
        text(shrub_board,(18,14),"低木 根際の分岐と林縁の外形",36,bold=True)
        text(shrub_board,(18,65),"D01の代表形状。幅2.91m・奥行2.99m・高1.90m。各図で縮尺・光が一致。",24,MUTED)
        for i,((label,mode,_),c) in enumerate(zip(shrub_views,shrub_cams)):
            c[13]=shrub_scale
            pic,_=draw(shrub,mode,c,840,430,lib)
            x,y=16+(i%2)*856,120+(i//2)*488
            text(shrub_board,(x,y),label,25,bold=True)
            shrub_board.paste(pic,(x,y+40))
        text(shrub_board,(18,1100),"根の原点を地表へ登録。株の間隔・裸地との境・足元Cとの連なりは背景を含む全景で確認。",22,MUTED)
        shrub_board.save(HERE/"shrub-structure.jpg",quality=94,subsampling=0)
        records["shrub-structure.jpg"]=[{"label":v[0],"mode":v[1],"camera":c.tolist()} for v,c in zip(shrub_views,shrub_cams)]
        # All specimens share an absolute scale, including the preserved young-pine reference.
        models = [load(HERE/(n+".bbmodel")) for n in ("ridge-pine","alder","coast127")]
        models.append(load(DESIGN/"owner-reviews/supplement/d01/T043-010-crown.bbmodel"))
        w,h = 480,720
        cams = [camera([m],[0,0,1],w,h) for m in models]
        scale = min(c[13] for c in cams)
        board = Image.new("RGB",(4*(w+12)+12,h+185),DARK)
        text(board,(18,14),"樹形の役割を同じ縮尺で並べる",36,bold=True)
        text(board,(18,64),"低い分岐、主枝の間隔、樹冠の方向が、立地ごとに異なる。若マツは37頁の比較基準。",24,MUTED)
        for i,(m,c,label) in enumerate(zip(models,cams,["尾根のマツ 新", "水辺のハンノキ 新", "風衝木127 新", "若マツ 37頁のOK基準"])):
            c[13]=scale
            c[1]=4.4
            pic,_=draw(m,"material",c,w,h,lib)
            baseline=int(h/2+4.4*scale)
            ImageDraw.Draw(pic).line((12,baseline,w-12,baseline),fill=(172,184,172),width=1)
            ImageDraw.Draw(pic).line((20,baseline,20,baseline-scale),fill=DARK,width=3)
            text(pic,(30,baseline-scale-12),"1 m",18,DARK)
            board.paste(pic,(12+i*(w+12),138))
            text(board,(18+i*(w+12),101),label,23,bold=True)
        text(board,(18,board.height-36),"全体再設計の候補3体と保存済み基準1体。若マツは独立した比較基準として保持。",22,MUTED)
        board.save(HERE/"species.jpg",quality=94,subsampling=0)
        records["species.jpg"]=[{"model":n,"camera":c.tolist(),"pixels_per_m":scale} for n,c in zip(["ridge-pine","alder","coast127","T043-010-crown-reference"],cams)]
    (HERE/"plate-cameras.json").write_text(json.dumps(records,ensure_ascii=False,indent=2)+"\n")
    input_files=[HERE/(n+".bbmodel") for n in ("coast127","ridge-pine","alder","shrub")]
    input_files+=list(SAVED.values())+[DESIGN/"owner-reviews/supplement/d01/T043-010-crown.bbmodel",TREES/"figure-source.zip"]
    provenance={"inputs":{str(p.relative_to(DESIGN)):hashlib.sha256(p.read_bytes()).hexdigest() for p in input_files},
                "outputs":{k:hashlib.sha256((HERE/k).read_bytes()).hexdigest() for k in records}}
    (HERE/"plate-provenance.json").write_text(json.dumps(provenance,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(provenance["outputs"],indent=2))


if __name__ == "__main__":
    main()
