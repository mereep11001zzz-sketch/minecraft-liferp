"""Redraw the phase-owned supplementary evidence. Inputs and labels are review fixtures."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math, random
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'figures'
DEST.mkdir(exist_ok=True)
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-'
def font(n,b=False):
    return ImageFont.truetype(FONT+('Bold' if b else 'Regular')+'.ttc',n,index=0)
ink='#213831'; muted='#4c6560'; line='#b8c9bc'; green='#276150'; red='#954632'; water='#498797'; card='#faf8ef'; bg='#f1f1e6'
def t(d,p,s,n=30,c=ink,b=False): d.text(p,s,fill=c,font=font(n,b),stroke_width=0)
def canvas():
    im=Image.new('RGB',(1600,830),bg);return im,ImageDraw.Draw(im)
def cardbox(d,xy):
    d.rounded_rectangle(xy,16,fill=card,outline=line,width=2)
def arrow(d,a,b,c,w=7):
    d.line([a,b],fill=c,width=w)
    angle=math.atan2(b[1]-a[1],b[0]-a[0])
    pts=[b]+[(b[0]-21*math.cos(angle+v),b[1]-21*math.sin(angle+v)) for v in (-.44,.44)]
    d.polygon(pts,fill=c)
def label(d,x,y,tag,title):
    t(d,(x,y),tag,23,muted,True);t(d,(x,y+44),title,34,ink,True)
def arrowline(d,points,c,w=7):
    d.line(points,fill=c,width=w,joint='curve'); arrow(d,points[-2],points[-1],c,w)
def save(im,name):
    im.save(DEST/(name+'.png'),optimize=True)
def geology():
    im,d=canvas();rnd=random.Random(981)
    top=196
    for i,(name,meta) in enumerate([('既存の緻密な岩盤','固定地盤　R1'),('気泡を含む岩片','固化受渡　V1'),('くぼみに乗る灰層','堆積ロット　A1')]):
        x=24+i*525
        cardbox(d,(x,20,x+505,666));label(d,x+22,46,name,meta)
        z=x+38;w=430;h=233
        d.rectangle((z,top,z+w,top+h),fill='#e5e1d2')
        if i<2:
            d.polygon([(z,top+62),(z+74,top+43),(z+141,top+58),(z+224,top+30),(z+315,top+42),(z+w,top+22),(z+w,top+h),(z,top+h)],fill=['#695a53','#615853'][i])
            for j in range(65):
                xx=z+rnd.randrange(8,400);yy=top+rnd.randrange(73,216)
                if i and j%2==0:
                    rr=rnd.choice([5,8,10,13]);d.polygon([(xx-rr,yy),(xx-rr+2,yy-rr//2),(xx+2,yy-rr),(xx+rr,yy-2),(xx+rr-2,yy+4),(xx+2,yy+rr//2)],fill='#403e3d');d.line((xx-rr,yy+2,xx-1,yy+rr//2),fill='#918176',width=2)
                else: d.rectangle((xx,yy,xx+rnd.randint(7,20),yy+3),fill=rnd.choice(['#776a64','#60554f','#807067']))
            if not i:
                d.line([(z+78,top+42),(z+111,top+106),(z+99,top+123),(z+129,top+171),(z+120,top+h)],fill='#413d39',width=7)
                d.line([(z+131,top+169),(z+180,top+141),(z+223,top+149)],fill='#433e39',width=4)
        else:
            bed=[(z,top+74),(z+95,top+99),(z+170,top+154),(z+286,top+168),(z+w,top+88)]
            d.polygon(bed+[(z+w,top+h),(z,top+h)],fill='#655953')
            d.polygon([(z,top+74),(z+95,top+82),(z+180,top+75),(z+281,top+71),(z+w,top+88)]+bed[::-1],fill='#ada08c')
            for j in range(70):
                xx=rnd.randrange(115,310);yy=rnd.randrange(84,120)
                d.rectangle((z+xx,top+yy,z+xx+4,top+yy+2),fill='#8e8273')
            d.line(bed,fill='#4f4944',width=4)
            d.line((z+277,top+73,z+277,top+163),fill='#514e45',width=4)
            d.line((z+266,top+74,z+287,top+74),fill=ink,width=4);d.line((z+266,top+163,z+287,top+163),fill=ink,width=4)
        lines=[('露頭と割れ目を対応させる。','切り出し量のみを岩盤から引く。'),('割れた面にも空隙が残る。','固化と放熱が済んだロットを受領。'),('厚みのある部分だけを採取する。','同じ面積では厚みが先に減る。')][i]
        t(d,(x+22,469),lines[0],26);t(d,(x+22,521),lines[1],23,muted)
    t(d,(34,696),'灰の試料　採取面積 1.00 m² × 厚さ 0.10 m = 0.10 m³',34,ink,True)
    t(d,(34,758),'0.04 m³ を回収した後は 0.06 m³。面積一定の試料で厚さ 0.06 m。密度・含水・空隙率は別の入力。模式断面。',25,muted)
    save(im,'d05-layers')
def access(owner):
    im,d=canvas()
    if owner=='d09':
        for i in range(2):
            x=24+i*790;cardbox(d,(x,20,x+761,680))
            label(d,x+25,46,['開口時　正面に乾いた帯','閉塞時　別口へ移動'][i],['棚から玄関へ','同じ敷居の手前で曲がる'][i])
            X=x+32;Y=185;d.rectangle((X,Y,X+696,Y+330),fill='#e0d9c4')
            d.rectangle((X+195,Y,X+695,Y+95),fill='#c7b9a1')
            d.rectangle((X+300,Y+48,X+414,Y+95),fill='#a59072');d.rectangle((X+560,Y+48,X+646,Y+95),fill='#a59072')
            ybank=Y+165
            extent=[[(X,Y+202),(X+148,Y+179),(X+252,Y+210),(X+340,Y+251),(X+218,Y+300),(X,Y+300)],[(X,Y+136),(X+174,Y+117),(X+299,Y+93),(X+419,Y+94),(X+440,Y+154),(X+394,Y+238),(X+202,Y+311),(X,Y+312)]][i]
            d.polygon(extent,fill='#89b7bf'); d.line(extent[0:5],fill=water,width=4)
            t(d,(X+288,Y+2),'正面',25);t(d,(X+546,Y+2),'高い別口',25)
            pts=[(X+484,Y+298),(X+482,Y+187),(X+365,Y+167),(X+360,Y+104)] if not i else [(X+484,Y+298),(X+498,Y+220),(X+600,Y+194),(X+600,Y+104)]
            arrowline(d,pts,green,8)
            t(d,(x+26,546),['接続した乾いた有効幅 0.90 m','正面の乾いた有効幅 0 m'][i],27,ink,True)
            t(d,(x+26,604),['比較用の必要幅 0.65 m → 正面を選べる。','別口 0.90 m → 陸側の経路が連続する。'][i],23,muted)
        t(d,(38,710),'同じ入口・支持面・人物外形。水域を横切る飛び移りを経路に数えない。',32,ink,True)
        t(d,(38,768),'図は幅の判定用平面。数値は図の試験入力。雨や設備の状態だけでは入口の通行を確定できない。',25,muted)
    else:
        for i in range(2):
            x=24+i*790;cardbox(d,(x,20,x+761,680))
            label(d,x+25,46,['A　乾燥','B　同じ車路に滞水'][i],['車幅の左右が支持帯に入る','右輪の列が冠水域を横切る'][i])
            left=x+155;right=x+610;Y=181;d.rectangle((left-44,Y,right+44,Y+330),fill='#cbbfaa')
            d.rectangle((left,Y,right,Y+330),fill='#62645f')
            for j in range(7):d.rectangle(((left+right)//2-4,Y+j*52,(left+right)//2+4,Y+j*52+25),fill='#ccc8ae')
            if i:d.polygon([(right-93,Y),(right,Y),(right,Y+247),(right-43,Y+253),(right-101,Y+191),(right-120,Y+100)],fill='#86afb5')
            xl=left+245;xr=right-104
            for xx in (xl,xr):d.line((xx,Y+315,xx,Y+19),fill='#e0c68c',width=7)
            yc=Y+263 if i else Y+146
            d.rounded_rectangle((xl-12,yc-52,xr+12,yc+64),12,fill='#c2beaa',outline='#3d483e',width=4)
            d.rectangle((xl+8,yc-35,xr-8,yc-9),fill='#78918a')
            for xx in (xl,xr):
                for yy in (yc-34,yc+39):d.rectangle((xx-10,yy-5,xx+10,yy+15),fill='#343a32')
            if i:d.line((left,Y+210,right,Y+210),fill='#d9b089',width=6)
            t(d,(x+26,548),['左右輪の先を乾いた帯でたどれる。','右輪の先で水深 0.16 m（比較入力）。'][i],27,ink,True)
            t(d,(x+26,606),['進行方向・積載・車幅は両図で共通。','試験上限 0.10 m を超え、手前で停止・迂回。'][i],23,muted)
        t(d,(36,708),'同じ地面でも、歩行者の乾いた帯と、車輪が二列そろう帯は別々に照会する。',31,ink,True)
        t(d,(36,768),'上面模式図。停止線は判断位置。停止距離・制動応答の実測値は未取得。',25,muted)
    save(im,owner+('-access' if owner=='d09' else '-road'))
def recovery():
    im,d=canvas()
    label(d,40,26,'閉塞側の続き　／　収支の試験入力','止雨、開口の復旧、残水の解消を三つの時刻に分ける')
    x0,x1,y0,y1=147,1445,212,591
    xs=[x0,x0+(x1-x0)*10/27,x0+(x1-x0)*15/27,x1];ys=[y1,y0,y0,y1]
    for value in [0,30,60,90,120]:
        yy=y1-(y1-y0)*value/120;d.line((x0,yy,x1,yy),fill=line,width=2)
        t(d,(x0-90,yy-22),str(value),24,muted)
    t(d,(34,158),'残水 L',25,ink,True)
    d.polygon(list(zip(xs,ys))+[(x1,y1),(x0,y1)],fill='#a6c6c4');d.line(list(zip(xs,ys)),fill=water,width=8)
    for xx,yy,time in zip(xs,ys,[0,10,15,27]):
        d.ellipse((xx-8,yy-8,xx+8,yy+8),fill=ink);t(d,(xx-19,y1+13),str(time)+' s',25,ink,True)
    for xx,name in zip(xs[1:],['止雨','設備が復旧','残水ゼロ']):
        t(d,(xx-65,146),name,25,green,True)
    t(d,(39,686),'0–10 s　流入 12 L/s・受入 0　　10–15 s　閉塞中の残水 120 L　　15–27 s　実受入 10 L/s',28,ink,True)
    t(d,(40,754),'全区間で降雨流入 120 L = 設備の累積受取 120 L ＋ 最終残水 0 L。乾燥・泥・道路の再開は別照会。',25,muted)
    save(im,'d23-recovery')
if __name__=='__main__':
    geology()
    access('d09')
    access('d19')
    recovery()
