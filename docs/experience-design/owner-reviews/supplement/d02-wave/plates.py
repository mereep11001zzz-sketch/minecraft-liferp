"""Japanese comparison plates. Images and labels come from the saved camera coordinates."""
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont

BG="#f4f3eb"
INK="#21312e"
MUTED="#405851"
BLUE="#237d96"
OCHRE="#a3611a"


@lru_cache
def font(size, bold=False):
    style="Bold" if bold else "Regular"
    return ImageFont.truetype(f"/usr/share/fonts/opentype/noto/NotoSansCJK-{style}.ttc",size,index=0)


def label(draw,x,y,txt,size=29,bold=False,color=INK):
    draw.text((x,y),txt,font=font(size,bold),fill=color,anchor="lt")


def panel_grid(panels, footer, dest):
    image=Image.new("RGB",(1664,1062),BG)
    draw=ImageDraw.Draw(image)
    for i,(title,tile) in enumerate(panels):
        x=24+(i%2)*820
        y=19+(i//2)*495
        label(draw,x,y,title,29,True)
        image.paste(tile.resize((796,441),Image.Resampling.LANCZOS),(x,y+40))
    draw.line((24,1004,1640,1004),fill="#bfcac3",width=2)
    label(draw,24,1018,footer,23,color=MUTED)
    image.save(dest,quality=92,subsampling=0,optimize=True)


def old_frame(src,coast):
    # Original d02-wave-2.jpg at 100,75 (sand) and 100,600 (rock).
    y=75 if coast=="sand" else 600
    return src.crop((100,y,975,y+485)).resize((840,465),Image.Resampling.LANCZOS)


def crest_crop(im):
    # The registered rectangle includes the lip and the area directly beneath it.
    return im.crop((292,172,840,464))


def build(frames,out,evidence):
    def read(n):return Image.open(frames/(n+".ppm")).convert("RGB")
    stages=[("0.00 秒　沖のうねり","arrival"),("2.60 秒　前面が立つ","shoal"),
            ("3.45 秒　砕波","strike"),("5.60 秒　引き波","back")]
    switches=[("空中粒子 オン　／　水面泡 オン","strike"),
              ("空中粒子 オフ　／　水面泡 オン","no-air"),
              ("空中粒子 オン　／　水面泡 オフ","no-foam"),
              ("空中粒子 オフ　／　水面泡 オフ","clear")]
    for coast,ja in [("sand","砂浜"),("rock","岩岸")]:
        panel_grid([(ts,read(coast+"-"+name)) for ts,name in stages],
            f"{ja}　潮位 0 m、周期 6 秒、波長 15 m。岸の岩を目印に、波頭と濡れ先を追う。",out/f"wave-{coast}-cycle.jpg")
        panel_grid([(ts,read(coast+"-"+name)) for ts,name in switches],
            f"{ja}　3.45 秒で停止。カメラ・水面頂点・照明は同一。右下で波面の向きと奥行きを確認。",out/f"wave-{coast}-switches.jpg")
    old=Image.open(out.parents[1]/"figures"/"d02-wave-2.jpg")
    rows=[]
    for coast,ja in [("sand","砂浜"),("rock","岩岸")]:
        rows+=[(ja+"　保存済みの波頭",crest_crop(old_frame(old,coast))),
               (ja+"　修正案の波頭",crest_crop(read(coast+"-no-air")))]
    panel_grid(rows,"3.45 秒の同一範囲を拡大。両列とも空中粒子オフ・水面泡オン。波頭の右下で陰影のつながりを比べる。",out/"wave-dark-band.jpg")
