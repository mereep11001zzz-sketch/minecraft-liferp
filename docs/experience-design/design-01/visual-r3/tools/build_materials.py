#!/usr/bin/env python3
"""Draw exact R3 pixel data and technical inspection sheets.

No input image is resampled or recolored. Existing textures are read only for
side-by-side/compound inspection; new rock/soil pixels and binary masks are authored
from the explicit integer-coordinate recipes below. 1 texel = 0.0625 m.
"""
from __future__ import annotations

import hashlib
import json
import random
from collections import Counter, deque
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "materials"
BASE = HERE.parent / "materials" / "native16"
PPM = 16
ROCK_PALETTE = ["#686868", "#747474", "#7f7f7f", "#8f8f8f"]
SOIL_PALETTE = ["#6f543f", "#7e6047", "#8c6b4f", "#9b785a"]

# Each polygon is one deliberately sized cluster, not per-pixel noise.
# Coordinates outside 0..15 wrap across the tile; this avoids an outline at the
# repeat boundary. Top patches and face breaks have different distributions.
ROCK_RECIPES = {
    "rock_shelf_top": [
        {"shade": 1, "points": [[-3, 2], [1, 1], [4, 2], [5, 4], [3, 6], [-1, 6], [-3, 4]]},
        {"shade": 1, "points": [[8, 9], [12, 8], [15, 10], [16, 13], [13, 14], [9, 13]]},
        {"shade": 1, "points": [[3, 12], [5, 11], [7, 12], [7, 15], [4, 17], [2, 15]]},
        {"shade": 3, "points": [[6, 3], [9, 2], [12, 3], [11, 5], [8, 6], [6, 5]]},
        {"shade": 3, "points": [[-2, 9], [1, 8], [3, 9], [3, 10], [0, 11], [-2, 10]]},
        {"shade": 3, "points": [[10, -2], [13, -2], [14, 0], [12, 1], [10, 0]]},
        {"shade": 0, "points": [[1, 4], [3, 4], [3, 5], [1, 6], [0, 5]]},
        {"shade": 0, "points": [[12, 12], [15, 12], [15, 13], [13, 14], [12, 13]]},
    ],
    "rock_shelf_face": [
        {"shade": 1, "points": [[-2, 3], [1, 2], [5, 3], [5, 5], [3, 6], [0, 6], [-2, 5]]},
        {"shade": 1, "points": [[7, 10], [10, 8], [13, 9], [14, 12], [12, 13], [8, 13]]},
        {"shade": 1, "points": [[2, 12], [4, 11], [6, 13], [5, 16], [2, 17], [0, 15]]},
        {"shade": 3, "points": [[6, 1], [9, 0], [12, 1], [12, 3], [10, 3], [9, 5], [7, 4]]},
        {"shade": 3, "points": [[-3, 9], [0, 8], [3, 8], [3, 9], [1, 11], [-1, 11], [-3, 10]]},
        {"shade": 3, "points": [[13, 5], [15, 5], [17, 7], [17, 8], [14, 8], [13, 7]]},
        {"shade": 0, "points": [[0, 5], [3, 5], [3, 6], [1, 7], [-1, 7]]},
        {"shade": 0, "points": [[10, 11], [12, 10], [12, 12], [10, 13], [9, 13]]},
    ],
}

# Boundary masks are finite 4 x 4 m examples, NOT repeating ground textures.
# The applying scene must register each mask to its actual terrain/material
# boundary; it must not infer a support height or new route from these pixels.
MASK_RECIPES = {
    "grass_soil_clusters": {
        "white": "grass_block_top", "black": "dirt", "axis": "grass on left; soil on right",
        "polygons": [
            [255, [[0,0],[30,0],[30,7],[27,7],[27,12],[34,12],[34,18],[31,18],[31,26],[37,26],[37,31],[33,31],[33,40],[26,40],[26,47],[31,47],[31,55],[28,55],[28,64],[0,64]]],
            [255, [[29,14],[36,14],[36,17],[39,17],[39,22],[35,22],[35,25],[30,25]]],
            [255, [[27,43],[34,43],[34,46],[37,46],[37,50],[33,50],[33,53],[28,53]]],
            [255, [[39,33],[44,33],[44,37],[41,37],[41,40],[37,40],[37,36],[39,36]]],
            [0, [[21,23],[27,23],[27,26],[30,26],[30,30],[25,30],[25,33],[21,33]]],
            [0, [[18,48],[22,48],[22,51],[25,51],[25,55],[20,55],[20,53],[18,53]]],
        ],
    },
    "rock_soil_pockets": {
        "white": "dirt", "black": "rock_shelf_top", "axis": "exposed rock on left; deposited soil on right",
        "polygons": [
            [255, [[37,0],[64,0],[64,64],[36,64],[36,57],[32,57],[32,52],[38,52],[38,42],[31,42],[31,35],[40,35],[40,24],[35,24],[35,17],[39,17],[39,9],[37,9]]],
            [255, [[27,19],[38,19],[38,24],[31,24],[31,27],[27,27]]],
            [255, [[20,35],[34,35],[34,40],[27,40],[27,43],[22,43],[22,39],[20,39]]],
            [255, [[27,49],[37,49],[37,54],[30,54],[30,57],[27,57]]],
            [255, [[15,10],[20,10],[20,13],[23,13],[23,16],[19,16],[19,14],[15,14]]],
            [0, [[37,29],[46,29],[46,33],[43,33],[43,38],[36,38]]],
            [0, [[34,54],[42,54],[42,58],[39,58],[39,60],[34,60]]],
        ],
    },
    "path_grass_return": {
        "white": "grass_block_top", "black": "dirt_path_top", "axis": "verge on left; tread centre toward right",
        "polygons": [
            [255, [[0,0],[26,0],[26,10],[29,10],[29,19],[25,19],[25,31],[28,31],[28,42],[24,42],[24,53],[27,53],[27,64],[0,64]]],
            [255, [[25,7],[30,7],[30,13],[32,13],[32,20],[28,20],[28,16],[25,16]]],
            [255, [[24,28],[30,28],[30,34],[33,34],[33,39],[29,39],[29,42],[25,42]]],
            [255, [[23,49],[29,49],[29,55],[31,55],[31,60],[27,60],[27,57],[24,57]]],
            [0, [[18,18],[26,18],[26,23],[23,23],[23,27],[20,27],[20,23],[18,23]]],
            [0, [[19,40],[27,40],[27,45],[24,45],[24,49],[21,49],[21,44],[19,44]]],
        ],
    },
}


def periodic_polygon(im: Image.Image, points: list[list[int]], color: str) -> None:
    d = ImageDraw.Draw(im)
    for dx in (-im.width, 0, im.width):
        for dy in (-im.height, 0, im.height):
            d.polygon([(x+dx, y+dy) for x,y in points], fill=color)


def rock(name: str) -> Image.Image:
    im = Image.new("RGB", (16,16), ROCK_PALETTE[2])
    for patch in ROCK_RECIPES[name]:
        periodic_polygon(im, patch["points"], ROCK_PALETTE[patch["shade"]])
    return im


def rock_field(name: str) -> Image.Image:
    """A 4 m patch authored at 16 px/m; NOT a higher-density 1 m tile.

    Fixed seeds distribute whole pixel clusters, never individual noise pixels.
    Larger period removes the conspicuous 1 m repeats seen in the first swatch.
    Shape banks, quantities, size ranges and seeds are part of the editable recipe.
    """
    im = Image.new("RGB", (64,64), ROCK_PALETTE[2])
    rnd = random.Random(171103 if name.endswith("top") else 711019)
    for shade, count in ((1,72),(3,46)):
        for _ in range(count):
            x,y=rnd.randrange(64),rnd.randrange(64)
            w,h=rnd.randint(3,7),rnd.randint(2,5)
            if name.endswith("face") and rnd.random()<0.45:
                h+=2
            pts=[[x,y+1],[x+2,y],[x+w-1,y],[x+w,y+2],[x+w-1,y+h],[x+2,y+h],[x,y+h-1]]
            periodic_polygon(im,pts,ROCK_PALETTE[shade])
            if shade==1 and rnd.random()<0.23:
                # A short connected crease belongs to its shadow cluster.
                periodic_polygon(im,[[x+1,y+h-1],[x+3,y+h-1],[x+3,y+h],[x+1,y+h]],ROCK_PALETTE[0])
    # Whole-cluster overlaps may leave a one-texel fragment. Replace only such
    # fragments by the locally dominant adjacent tone (no new colors).
    for _ in range(4):
        pix=im.load(); changes=[]
        for y in range(64):
            for x in range(64):
                neigh=[pix[(x-1)%64,y],pix[(x+1)%64,y],pix[x,(y-1)%64],pix[x,(y+1)%64]]
                if pix[x,y] not in neigh:
                    changes.append((x,y,Counter(neigh).most_common(1)[0][0]))
        for x,y,c in changes:
            pix[x,y]=c
        if not changes:
            break
    return im


def soil_field() -> Image.Image:
    """Regional coarse-soil alternative; same native density as rock.

    The low-contrast four-tone palette stays near the existing soil midtones.
    Dark accents are short attached groups, not black/orange individual grains.
    """
    im=Image.new("RGB",(64,64),SOIL_PALETTE[1])
    rnd=random.Random(3161210)
    for shade,count in ((2,106),(3,32)):
        for _ in range(count):
            x,y=rnd.randrange(64),rnd.randrange(64)
            w,h=rnd.randint(2,7),rnd.randint(2,5)
            if w<3 or h<3:
                pts=[[x,y],[x+w-1,y],[x+w-1,y+h-1],[x,y+h-1]]
            else:
                pts=[[x,y+1],[x+1,y],[x+w-2,y],[x+w-1,y+1],[x+w-1,y+h-2],[x+w-2,y+h-1],[x+1,y+h-1],[x,y+h-2]]
            periodic_polygon(im,pts,SOIL_PALETTE[shade])
            if shade==2 and rnd.random()<0.075:
                periodic_polygon(im,[[x+1,y+h-1],[x+3,y+h-1],[x+3,y+h],[x+1,y+h]],SOIL_PALETTE[0])
    for _ in range(6):
        pix=im.load(); changes=[]
        for y in range(64):
            for x in range(64):
                neigh=[pix[(x-1)%64,y],pix[(x+1)%64,y],pix[x,(y-1)%64],pix[x,(y+1)%64]]
                if pix[x,y] not in neigh:
                    changes.append((x,y,Counter(neigh).most_common(1)[0][0]))
        for x,y,c in changes:
            pix[x,y]=c
        if not changes:
            break
    return im


def mask(name: str) -> Image.Image:
    im = Image.new("L", (64,64), 0)
    d = ImageDraw.Draw(im)
    for value, points in MASK_RECIPES[name]["polygons"]:
        d.polygon([tuple(p) for p in points], fill=value)
    return im


def tile(im: Image.Image, count: int) -> Image.Image:
    result = Image.new(im.mode, (im.width*count, im.height*count))
    for y in range(count):
        for x in range(count):
            result.paste(im, (x*im.width,y*im.height))
    return result


def components(im: Image.Image, periodic: bool = True) -> list[dict]:
    pix = im.load()
    seen = set()
    result = []
    for y in range(im.height):
        for x in range(im.width):
            if (x,y) in seen:
                continue
            color = pix[x,y]
            q = deque([(x,y)])
            seen.add((x,y))
            area = 0
            while q:
                i,j = q.popleft()
                area += 1
                for u,v in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
                    if periodic:
                        u %= im.width
                        v %= im.height
                    elif not (0 <= u < im.width and 0 <= v < im.height):
                        continue
                    if (u,v) not in seen and pix[u,v] == color:
                        seen.add((u,v))
                        q.append((u,v))
            result.append({"rgb":color, "area_texels":area})
    return result


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def get_font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)


def sheet_header(draw: ImageDraw.ImageDraw, title: str, subtitle: str) -> None:
    draw.text((32,24), title, fill="#e9efe8", font=get_font(28))
    draw.text((32,65), subtitle, fill="#a8b7ae", font=get_font(15))


def save_inspection(tex: dict[str, Image.Image], masks: dict[str, Image.Image], fields: dict[str,Image.Image]) -> None:
    # Technical comparison: the 16 x 16 data remain unchanged and are shown at
    # an integer display scale. Display image size is not a world texture size.
    names = ["stone", "rock_shelf_top", "rock_shelf_face", "coarse_dirt", "soil_mantle", "dirt", "grass_block_top", "dirt_path_top", "sand"]
    sheet = Image.new("RGB",(1216,965),"#1c272a")
    d = ImageDraw.Draw(sheet)
    sheet_header(d,"R3 MATERIALS / native pixel inventory","16 x 16 px = 1 x 1 m. New fields shown as 1 m crops. Enlarged 10x; no texture rescaling.")
    for i,name in enumerate(names):
        col,row = i%3,i//3
        x,y = 32+col*394,113+row*275
        source = fields[name].crop((16,16,32,32)) if name in fields else tex[name]
        sheet.paste(source.resize((160,160),Image.Resampling.NEAREST),(x,y))
        d.text((x+176,y+8),name,fill="#eef0e8",font=get_font(17))
        d.text((x+176,y+41),"R3 NEW" if name in fields else "R2 SOURCE",fill="#90b599",font=get_font(15))
        d.text((x+176,y+68),f"{len(fields[name].getcolors(100000)) if name in fields else len(source.getcolors(100000))} colours",fill="#c1cabe",font=get_font(15))
        d.text((x+176,y+95),"16 px/m | no filtering",fill="#c1cabe",font=get_font(15))
        note="Local east-slope soil only" if name=="soil_mantle" else "Local shelf only" if name.startswith("rock_shelf") else "Pinned source kept unchanged"
        d.text((x,y+178),note,fill="#a8b7ae",font=get_font(15))
    sheet.save(OUT/"inspection"/"native-inventory.png")

    rep=Image.new("RGB",(1288,640),"#1c272a")
    d=ImageDraw.Draw(rep)
    sheet_header(d,"R3 ROCK / 3 x 3 metre continuity","All panels: 48 x 48 native pixels = 3 x 3 m. Rock field spans the nine metre cells continuously.")
    for i,name in enumerate(["stone","rock_shelf_top","rock_shelf_face"]):
        x,y=32+i*420,125
        source=tile(tex[name],3) if i==0 else fields[name].crop((8,8,56,56))
        rep.paste(source.resize((384,384),Image.Resampling.NEAREST),(x,y))
        d.text((x,y+398),name,fill="#eef0e8",font=get_font(19))
        d.text((x,y+429),"Old: retained base" if i==0 else "4 m field; no identical 1 m tile repeats",fill="#a8b7ae",font=get_font(15))
    rep.save(OUT/"inspection"/"rock-repeat-3x3.png")

    repeat=Image.new("RGB",(1280,746),"#1c272a")
    d=ImageDraw.Draw(repeat)
    sheet_header(d,"R3 ROCK / 3 x 3 whole-field repetitions","192 x 192 native pixels = 12 x 12 m per panel. Four-metre repeat period remains visible on inspection.")
    for i,name in enumerate(ROCK_RECIPES):
        x,y=32+i*624,122
        repeat.paste(tile(fields[name],3).resize((576,576),Image.Resampling.NEAREST),(x,y))
        d.text((x,y+590),name,fill="#eef0e8",font=get_font(18))
    repeat.save(OUT/"inspection"/"rock-field-repeat-3x3.png")

    soil=Image.new("RGB",(1288,640),"#1c272a")
    d=ImageDraw.Draw(soil)
    sheet_header(d,"R3 SOIL / matched pixel scale","All panels: 48 x 48 native pixels = 3 x 3 m. Limited east-slope replacement; other source textures unchanged.")
    for i,name in enumerate(["coarse_dirt","soil_mantle","rock_shelf_top"]):
        x,y=32+i*420,125
        source=tile(tex[name],3) if i==0 else fields[name].crop((8,8,56,56))
        soil.paste(source.resize((384,384),Image.Resampling.NEAREST),(x,y))
        d.text((x,y+398),name,fill="#eef0e8",font=get_font(19))
        note=["R2 reference: 77 colours","R3: 4 midtone colours; grouped pixels","R3 rock: same 16 px/m and 4 tones"][i]
        d.text((x,y+429),note,fill="#a8b7ae",font=get_font(15))
    soil.save(OUT/"inspection"/"soil-repeat-3x3.png")

    soil_repeat=Image.new("RGB",(1280,746),"#1c272a")
    d=ImageDraw.Draw(soil_repeat)
    sheet_header(d,"R3 SOIL / 3 x 3 whole-field repetitions","All panels: 192 x 192 native pixels = 12 x 12 m. Four-metre field period remains; no added border lines.")
    for i,(name,im) in enumerate([("coarse_dirt / R2 reference",tile(tex["coarse_dirt"],12)),("soil_mantle / R3 east slope",tile(fields["soil_mantle"],3))]):
        x,y=32+i*624,122
        soil_repeat.paste(im.resize((576,576),Image.Resampling.NEAREST),(x,y))
        d.text((x,y+590),name,fill="#eef0e8",font=get_font(18))
    soil_repeat.save(OUT/"inspection"/"soil-field-repeat-3x3.png")

    s=Image.new("RGB",(1288,822),"#1c272a")
    d=ImageDraw.Draw(s)
    sheet_header(d,"R3 BOUNDARIES / finite 4 x 4 m samples","Binary selectors use native texels. These masks are terrain-registered examples; do not repeat them as ground tiles.")
    for i,name in enumerate(masks):
        m=masks[name]
        x,y=32+i*420,118
        s.paste(m.convert("RGB").resize((256,256),Image.Resampling.NEAREST),(x,y))
        a=tile(tex[MASK_RECIPES[name]["white"]],4)
        b=fields[MASK_RECIPES[name]["black"]] if MASK_RECIPES[name]["black"] in fields else tile(tex[MASK_RECIPES[name]["black"]],4)
        compound=Image.composite(a,b,m)
        compound.save(OUT/"samples64"/(name+".png"))
        s.paste(compound.resize((256,256),Image.Resampling.NEAREST),(x,y+280))
        d.text((x,y+552),name,fill="#eef0e8",font=get_font(18))
        lines={
            "grass_soil_clusters":["Tufts + exposed-soil clusters","White grass / black soil"],
            "rock_soil_pockets":["Shelf pockets + sharp exposed edge","White soil / black rock"],
            "path_grass_return":["Grassy verge -> bare tread","White grass / black path"],
        }[name]
        for j,line in enumerate(lines):
            d.text((x,y+588+j*26),line,fill="#a8b7ae",font=get_font(15))
    s.save(OUT/"inspection"/"boundary-samples.png")


def main() -> None:
    for name in ("native16","native64","repeat256","masks64","samples64","inspection"):
        (OUT/name).mkdir(parents=True,exist_ok=True)
    tex = {name:Image.open(BASE/(name+".png")).convert("RGB") for name in ("stone","dirt","coarse_dirt","grass_block_top","dirt_path_top","sand")}
    records={}
    fields={}
    for name in ROCK_RECIPES:
        field=rock_field(name)
        im=field.crop((16,16,32,32))
        im.save(OUT/"native16"/(name+".png"))
        fields[name]=field
        field.save(OUT/"native64"/(name+".png"))
        tile(field,4).save(OUT/"repeat256"/(name+".png"))
        tile(field,3).save(OUT/"inspection"/(name+"-field-repeat192.png"))
        tex[name]=im
        groups=components(field)
        records[name]={
            "path":f"native64/{name}.png","size_px":[64,64],"extent_m":[4,4],
            "pixels_per_m":16,"colour_count":len(field.getcolors(100000)),
            "palette_hex":ROCK_PALETTE,
            "periodic_component_count":len(groups),
            "isolated_one_texel_components":sum(c["area_texels"]==1 for c in groups),
            "min_component_area_texels":min(c["area_texels"] for c in groups),
            "shade_components":groups,
            "sha256":sha(OUT/"native64"/(name+".png")),
            "recipe":"tools/build_materials.py::rock_field("+name+")",
            "native16_crop":f"native16/{name}.png; 1 x 1 m crop of native64, not a repeating texture",
            "repeat256":{"path":f"repeat256/{name}.png","extent_m":[16,16],"pixels_per_m":16},
            "scope":"local rock shelf top/face, no blanket terrain substitution",
        }
        assert records[name]["colour_count"]==4
        assert records[name]["isolated_one_texel_components"]==0, (name,groups)
    field=soil_field()
    fields["soil_mantle"]=field
    crop=field.crop((16,16,32,32))
    crop.save(OUT/"native16"/"soil_mantle.png")
    field.save(OUT/"native64"/"soil_mantle.png")
    tile(field,4).save(OUT/"repeat256"/"soil_mantle.png")
    tile(field,3).save(OUT/"inspection"/"soil_mantle-field-repeat192.png")
    groups=components(field)
    darkest=tuple(bytes.fromhex(SOIL_PALETTE[0][1:]))
    colors=Counter(tuple(field.tobytes()[i:i+3]) for i in range(0,len(field.tobytes()),3))
    records["soil_mantle"]={
        "path":"native64/soil_mantle.png","size_px":[64,64],"extent_m":[4,4],"pixels_per_m":16,
        "colour_count":len(field.getcolors(100000)),"palette_hex":SOIL_PALETTE,
        "darkest_tone_fraction":round(colors[darkest]/4096,6),
        "periodic_component_count":len(groups),"isolated_one_texel_components":sum(c["area_texels"]==1 for c in groups),
        "min_component_area_texels":min(c["area_texels"] for c in groups),"shade_components":groups,
        "sha256":sha(OUT/"native64"/"soil_mantle.png"),"recipe":"tools/build_materials.py::soil_field()",
        "native16_crop":"native16/soil_mantle.png; 1 x 1 m crop, not a repeating texture",
        "repeat256":{"path":"repeat256/soil_mantle.png","extent_m":[16,16],"pixels_per_m":16},
        "scope":"stage 3 east-slope coarse_dirt only; all source materials remain unchanged",
    }
    assert records["soil_mantle"]["colour_count"]==4
    assert records["soil_mantle"]["isolated_one_texel_components"]==0
    assert records["soil_mantle"]["darkest_tone_fraction"]<0.04
    masks={name:mask(name) for name in MASK_RECIPES}
    for name,m in masks.items():
        m.save(OUT/"masks64"/(name+".png"))
        assert set(m.tobytes())=={0,255}
        records[name]={
            "path":f"masks64/{name}.png","size_px":[64,64],"extent_m":[4,4],"pixels_per_m":16,
            "values":[0,255],"value_255":MASK_RECIPES[name]["white"],"value_0":MASK_RECIPES[name]["black"],
            "axis":MASK_RECIPES[name]["axis"],"white_fraction":round(Counter(m.tobytes())[255]/4096,6),
            "sha256":sha(OUT/"masks64"/(name+".png")),
            "recipe":"tools/build_materials.py::MASK_RECIPES["+name+"]",
            "scope":"finite boundary example; no tiling; terrain registration required; no support/route change",
        }
    save_inspection(tex,masks,fields)
    source_keep={name:{"path":"../../materials/native16/"+name+".png","sha256":sha(BASE/(name+".png"))} for name in ("stone","dirt","grass_block_top","dirt_path_top","sand","gravel","mud","clay","basalt_side","basalt_top","tuff","andesite","podzol_top","coarse_dirt")}
    manifest={
        "revision":"P01-VISUAL-R3-materials-20261210","source_commit":"d31a3e1",
        "status":"comparison candidate; director adoption pending; no runtime performance claim",
        "texel_size_m":0.0625,"records":records,"unchanged_source_materials":source_keep,
        "new_asset_count":6,"new_rock_texture_count":2,"new_soil_texture_count":1,"binary_boundary_mask_count":3,
        "inspection_displays":"integer nearest-neighbour enlargements; source images remain native resolution",
        "filter":"nearest","new_pixels":"integer polygons; fixed seed for whole-cluster placement only; no per-pixel noise",
        "guidance":"../material-design.md",
    }
    (OUT/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:{a:b for a,b in v.items() if a in ("size_px","extent_m","colour_count","isolated_one_texel_components","min_component_area_texels","white_fraction")} for k,v in records.items()},indent=2))


if __name__ == "__main__":
    main()
