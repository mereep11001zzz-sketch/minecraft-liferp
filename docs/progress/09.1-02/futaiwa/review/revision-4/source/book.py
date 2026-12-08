"""Assemble the Japanese review; the original 13 pages retain their links and numbers."""
import argparse
import io
import json
from pathlib import Path
from PIL import Image
from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--regular',default='C:/Windows/Fonts/BIZ-UDGothicR.ttc')
parser.add_argument('--bold',default='C:/Windows/Fonts/BIZ-UDGothicB.ttc')
parser.add_argument('--out',type=Path,default=root/'Futaiwa-09.1-02-trunk-120.pdf')
args=parser.parse_args()
for name,path in [('R',args.regular),('B',args.bold)]:
    pdfmetrics.registerFont(TTFont(name,path,subfontIndex=0))
W,H=1024,720
paper='#F9F8F2'; ink='#203B31'; green='#326249'; grey='#4D6357'; line='#B9C8BE'
metrics=json.loads((root/'metrics.json').read_text())
data=io.BytesIO()
c=Canvas(data,pagesize=(W,H),pageCompression=1,invariant=1)
titles=[]
def box(x,y,w,h,color):
    c.setFillColor(HexColor(color));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def txt(x,y,s,size=14,bold=False,color=ink):
    font='B' if bold else 'R'
    assert x+pdfmetrics.stringWidth(s,font,size)<W-8,(x,s,size)
    c.setFillColor(HexColor(color));c.setFont(font,size);c.drawString(x,H-y,s)
def pic(name,x,y,w,h,crop=None):
    with Image.open(root/'images'/(name+'.png')) as im:
        if crop: im=im.crop(crop)
        iw,ih=im.size
        scale=min(w/iw,h/ih)
        c.drawImage(ImageReader(im),x+(w-iw*scale)/2,H-y-(h+ih*scale)/2,iw*scale,ih*scale)
def head(title,subtitle):
    titles.append(title)
    box(0,0,W,H,paper)
    txt(32,28,'LifeRP    /    双岩沢    /    09.1-02',12,True,green)
    txt(801,28,'採用前レビュー　改訂４',13,True,green)
    box(32,39,960,1,line)
    txt(32,82,title,28,True);txt(32,110,subtitle,13,False,grey)
def foot(criterion,status):
    box(32,638,960,1,line);txt(32,664,'判断',13,True,green);txt(93,664,criterion,14,True)
    txt(32,692,status,12,False,grey);txt(925,704,f'{13+len(titles):02d} / 22',11,True,green)
    c.showPage()
ids=['T044-079','T042-092','T058-080','T056-071','T087-075']
for n,key in enumerate(ids):
    rec=metrics['connections'][key];width=rec['widths_m']
    head(f'{key}　主幹を下の二節からつなぐ',
         f'4頁下段の左から{n+1}本目。根元から {rec["start_y_m"]:.2f} mで再接続を始め、旧梢 {rec["joint_y_m"]:.2f} mを通り、梢 {rec["tip_y_m"]:.2f} mまでつなぐ。')
    for col,(view,zoom,label) in enumerate([('front','whole','正面・全体'),('front','detail','正面・接続部'),('oblique','whole','斜め45°・全体'),('oblique','detail','斜め45°・接続部')]):
        x=88+col*228
        txt(x,140,label,15,True,green)
        for row,variant in enumerate(['before','after']):
            pic(f'{key}-{view}-{zoom}-{variant}',x,149+row*222,210,212)
    txt(29,241,'修正前',14,True);txt(29,463,'修正案',14,True)
    txt(32,608,f'旧梢の幅 {width["old_tip"]*100:.1f} cm ／ 旧延長材の下端 {width["old_extension_base"]*100:.1f} cm。修正案は旧梢の位置で {width["new_joint"]*100:.1f} cm。',15,True)
    txt(32,629,'断面幅は四辺の平均。各列は上下で同じカメラ・無地材・光。拡大は旧梢と側枝の分岐を中心にした。',12,False,grey)
    foot('根から梢まで輪郭をたどり、接ぎ足しの段差と局所的なくびれが消え、分岐の膨らみが残るか。',
         '設計見本。木の高さ・根・既存の側枝の形状と位置は共通。葉の厚みと個体の幹径は別票。')
head('同じ高さの成木で、幹・根・主枝の太さを選ぶ','葉なし・同縮尺・同じ光。同じ樹種 wind_oak の成木3本を元の高さで表示。5本の伸長と接続修正はオフ。')
widths=metrics['widths']
for i,(key,kind) in enumerate(zip(widths,['細身','中太','太幹'])):
    x=89+i*305
    v=widths[key]
    txt(x,141,kind+'　'+key,16,True,green)
    txt(x,163,f'高さ {v["height"]:.2f} m　開け方 {v["openness"]:.2f}',12,False,grey)
    for j,version in enumerate(['before','after']):
        pic(f'{key}-width-{version}',x,171+j*216,251,196)
        m=v[version]
        txt(x,383+j*216,f'胸高 {100*m["stem_1m30"]:.0f} ・ 根 {100*m["max_root_reach"]:.0f} ・ 枝 {100*m["scaffold_mid"]:.0f} cm',13,True)
txt(28,258,'現行',14,True);txt(28,480,'径の案',14,True)
txt(32,626,'胸高は地上1.30 mの四辺平均、根は幹軸から根の最遠点までの水平距離、枝は主枝各区間の中央断面幅の中央値。',12,False,grey)
foot('細身でも根元が座り、太幹は主枝が荷重を受ける形に見えるか。中太は比較の基準として固定。','設計見本。高さ・枝先・葉の量と位置は固定。露根の先は採用地表に合わせる。')
head('林縁を歩く目線で、3種類の幹径を見る','同じ場所・同じ光・同じAの葉。目高1.62 m、縦画角70°、カメラは X35.20／Z81.50。変更対象は前頁の3本。')
for i,(version,label) in enumerate([('before','現行の幹径'),('after','幹径を混ぜた案')]):
    x=32+i*485
    txt(x,141,label,16,True,green)
    pic('edge-'+version,x,153,473,281)
txt(32,458,'上図の胸高付近を同じ倍率で拡大　　各組の左が現行、右が径の案',13,True)
for i,(key,kind) in enumerate(zip(widths,['細身','中太','太幹'])):
    x=32+i*323
    cx,cy=metrics['views']['edge']['chest_pixels'][key]
    for j,v in enumerate(['before','after']):
        pic('edge-'+v,x+j*152,473,146,112,(cx-56,cy-44,cx+56,cy+44))
    txt(x,613,f'{kind}  {key}',14,True,green)
foot('手前の細身、右奥の中太、左奥の太幹を見分け、樹冠の下に同じ太さの列が続いて見えないか。','設計カメラの一地点。歩行時の見え方、足元のフレーム時間は実機未確認。')
head('安定120 FPSを、両地点の各区間で判定する','実機試験票　／　基準PCは提案段階。実測なし。異音がしたPCは対象外。')
blocks=[
('01　基準環境を確定','正常な別PCの候補：Ryzen 5 7600、RTX 4060 8 GB、RAM 32 GB、SSD。','1920×1080等倍・描画優先（Fancy）・描画16／演算12チャンク・FOV 70°。','ゲームとドライバのFPS上限なし、VSyncオフ。密度・影・距離・版別設定を照合する。'),
('02　同じ試行を再生','旧 dd9e57b／指摘の現行候補／修正版を、林縁と草の少ない砂礫で各5組。','60秒以上暖機。静止は正面①→足元85°→正面②を各15秒。飛行も同じ3姿勢で各5通過。','高度・速度・経路・時刻・天候固定。各通過は3秒。模様が動く地表領域をframe IDと結ぶ。'),
('03　各区間で判定','各試行・各区間のp95 ≦ 8.33 ms。飛行は各通過と同一試行・姿勢の合算を確認。','中央値・p99・最大・引っかかりの時刻と件数、足元差、正面復帰差を残す。','旧版との反復幅による比較も継承。設定を削った走行は診断用。結果を混ぜない。'),
('04　原因を分ける','同画角で地面判定の実行／記録再生と、選択枠オン／オフを独立に切り替える。','次に画面外提出→地表材→草葉の重なり→影参照を一つずつ変更し、通常に戻す。','模様と時間は別列。正常な基準PCの確定・旧現行修正の比較・足元改善確認まで未判定。')]
for i,(tag,a,b,d) in enumerate(blocks):
    y=151+i*119
    box(32,y-15,5,92,'#ACBDA8');txt(49,y,tag,17,True,green)
    for j,s in enumerate([a,b,d]):txt(54,y+25+22*j,s,14)
foot('通常画質で絶対目標と旧版との比較を満たし、足元急落と復帰後の悪化を実測で確認する。','判定欄は未実施。コピーしたソロ世界の尾根開始、コマンド・LAN不要も次の試遊版の受け入れ条件。')
head('採用票　部位ごとに判断と根拠を残す','草花C・T076-121の根元J修正版は設計採用済み。以下は今回のレビュー対象。採用・部分採用・差戻し・保留を行ごとに記入。')
rows=[
('1–3','葉の量','A／控えめ／しっかり。枝越しの隙間と樹冠の厚み。','設計見本'),
('4','成木5本の骨格','高さ・根・枝位置を個体IDと部位ごとに選択。','設計見本'),
('14–18','主幹の接続','正面・斜め、全体・寄り。段差、くびれ、分岐の膨らみ。','設計見本'),
('19–20','幹径の個体差','同樹種・同程度の高さ。幹・根・主枝、林縁の混じり方。','設計見本'),
('5','斜面の足元','通常と寄り。草の生え際と露岩の硬い縁。','設計／旧地点写真'),
('6','道肩','通常と寄り。裸地から短草と群生へ移る順序。','設計／旧地点写真'),
('7','林縁の地表','通常と寄り。土・露岩・下草の根元のつながり。','設計／旧地点写真'),
('8','斜面の波状帯','元の発生位置を固定し、材・影・面陰影を切り分ける。','実機指摘／未再現'),
('9','倒木の継ぎ目','連続部の隙間を閉じ、自然な割れ・露根の間を保つ。','実機指摘／修正未確認'),
('10–12・21','安定120 FPS','両地点の正面・足元・飛行・復帰。各p95 ≦ 8.33 ms。','実機指摘／未計測')]
for x,t in [(32,'頁'),(148,'項目'),(335,'判定の対象'),(808,'根拠・状態')]:txt(x,145,t,14,True,green)
for i,row in enumerate(rows):
    y=179+i*41
    box(32,y-23,956,1,line)
    for x,s in zip([32,148,335,808],row):txt(x,y,s,13,x==148)
txt(32,601,'採用記録：対象頁・ID／選択／理由／判定者・日付／固定SHA。踏み跡4状態は静的設計を継承し、遷移・保存は未確認。',13)
foot('設計採用後にDotsが固定コミットから実装目標を作成。性能の合格と試遊版の採用は別途記録。','維持：1ブロック＝1 m、地形高・道・歩行判定・流路。試遊版と水工程は足元急落の改善確認まで保留。')
c.save()
writer=PdfWriter()
writer.append(root.parent/'revision-3/Futaiwa-09.1-02-A-review.pdf')
for i,page in enumerate(writer.pages):
    buf=io.BytesIO()
    c=Canvas(buf,pagesize=(W,H),invariant=1)
    box(27,694,973,20,paper)
    txt(32,707,'現行の採用票 22頁　／　幹の接続 14–18頁　／　幹径 19–20頁　／　安定120 FPSの基準 21頁',10,False,grey)
    txt(925,707,f'{i+1:02d} / 22',11,True,green)
    c.save();buf.seek(0);page.merge_page(PdfReader(buf).pages[0])
data.seek(0);writer.append(PdfReader(data))
for i,title in enumerate(titles):writer.add_outline_item(title,13+i)
writer.add_metadata({'/Title':'LifeRP 双岩沢｜成木の幹と安定120 FPS','/Author':'LifeRP'})
with args.out.open('wb') as f:writer.write(f)
