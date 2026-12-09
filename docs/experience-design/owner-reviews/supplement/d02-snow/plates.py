"""Register each crop in the original 840 × 465 camera image."""
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

BG="#f4f3eb"
INK="#21312e"
GREEN="#1b655c"
MUTED="#405851"
BLUE="#237d96"
OCHRE="#985a1b"
SEAM=["seam_minus","seam_edge","seam_plus"]


@lru_cache
def font(size,bold=False):
    style="Bold" if bold else "Regular"
    return ImageFont.truetype(f"/usr/share/fonts/opentype/noto/NotoSansCJK-{style}.ttc", size,index=0)


def label(d,x,y,txt,size=28,bold=False,color=INK):
    d.text((x,y),txt,font=font(size,bold),fill=color,anchor="lt")


def point(row):
    return round(row["screen_x_px"]),round(row["screen_y_px"])


def marked(tile,rows):
    im=tile.copy()
    d=ImageDraw.Draw(im)
    for n,key in enumerate(["open","lee","seam_edge"],1):
        x,y=point(rows[key])
        d.ellipse((x-5,y-5,x+5,y+5),outline="#184944",width=3)
        d.ellipse((x-3,y-3,x+3,y+3),outline="white",width=1)
        d.line((x+4,y-5,x+13,y-14),fill="#184944",width=2)
        d.rounded_rectangle((x+11,y-31,x+30,y-10),3,fill="#184944")
        label(d,x+14,y-29,str(n),16,True,"white")
    return im


def grid(rows,footer,out):
    sheet=Image.new("RGB",(1664,1062),BG);d=ImageDraw.Draw(sheet)
    for i,(name,frame) in enumerate(rows):
        x,y=24+(i%2)*820,19+(i//2)*495
        label(d,x,y,name,29,True)
        sheet.paste(frame.resize((796,441),Image.Resampling.LANCZOS),(x,y+40))
    d.line((24,1004,1640,1004),fill="#bfcbc4",width=2)
    label(d,24,1018,footer,23,color=MUTED)
    sheet.save(out,quality=92,subsampling=0,optimize=True)


def detail(images,ev,profiles,out):
    sheet=Image.new("RGB",(1664,1062),BG);d=ImageDraw.Draw(sheet)
    groups=[("open","① 開地・風上"),("lee","② 板の風下"),("seam_edge","③ 地面の継ぎ目")]
    y_panel=[88,339]
    xstart=[116,629,1142]
    for j,(key,title) in enumerate(groups):
        x=xstart[j];label(d,x,18,title,32,True)
        px,py=point(ev["before"][key])
        # Shared window before and after, centred on exactly the same world X/Z.
        left,top=px-52,py-24
        for i,mode in enumerate(["before","after"]):
            y=y_panel[i]
            crop=images[mode].crop((left,top,left+104,top+48))
            sheet.paste(crop.resize((490,226),Image.Resampling.NEAREST),(x,y))
            # Plot the measured projected bed-to-surface height beside the target.
            # Both endpoints come from independent ray hits with the same camera.
            if key!="seam_edge":
                baseline=ev["bare"][key];toprow=ev[mode][key]
                x0=x+(baseline["screen_x_px"]-left)*490/104+55
                x1=x+(toprow["screen_x_px"]-left)*490/104+55
                y0=y+(baseline["screen_y_px"]-top)*226/48
                y1=y+(toprow["screen_y_px"]-top)*226/48
                d.line((x0,y0,x1,y1),fill="#fcfaf4",width=7)
                d.line((x0,y0,x1,y1),fill=GREEN,width=3)
                for xx,yy in ((x0,y0),(x1,y1)):
                    d.line((xx-8,yy,xx+8,yy),fill="#fcfaf4",width=7)
                    d.line((xx-8,yy,xx+8,yy),fill=GREEN,width=3)
            # Ticks below each image identify the projections without covering the surface.
            for pos in SEAM if key=="seam_edge" else [key]:
                target=point(ev[mode][pos]);gx=x+(target[0]-left)*490/104
                d.polygon([(gx,y+227),(gx-6,y+239),(gx+6,y+239)],fill=GREEN)
        if key=="seam_edge":
            summary="両側・境界とも 55 → 55 mm"
        else:
            summary=f'雪深 {ev["before"][key]["depth_field_mm"]:.0f} → {ev["after"][key]["depth_field_mm"]:.0f} mm'
        label(d,x,591,summary,26,True,GREEN)
    label(d,13,154,"突風前",27,True);label(d,13,403,"突風後",27,True)
    d.line((24,648,1640,648),fill="#bfcbc4",width=2)
    label(d,28,672,"風の通り道に沿った雪深",28,True)
    label(d,28,719,"X = −5.80 m",22,color=MUTED)
    label(d,28,761,"+Z が風下 →",22,color=MUTED)
    label(d,28,803,"雪深（mm）",22,color=MUTED)
    def graph(z,height):
        return 407+(z+11)*284,924-height*1.84
    for h in (0,55,100):
        gx,gy=graph(-11,h)
        d.line((gx,gy,1543,gy),fill="#bdcbc4",width=2)
        label(d,344,gy-11,str(h),21,color=MUTED)
    for z in (-11,-10,-9,-8,-7):
        gx,gy=graph(z,0);label(d,gx-23,gy+12,str(z),20,color=MUTED)
    gx,gy=graph(-9,0)
    d.line((gx,730,gx,924),fill="#887456",width=3)
    label(d,gx-39,696,"風よけ",21,color=MUTED)
    for z,_ in profiles["before"][::3]:
        bx,by=graph(z,55);d.line((bx,by,min(bx+4,1543),by),fill=OCHRE,width=4)
    d.line([graph(z,val) for z,val in profiles["after"]],fill=BLUE,width=5)
    for key in ["open","lee"]:
        row=ev["after"][key];gx,gy=graph(row["z"],row["depth_field_mm"])
        d.ellipse((gx-6,gy-6,gx+6,gy+6),fill=BLUE)
        label(d,gx-35,gy-31,f'{row["depth_field_mm"]:.0f} mm',21,True)
    label(d,25,982,"青は突風後。橙の破線は突風前と板を外した対照（55 mm）。横軸は Z（m）。上段の緑の物差しは地面から描画面まで。",23,color=MUTED)
    sheet.save(out,quality=92,subsampling=0,optimize=True)


def draw(images,ev,profiles,root):
    grid([("降雪前　同じ砂礫の道",images["bare"]),("旧着雪式　同じ地面で再描画",images["old"]),
          ("降雪後　突風の前",marked(images["before"],ev["before"])),
          ("同じ降雪量　突風の後",marked(images["after"],ev["after"]))],
         "① 風上と ② 風下は板の両側。③ は風上の地形境界。印は同じ世界座標を各時点の見える面へ投影。",root/"snow-ground.jpg")
    detail(images,ev,profiles,root/"snow-crops.jpg")
    grid([("突風前　板あり",marked(images["before"],ev["before"])),("突風後　板あり",marked(images["after"],ev["after"])),
          ("突風後　板を外す",marked(images["no_screen"],ev["no_screen"])),("降雪前　地表材の対照",marked(images["bare"],ev["bare"]))],
          "全コマ同じ画角。板を外すと移送量がゼロになり、風上と風下はそれぞれ 55 mm のまま。",root/"snow-control.jpg")
