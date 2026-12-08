"""Typeset the Japanese review PDF from the committed PNGs (ReportLab + Pillow)."""
import argparse, json
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image

root=Path(__file__).resolve().parents[1]
images=root/'images'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--regular',default='C:/Windows/Fonts/BIZ-UDGothicR.ttc')
parser.add_argument('--bold',default='C:/Windows/Fonts/BIZ-UDGothicB.ttc')
parser.add_argument('--out',type=Path,default=root/'Futaiwa-09.1-02-review.pdf')
args=parser.parse_args()
for name,path in [('JP',args.regular),('Bold',args.bold)]:
    pdfmetrics.registerFont(TTFont(name,path,subfontIndex=0))
W,H=1024,720
c=Canvas(str(args.out),pagesize=(W,H),pageCompression=1,invariant=1)
c.setTitle('双岩沢 09.1-02｜葉と地表の採用前比較')
c.setAuthor('LifeRP')
metrics=json.loads((root/'metrics.json').read_text())
settings=json.loads((root/'source/settings.json').read_text(encoding='utf-8'))
ink='#20392F';green='#386A51';muted='#4F6257';paper='#F8F7F1'
page=0
def box(x,y,w,h,color):
    c.setFillColor(HexColor(color));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def txt(x,y,t,size=14,bold=False,color=ink):
    c.setFont('Bold' if bold else 'JP',size)
    c.setFillColor(HexColor(color));c.drawString(x,H-y,t)
def start(section,title,sub):
    global page
    page+=1
    c.bookmarkPage('p'+str(page));c.addOutlineEntry(title,'p'+str(page),0)
    box(0,0,W,H,paper)
    txt(32,28,'LifeRP   /   双岩沢   /   09.1-02',12,True,green)
    txt(650,28,section,12,False,muted)
    box(32,39,960,1,'#AEBBB0')
    txt(32,80,title,29,True)
    txt(33,106,sub,13,False,muted)
def end(criterion,status):
    box(32,630,960,1,'#BBC5B8')
    txt(32,655,'採用判断',13,True,green);txt(116,655,criterion,14,True)
    txt(32,680,status,12,False,muted)
    txt(32,705,'設計レビュー待ち   /   基準 cc3bdff',10,False,muted)
    txt(918,705,f'{page:02d} / 11',11,True,green)
    c.showPage()
def pic(name,x,y,w,h,crop=None,roi=False):
    path=(images/(name+'.png')) if isinstance(name,str) else name
    im=Image.open(path).convert('RGB')
    if crop:im=im.crop(crop)
    scale=min(w/im.width,h/im.height)
    iw,ih=im.width*scale,im.height*scale
    xx,yy=x+(w-iw)/2,y+(h-ih)/2
    c.drawImage(ImageReader(im),xx,H-yy-ih,iw,ih)
    if roi:
        for color,lw in [('#25382C',2.5),('#FFF4B0',1.0)]:
            c.setStrokeColor(HexColor(color));c.setLineWidth(lw)
            c.rect(xx+iw/3,H-yy-2*ih/3,iw/3,ih/3,stroke=1,fill=0)
def label(x,y,t):
    txt(x,y,t,14,True,green)
def small(x,y,t):
    txt(x,y,t,12,False,muted)

start('樹冠  /  無地','葉裏の輪郭を、無地で読む','林縁のナラ T044-079。幹・根・木の高さを固定し、全列から色、柄、透過の抜きを外した。')
for i,(key,title) in enumerate([('A','A　現行形状'),('B','B　前回の葉塊'),('D','D　親枝に沿う修正案')]):
    x=32+i*323
    label(x,138,title);pic('up-'+key+'-plain',x,148,314,196)
label(32,376,'同じ枝先を下から分離表示')
for i,key in enumerate(['B','D']):
    x=32+i*304
    pic('terminal-'+key,x,390,290,181)
    small(x,593,key+'　枝端1個／同じ倍率')
txt(653,425,'下面の見どころ',19,True)
for i,t in enumerate(['枝の延長方向に葉が続くか。','二つの先端の間と両脇に','空が入り、外縁の直線が','隣の葉まで続かないか。']):
    txt(653,461+i*24,t,15)
end('葉の量ではなく、枝に付く向き、輪郭の切れ込み、下面の折れで選ぶ。','同じ主光・補助光、目高1.62 m・縦70°。下段は同一枝の局所模型。実機の影と透過は未確認。')

start('樹冠  /  共通材','地上・見上げ・対岸で、同じ葉を追う','各行でカメラと光を固定。樹種ごとの材、16画素/mの仮柄、葉の透過判定、木部と株位置を共通化した。')
for i,t in enumerate(['A　現行形状','B　前回の葉塊','D　輪郭修正']):
    label(122+i*289,133,t)
for j,(view,t) in enumerate([('ground','地上'),('up','見上げ'),('valley','谷の俯瞰')]):
    y=142+j*159;txt(32,y+77,t,15,True)
    for i,key in enumerate(['A','B','D']):
        pic(view+'-'+key,112+i*291,y,282,151)
end('近くの板端と、遠くで幹だけが並ぶ区間の両方を見る。','3列とも成木5本の骨格変更はオフ。遠景の葉量・幹の見通しには樹種ごとの差が残る。')

start('樹冠  /  葉と成木の独立選択','葉の案と、成木5本の骨格を別々に選ぶ','林縁の同一地上目線。左列は前回の葉B、右列は新しい葉D。下段だけ既存成木5本の根張り・枝・主軸を変更。')
for j,(suffix,lab) in enumerate([('','標準骨格'),('5','5本を変更')]):
    for i,key in enumerate(['B','D']):
        x=35+i*481;y=130+j*235
        label(x,y,lab+'   /   葉 '+key)
        pic('ground-'+key+suffix,x,y+9,452,199)
n=metrics['leaf_triangles']
small(35,593,f'葉面の三角形数（骨格固定）　B {n["B"]:,}　／　D {n["D"]:,}。Dは葉先の追加透過平面を外し、切れ込みに面を使う。')
values=metrics['mean_projected_layers']
small(35,613,'画角内の平均被覆枚数 B→D　'+ '　／　'.join(label+f' {values[k]["B"]:.2f}→{values[k]["D"]:.2f}' for k,label in [('ground','地上'),('up','見上げ'),('valley','俯瞰')])+'（深度・透過棄却前）')
end('葉だけ、骨格だけ、両方、どちらも保留を部位・個体ごとに記録する。','見本内の面数。実機のピクセル重複、フレーム時間、GPU負荷の実測は別途必要。')

start('樹木  /  同縮尺','若木・標準木・大木の根元と梢','全てナラ、葉はD。左から R040-084、T044-084、T044-079。右のみ骨格変更あり。縦の刻みは1 m。')
for col,title in enumerate(['若木','標準の成木','大木の候補']):
    label(44+col*324,140,title)
for row,k in enumerate(['profiles','profiles-clay']):
    for col in range(3):
        offset=14+col*488
        pic(k,34+col*324,151+row*221,309,194,(offset,41,offset+480,341))
    small(35,359+row*220,'共通材　／　同じ物差し' if row==0 else '無地　／　同じ物差し')
end('根張り、最初の分岐高、枝の偏り、離れたときの上端が別々に読めるか。','大木の梢が根元視点で見切れても、立面で全高を追える。5本の採用対象は未決。')

start('地形  /  対象区間','谷の中で、修正する三つの区間を確かめる','採用済みの双岩沢を西側の上空から望む。輪は素材の変更を許す試験範囲。マスクと保護域によって内部も一部だけ変わる。')
pic('overview',31,145,630,394)
for i,(key,site) in enumerate(settings['sites'].items(),1):
    y=171+(i-1)*131;tx,tz=site['target'];ex,ez=site['eye']
    txt(685,y,str(i)+'　'+site['name'],18,True,green)
    txt(686,y+32,f'視点 X {ex:.2f} ／ Z {ez:.2f}',13)
    txt(686,y+55,f'注視 X {tx:.2f} ／ Z {tz:.2f}',13)
    small(686,y+78,f'編集半径 {site["radius"]:.1f} m')
small(32,581,'スケールは1ブロック＝1 m。表示に使う地形と木は全地点で同じ保存原本から復元した。')
end('採用範囲を三つの区間で指定する。他の斜面へ一律に広げない。','地面高・道・歩行判定・流路を固定。水の見た目・物理、斜面で足が浮く件は別工程。')

site_pages={
'slope':('斜面の足元で草土と露岩をつなぐ','斜面の地表分類と採用草花を重ねた。草の株元に短草色、岩の縁に土の斑を置く。','花の裏から岩の足元へ目を移し、土が戻る場所と岩の縁が読めるか。'),
'shoulder':('道肩の踏まれた土から、草の群れへ','踏み面は保持。道肩の外側だけで土と短草の画素を組み合わせ、既存株の根元へ短草色を寄せた。','道芯の裸地が明瞭で、土→疎らな短草→草群の順にたどれるか。'),
'edge':('林縁で土・草・石の境目を読む','露岩と土の接点を狙った林縁の同一地点。岩の裾に土、湿りか日陰があり凹んだ縁にだけ苔色を置く。','岩の張り出しと踏み面の硬い縁を残し、林床と下草の接点が途切れないか。')}
for pos,(key,site) in enumerate(settings['sites'].items(),1):
    title,change,criterion=site_pages[key]
    start('地形  /  区間 '+str(pos),title,change)
    ex,ez=site['eye'];tx,tz=site['target']
    for i,(v,t) in enumerate([('before','現行相当　／　既存の境界マスク'),('after','修正案　／　表面の局所変更')]):
        x=32+i*486;label(x,136,t)
        pic(key+'-'+v,x,145,470,212,roi=True)
        pic(key+'-'+v+'-crop',x,377,470,211)
    small(32,371,'枠内の寄り　／　中央272×170画素を3倍、最近傍拡大')
    small(32,612,f'視点 X {ex:.2f}・Z {ez:.2f}、目高1.62 m、縦70°。注視点 X {tx:.2f}・Z {tz:.2f}。左右で日時相当の光・草花・木・投影影を固定。')
    end(criterion,'自作の材見本と設計用投影影。実機の材・影・横移動での見え方は未確認。')

start('地形  /  原因の切り分け','斜面の波状帯は実機診断待ち','同じ斜面、同じ視点・形状・光。地表の材、面の向きによる明暗、投影影を順に切り替えた。植生の表示は固定。')
for i,(key,lab) in enumerate([('slope-before','材あり・面陰影あり・影あり'),('diagnostic-no-shadow','材あり・面陰影あり・影なし'),('diagnostic-material-unlit','材あり・面陰影なし・影なし'),('diagnostic-flat-shadow','一定材・面陰影あり・影あり'),('diagnostic-flat','一定材・面陰影あり・影なし'),('diagnostic-unlit','一定材・面陰影なし・影なし')]):
    x=32+(i%3)*323;y=139+(i//3)*234
    label(x,y,lab);pic(key,x,y+10,312,196)
end('元の指摘と同じ波状帯は未再現。実機で再現位置・向きと画面上の帯を先に固定する。','このCPUプレビュー固有の影の段や地形継ぎ目は、実機で見えた帯の原因・修正の証拠に含めない。')

start('既存項目  /  接合と林床','倒木の継ぎ目と、林床の造形を引き継ぐ','前回の局所標本を同条件のまま再掲。左から指摘の模式標本、修正形状、その無地表示。実際の地表は前の3地点で比較する。')
for j,(name,t) in enumerate([('log','倒木　／　共有断面で継ぎ目を閉じ、端の割れを残す'),('floor','路肩・林床　／　キノコの傘と軸、草花の段階、落ち葉と苔')]):
    label(32,145+j*235,t)
    for col in range(3):
        xx=14+col*488
        pic(root.parent/'images'/(name+'.png'),34+col*324,158+j*235,310,194,(xx,41,xx+480,341))
end('連続する倒木から地面が抜けず、割れと露根間の意図した空間は残るか。','実機での倒木ID・継ぎ目は未特定。T076-121の3根とT029-077の露根を保持。太いY字枝・落ち葉の折れは保留。')

start('採用票  /  次の実機','設計の選択と、次の試遊で確かめること','草花CとT076-121の根元J修正版は設計採用済み。今回の葉・骨格・地表の修正案は本人レビュー待ち。')
rows=[
('今回選ぶ形','葉B／D、骨格を変える個体ID、三地点の採用範囲を別々に記録する。','一部採用・差戻し可。対象、理由、判定者、日付、固定コミットを採用票へ。'),
('性能と波状帯','正常な別端末で dd9e57b と現候補の設定を揃え、林縁と砂礫で暖機後に測る。','正面→足元→正面の中央値・p95。全域提出、地表材、透過重複、影参照を別走にする。'),
('開始と歩行','コピーしたソロ世界が初回から尾根で始まり、コマンド・LAN不要で歩けること。','停止・再発進・横移動、根先・草花のちらつき、保存・再入場時の位置を実機で確認。'),
('踏み跡と回帰','未通行・一度・反復・回復の静的表現を維持。各遷移・保存復帰は未確認。','足浮きは人物・歩行アニメへ。水の外見・物理は09.1-03。土地の形の変更案は今回なし。'),
('納品と再開','比較PDF・元画像・編集原本・再開点を同じGitHubコミットから開く。','今後の双岩沢レビューも、PDFの直接納品とGitHub読み戻しを完了条件とする。')]
for i,(title,a,b) in enumerate(rows):
    y=143+i*93;box(32,y-7,4,52,'#A9B9A1')
    txt(49,y+14,title,16,True,green)
    txt(225,y+12,a,14);txt(225,y+39,b,13,False,muted)
end('本人が選ぶまで試遊版の採用は保留。異音があったPCでは負荷試験をしない。','影マップは現行の初期化で生成し、定常フレームでは参照する。FPS急落・異音の原因、実測値は未確認。')
c.save()
