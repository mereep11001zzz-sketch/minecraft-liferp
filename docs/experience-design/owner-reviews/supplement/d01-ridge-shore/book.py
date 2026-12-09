"""Keep the 39 original page locations and insert new decision surfaces on pages 40–49."""
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
from io import BytesIO
import sys
import fitz
from PIL import Image
from coast_scene import HERE
sys.path.insert(0,str(HERE.parent/'d01'))
from append import prepare_font

SHORE=HERE.parent/'d02-sky-shore'
VOLCANO=HERE.parent/'d05-v/surface-r2'
PAPER=(.975,.974,.95);INK=(.075,.16,.145);GREEN=(.09,.35,.27);MUTE=(.27,.35,.30);LINE=(.77,.80,.74)
TOTAL=49
ENTRIES=[
 (40,'尾根の通常目線','23頁のマツの根元から、露岩の端へ','normal'),
 (41,'尾根の遠景','左の稜線が直線になる理由','far'),
 (42,'露岩の接写','岩の張り出しと、土に戻る縁','detail'),
 (43,'海岸木 127','低く曲がった幹から、葉が広がるまで','tree'),
 (44,'樹種・立地・成長','四つの樹冠を同じ縮尺で読む','species'),
 (45,'川岸','乾いた踏み面と、砂礫がたまる肩','river'),
 (46,'砂浜','裸砂から草の根元、海岸の成木へ','sand'),
 (47,'岩礁','白波が引いた岩棚と、割れ目に残る土','rock'),
 (48,'火山試験地','火口・溝・古い岩棚を同じ地形で読む','crater'),
 (49,'草花 C','同じ縮尺で見る、足元の三株','herbs')]
NOTES={
40:['水平距離 11.2 m。右奥の成木は同じ位置にあり、中央の T076-121 の太枝と左手前の枝葉も両列で固定。','右の岩のかたまりの手前に、礫の短い縁と土が入る。地形の大きな傾きは四隅高のまま。','同じ恒常光、水平画角80°。判定票の横移動映像 1.47秒はこの立点。草花Cと根元Jも共通。'],
41:['水平距離 20.5 m。足元から樹冠を引いて、土・短草・露岩・砂礫のまとまりを一画面で照合する。','左の直線は撮影区域の南端。輪郭を引いた六点が Z127.75〜127.97 m に集中する。全景は下書き。','別提案　南隣の実地形との接続を設計する場合に、測域と支持面を独立して審査する。'],
42:['40頁の足場から注視点を下げ、水平画角を56°にした。両列で同じ距離と方向光を使用。','右の暗い側面は立体の手前縁。淡い礫は地表の画素。中央の二本の縁が平行に読める箇所は再判定。','表示用に76三角面を追加。判定票の横移動映像 4.47秒はこの立点。岩鼻の支持・接触は未検証。'],
43:['14・24頁の砂浜個体127と同じ幹、太枝、根。正面は低い主枝の上、下段は葉群の裏と空の窓を見る。','幹・根・主枝の110三角面を座標一致で継承。新梢を主枝の途中にも付け、葉先を傾けた透過面で組んだ。'],
44:['水平の正投影。4本とも23画素/mで表示し、1 mの作図単位と画面上の表示倍率を区別した。','若マツは37頁右の葉量。海岸の木では横への広がり、川辺では高い位置の分岐を指す。'],
45:['川側の同じ目線から洗い場を見る。ハンノキ T061-094 の根の手前に草花C、その先に砂礫の棚がある。','12 m四方のbank原本で地表材・UVを比較。根・踏み面の座標、水位、流れ、光を左右で固定した。','下書き　左側で道材の境が直角に折れる。濡れ際と上陸口はD02の同じ図で照合。'],
46:['5.60秒の引き波。植生のない前浜から、小岩の背後に細粒土の残る帯、草のある高い側を順に追う。','地盤、植栽点、波、風、光は共通。右では上縁の草と地表材の境、低い枝から開く樹冠が読める。','下書き　濡れた帯が岸に沿って幅広く続く。D02と同じ原図で、水と地表の両方を確認。'],
47:['5.60秒の引き波。段鼻の裸岩、割れ目の背後、土のたまる高さの順に見る。水側のD02と同じ画像。','左右で支持面・波・濡れ・光・植栽位置は共通。手前の岩の筋と岸際の白線は別々にたどる。','下書き　中央の岩棚に平行な段が続く。無印での上陸、干満時の滑りは実機未検証。'],
48:['D05-V 15頁と同じ原図。火口・流下溝・古い西棚を固定。新しく堆積した床面はD05-Vが担当する。','画面左上の地形の切れと、西側段丘の繰返しが残る。中央部の接触縁だけで全景を合格にしない。','下書き　支流の影響域を限定する別提案と断面はD05-V 16頁。旧退路の実歩行は未確認。'],
49:['草・花Cの採用原本から株を抜き出し、同じ光・縮尺で元位置の地表断面に戻した。','左は尾根の束草949（高さ0.78 m）、中央は川辺の束草4249（0.26 m）、右は輪花367（0.87 m）。','株元の埋まりと葉先の輪郭、花茎の高さにより陰影が変わる。下の色見本は原稿の16×16画素。']}
INDEX=[(40,'40–42　尾根の斜面・露岩','23頁の同じ成木。通常、遠景、足元。'),(43,'43–44　海岸の枝と葉','14・24頁の個体127。37頁の若マツを併置。'),(45,'45–47　川岸・砂浜・岩礁','D02と共通の岸。水位・光・波位相を揃えた対。'),(48,'48–49　火口と岩棚・草花C','D05-Vと共通の火山、元位置に戻した草花。')]
def picture(page,path,rect):
    with Image.open(path) as im:
        w,h=im.size
    scale=min(rect.width/w,rect.height/h);cx=(rect.x0+rect.x1)*.5;cy=(rect.y0+rect.y1)*.5
    page.insert_image(fitz.Rect(cx-w*scale/2,cy-h*scale/2,cx+w*scale/2,cy+h*scale/2),filename=str(path))
def render(source,output):
    doc=fitz.open(source)
    assert len(doc)==39
    words=''.join(c for c in Path(__file__).read_text() if c.isprintable())+'０１２３４５６７８９　'
    with TemporaryDirectory() as td:
        font=prepare_font(words,Path(td)/'review.ttf')
        def write(page,x,y,msg,size=13,color=INK):
            if x+font.text_length(msg,fontsize=size)>947:raise ValueError(msg)
            page.insert_font(fontname='D01R2',fontbuffer=font.buffer)
            page.insert_text((x,y),msg,fontname='D01R2',fontsize=size,color=color)
        def fill(pg,coord,color=PAPER):pg.draw_rect(fitz.Rect(*coord),color=None,fill=color)
        def goto(pg,r,idx):pg.insert_link({'from':r,'kind':fitz.LINK_GOTO,'page':idx-1})
        def bottom(pg,num):
            pg.draw_line((32,627),(928,627),color=LINE,width=.6)
            write(pg,32,651,'D01　地形・植生',12,GREEN)
            status='下書き' if num in (41,45,46,47,48) else '採用待ち'
            write(pg,245,651,'比較は画面全体で記録　／　'+status,11,MUTE)
            write(pg,854,651,f'{num:02} / {TOTAL}',12,GREEN)
        updated={13:(48,'固定地形'),14:(43,'海岸木'),23:(40,'尾根'),24:(43,'海岸木')}
        for n in range(2,40):
            pg=doc[n-1]
            fill(pg,(622,7,930,39))
            mark='比較履歴　／　保存点 3301c22'
            if n in updated:
                dest,topic=updated[n]
                mark=f'比較履歴　／　現行の{topic}　→　{dest}頁'
            if n==37:mark='比較基準　／　若マツ OK の見え方'
            if n in (38,39):mark='局所検査　／　背景を含めると下書き'
            write(pg,661,31,mark,12,GREEN)
            fill(pg,(830,632,930,662));write(pg,854,652,f'{n:02} / {TOTAL}',12,GREEN)
        for n,kind,heading,tag in ENTRIES:
            pg=doc.new_page(width=960,height=666);fill(pg,(0,0,960,666))
            write(pg,32,38,'LifeRP　／　D01',16,GREEN)
            write(pg,667,36,'設計比較　／　'+kind,13,GREEN)
            pg.draw_line((32,49),(928,49),color=LINE,width=.8)
            write(pg,32,94,heading,26)
            if tag in ('normal','detail','far','river','sand','rock'):
                source_dir=HERE if tag in ('normal','detail','far') else SHORE
                key='ridge-'+tag if source_dir==HERE else tag
                for x,label,file in [(32,'A　現行相当・同条件の対照','before'),(490,'B　修正案','after')]:
                    write(pg,x,146,label,14,GREEN)
                    picture(pg,source_dir/(key+'-'+file+'.jpg'),fitz.Rect(x,156,x+438,440))
                if tag=='far':write(pg,32,468,'左の稜線　／　測域の端',15,GREEN)
                elif tag=='detail':write(pg,32,468,'中央の二つの張り出し　／　表面の模様と側面',15,GREEN)
                elif tag=='normal':write(pg,32,468,'同一個体 T076-121　／　根元Jのある斜面',15,GREEN)
                else:write(pg,32,468,'岸の位置、植生の足元、奥の輪郭までを一つの画面として比較',15,GREEN)
            elif tag=='tree':
                for c,file in enumerate(('before','after')):
                    x=35+c*451;write(pg,x,125,['A　保存版の個体127','B　修正案'][c],13,GREEN)
                    for r,v in enumerate(('eye','under')):
                        frame=fitz.Rect(x,132+r*180,x+435,303+r*180)
                        picture(pg,HERE/f'coast-{v}-{file}.jpg',frame)
                        write(pg,x,150+r*180,['水平','見上げ'][r],11,MUTE)
            elif tag=='species':
                picture(pg,HERE/'registered-trees.jpg',fitz.Rect(30,122,930,490))
            elif tag=='herbs':
                picture(pg,HERE/'registered-plants.jpg',fitz.Rect(30,115,930,373));picture(pg,HERE/'material-cells.png',fitz.Rect(35,388,925,484))
            elif tag=='crater':
                picture(pg,VOLCANO/'fixed-basin.jpg',fitz.Rect(32,108,928,489))
            for j,row in enumerate(NOTES[n]):write(pg,32,514+33*j,row,14 if j==0 else 13,INK if j==0 else MUTE)
            bottom(pg,n);goto(pg,fitz.Rect(25,625,175,664),1)
        for old,(dest,_) in updated.items():
            goto(doc[old-1],fitz.Rect(625,7,928,39),dest)
        # Preserve physical locations of inherited pages and their return links.
        pg=doc[0]
        # Shared annotation objects on p.34 must survive the new cover.
        doc.xref_set_key(pg.xref,'Annots','[]')
        pg=doc.reload_page(pg)
        pg.add_redact_annot(pg.rect,fill=PAPER);pg.apply_redactions()
        write(pg,34,44,'LifeRP　／　地形・植生・水辺の陸側',15,GREEN)
        write(pg,34,109,'尾根から、水際まで',36)
        write(pg,34,146,'D01　画面全体の比較　／　改訂の入口',17,GREEN)
        picture(pg,HERE/'ridge-far-after.jpg',fitz.Rect(412,52,928,242))
        write(pg,34,201,'地形の支持面と道、草花Cと根元Jを固定。',14)
        write(pg,34,228,'1ブロック＝1 m。表面の基準は16画素/m。',14)
        for i,(n,label,detail) in enumerate(INDEX):
            y=277+i*60;pg.draw_line((33,y-12),(927,y-12),color=LINE,width=.7)
            write(pg,35,y+14,label,17,GREEN);write(pg,420,y+14,detail,14)
            goto(pg,fitz.Rect(33,y-13,926,y+40),n)
        write(pg,35,544,'2–36頁は過去の比較。37頁は若マツのOK基準、38–39頁は地表の局所検査。',14)
        write(pg,35,576,'41頁の測域端、45–47頁の三つの岸、48頁の火口と西棚は下書き。歩行・横断は未検証。',14)
        bottom(pg,1)
        bookmarks=[[1,'D01　尾根から、水際まで',1],[1,'比較履歴',2],[1,'若マツの比較基準',37]]+[[1,k,n] for n,k,h,t in ENTRIES]
        doc.set_toc(bookmarks)
        doc.save(output,garbage=4,deflate=True)
if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('out',type=Path);args=ap.parse_args();render(args.source,args.out)
