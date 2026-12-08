"""Generate the fixed 13-page Japanese design review (ReportLab/Pillow)."""
import argparse, io, json, subprocess
from pathlib import Path
from PIL import Image
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader

root=Path(__file__).resolve().parents[1]
review=root.parent
img=root/'images'
old=review/'revision-2/images'
trial=review.parent/'trial'
arg=argparse.ArgumentParser(description=__doc__)
arg.add_argument('--regular',default='C:/Windows/Fonts/BIZ-UDGothicR.ttc')
arg.add_argument('--bold',default='C:/Windows/Fonts/BIZ-UDGothicB.ttc')
arg.add_argument('--out',type=Path,default=root/'Futaiwa-09.1-02-A-review.pdf')
args=arg.parse_args()
for name,p in [('JP',args.regular),('B',args.bold)]:
    pdfmetrics.registerFont(TTFont(name,p,subfontIndex=0))
metrics=json.loads((root/'metrics.json').read_text())
sites=json.loads((review/'revision-2/source/settings.json').read_text(encoding='utf-8'))['sites']
W,H=1024,720
c=Canvas(str(args.out),pagesize=(W,H),pageCompression=1,invariant=1)
c.setAuthor('LifeRP');c.setTitle('双岩沢 09.1-02｜Aの葉と地表の仕上げ・足元診断')
ink='#23382E';muted='#51675B';green='#326249';paper='#F9F8F2';rule='#B8C4B9'
page=0
def rect(x,y,w,h,color):
    c.setFillColor(HexColor(color));c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def text(x,y,s,sz=14,b=False,color=ink):
    c.setFillColor(HexColor(color));c.setFont('B' if b else 'JP',sz);c.drawString(x,H-y,s)
def begin(group,title,sub):
    global page
    page+=1
    c.bookmarkPage('p'+str(page));c.addOutlineEntry(title,'p'+str(page),0)
    rect(0,0,W,H,paper);text(32,28,'LifeRP    /    双岩沢    /    09.1-02',12,True,green)
    text(735,28,group,12,True,muted);rect(32,39,960,1,rule)
    text(32,81,title,29,True);text(33,106,sub,13,False,muted)
def end(criterion,state):
    rect(32,629,960,1,rule);text(32,654,'採用判断',13,True,green)
    text(115,654,criterion,14,True);text(32,680,state,12,False,muted)
    text(32,705,'詳細設計   /   基準 6b204be   /   試遊版の採用保留',10,False,muted)
    text(923,705,f'{page:02d} / 13',11,True,green);c.showPage()
def picture(path,x,y,w,h,crop=None,mark=None):
    if isinstance(path,str):path=img/(path+'.png')
    if path.exists():im=Image.open(path).convert('RGB')
    else:
        repo=Path(subprocess.check_output(['git','-C',str(root),'rev-parse','--show-toplevel']).decode().strip())
        buf=subprocess.check_output(['git','-C',str(repo),'show','HEAD:'+path.relative_to(repo).as_posix()])
        im=Image.open(io.BytesIO(buf)).convert('RGB')
    if crop:im=im.crop(crop)
    iw,ih=im.size
    scale=min(w/iw,h/ih);dw,dh=iw*scale,ih*scale
    xx,yy=x+(w-dw)/2,y+(h-dh)/2
    c.drawImage(ImageReader(im),xx,H-yy-dh,dw,dh)
    if mark:
        l,t,r,b=mark
        for col,lw in [('#354D3F',2.6),('#FFEBB1',1.1)]:
            c.setStrokeColor(HexColor(col));c.setLineWidth(lw)
            c.rect(xx+l*scale,H-yy-b*scale,(r-l)*scale,(b-t)*scale,stroke=1,fill=0)
def label(x,y,t):text(x,y,t,14,True,green)
def note(x,y,t):text(x,y,t,12,False,muted)
def block(y,title,first,second):
    rect(32,y-14,4,57,'#ACBDA8');text(49,y+4,title,16,True,green)
    text(239,y+2,first,14);text(239,y+29,second,13,False,muted)

leaves=[
('ground','歩く目線で、枝越しに対岸を見る',(6,16,246,166),'手前の左枝から対岸の幹まで目が通るか。葉群の足し方で川筋の空きが消えないか。'),
('up','根元から見上げ、葉の奥行きを選ぶ',(16,105,256,255),'前後の葉が続いて見え、枝の線と空の切れ目が残るか。板の端が連続する箇所は差戻す。'),
('valley','谷全体で、樹冠と開けた斜面を見分ける',(220,112,460,262),'遠い幹列に葉が重なり、谷筋と裸の斜面、林縁の不揃いな縁を見分けられるか。')]
for view,title,roi,criterion in leaves:
    begin('葉の厚み  /  設計見本',title,'左から現行A、控えめ、しっかり。Aの全ての葉を残し、木の高さ・幹・枝・配置・地表・材・光を固定した。')
    vals=metrics['mean_layers'][view]
    for i,(key,lab) in enumerate([('A','現行A'),('M','控えめに増量'),('H','しっかり増量')]):
        x=32+i*323;label(x,141,lab)
        pic=view+'-'+key
        picture(pic,x,152,313,196,mark=roi)
        picture(pic,x,382,313,191,crop=roi)
        text(x,603,f'葉面 {metrics["triangles"][key]:,} 三角面   /   被覆 {vals[key]:.2f} 枚',12,True)
    note(32,373,'枠内の拡大　／　3列とも同じ範囲')
    end(criterion,'全域の葉系6材を集計。被覆は画角内の葉面投影の総面積÷画面面積。深度・透過棄却前の設計値で、FPSは未計測。')

begin('成木の骨格  /  設計見本','5本の骨格を、葉の増量と独立に選ぶ','上段は現行木部。下段だけ主軸・側枝・幹元・根張りを追加した。全個体、同じカメラ距離・縮尺。縦の刻みは1 m。')
names=['T044-079','T042-092','T058-080','T056-071','T087-075']
for i,(n,ex) in enumerate(zip(names,[4.4,4.0,3.4,3.0,5.1])):
    x=32+i*193;label(x,143,n);picture(n+'-base',x,157,184,184);picture(n+'-tall',x,385,184,184)
    note(x,595,f'主軸の延長案 +{ex:.1f} m')
note(32,367,'下段　／　骨格変更案。木の階級、枝下高と根の偏りは個体ごとに判断する。')
end('採る個体IDと部位を指定する。1〜3頁の葉増量は、この5本の変更を全て外して比較した。','木部だけを表示した編集用立面。実機での梢の見切れ、接地、横移動時の読みやすさは未確認。')

descriptions={
'slope':('斜面の足元で、岩に戻る線を残す','既存の草株に近い短草色、岩の裾の土、湿り・陰と凹みが重なる部分の苔色に絞った。','露岩の硬い縁と草の生え際を一緒に追えるか。規則帯の原因は8頁で別に判断する。'),
'shoulder':('道肩に、踏まれ方の順序を残す','道芯と踏み面を保護。道肩の既存マスクと株元を使い、裸地から疎らな短草色を経て群れへつなぐ。','歩ける裸地が細らず、短草色が道芯まで広がらず、草群に自然につながるか。'),
'edge':('林縁で、土・下草・露岩をつなぐ','既存の株・落葉・露岩の位置を保持。石の裾へ土を寄せ、苔色は凹んだ縁と弱い日照の条件を満たす場所に限る。','露岩の突端が土色に埋もれず、下草の根元から土と石の境まで続いて見えるか。')}
for key,site in sites.items():
    title,sub,criterion=descriptions[key]
    begin('地表  /  同一地点の設計見本',title,sub)
    for i,(version,title2) in enumerate([('before','現行相当　／　採用地形と既存境界マスク'),('after','仕上げ案　／　局所の表面だけを変更')]):
        x=32+i*486;label(x,135,title2)
        picture(key+'-'+version,x,144,470,212,mark=(272,170,544,340))
        picture(key+'-'+version+'-crop',x,380,470,208)
    note(32,370,'枠内の寄り　／　中央272×170画素を3倍に拡大。左右で同じ画素範囲。')
    ex,ez=site['eye'];tx,tz=site['target']
    note(32,612,f'視点 X {ex:.2f}・Z {ez:.2f}　注視 X {tx:.2f}・Z {tz:.2f}　目高1.62 m　縦70°　1ブロック＝1 m')
    end(criterion,'自作の仮材、共通の影と植生。地形高・道・歩行判定・流路を固定。実機の材・影・移動時の見え方は未確認。')

begin('波状帯  /  実機未確認','波状帯の発生地点と原因は未特定','前回の斜面カメラを再掲。模様・面の向きによる明暗・投影影を個別に外す。植生と地面高を固定した。')
for i,(key,t) in enumerate([('slope-before','通常材・面陰影・影あり'),('diagnostic-no-shadow','通常材・面陰影・影なし'),('diagnostic-material-unlit','材のみ'),('diagnostic-flat-shadow','一定材・面陰影・影あり'),('diagnostic-flat','一定材・面陰影・影なし'),('diagnostic-unlit','一定材・無照明・影なし')]):
    x=32+i%3*323;y=143+i//3*230;label(x,y,t);picture(old/(key+'.png'),x,y+11,310,194)
end('影を外すと暗部が消え、一定材では色境界も消える。本人が見た帯との一致は確認できない。','元の帯は未再現。プレビュー固有の影・段差の模様と区別し、実機で座標・角度・再現フレームを取得する。')

begin('接合と林床  /  設計と既存実機','倒木の地面抜けと、意図した割れを分ける','上段は同じ模式標本。左の連続部にある隙間を、中央では共有断面で閉じた。右は同形状の無地表示。')
for i,t in enumerate(['隙間の模式標本','共有断面による接合','無地で輪郭を確認']):
    x=32+i*323;label(x,143,t);offset=14+i*488
    picture(review/'images/log.png',x,155,312,195,crop=(offset,41,offset+480,341))
label(32,392,'既存の観測範囲')
picture(trial/'downhill.png',32,407,288,163)
text(345,433,'T076-121の実機写真',18,True)
text(345,469,'幹元と根を確認した過去の固定写真。指摘された倒木は未特定。',15)
text(345,500,'倒木の連続部は横と反対側からも検査する。',15)
text(345,530,'自然な末端の割れ、T029-077の露根下の空間は残す。',15)
end('連続部だけに不要な地面抜けがなく、末端の割れが残る形を選ぶ。','草花Cと根元J修正版を維持。太いY字枝と落ち葉の折れは保留。人物の足浮き、水の見た目・物理は別工程。')

begin('性能  /  未計測','移動する細かい模様と、遅いフレームを対応させる','本人の観察は、クリエイティブで移動し、地面に照準を合わせたとき。1 m未満の模様が広範囲で動いて見え、FPSが急落。')
for i,(name,cap) in enumerate([('flower-family','林縁　X41.147 / Z81.255'),('gravel','草の少ない砂礫　X65.280 / Z85.850')]):
    x=32+i*480;label(x,143,cap);picture(trial/(name+'.png'),x,154,455,226)
note(32,403,'上は既存の地点写真。症状を記録した動画・性能測定値はない。')
block(443,'静止と飛行','各地点で正面①→足元85°→正面②。暖機60秒以上、姿勢変更後2秒を除く。','静止は各15秒。飛行は固定目Y・同じ4 m直線を同速で3秒×5通過、5組反復。')
block(529,'同じフレームID','提示時刻と映像、XYZ・向き・速度、地表の注視範囲、ヒットと枠を対応付ける。','細部の時間変化とフレーム時間を別欄に残す。旧・問題の現行・修正の3版を正常な同一PCで比べる。')
end('模様だけ、遅延だけ、両方、どちらもなしを区別する。症状なしの走行だけで合格にしない。','時刻・天候・解像度・距離・画質・密度・HUDを固定。異音がしたPCは使用しない。')

begin('性能  /  照準の独立診断','地面の判定と、選択枠の提出を別々に切る','同じ地面・位置・画角・HUD。通常走行で保存したヒットを、同じ軌跡の対応フレームで再生できる診断を設計する。')
rows=[('11','実行','通常','基準。レイ、ヒット、選択枠を記録。'),('10','実行','枠だけ停止','11↔10で枠の準備・提出時間を比較。'),('01','結果を再生','通常','11↔01で照準判定を比較。同じ対象・枠を照合。'),('00','結果を再生','枠だけ停止','10↔00と01↔00でそれぞれを再確認。')]
for i,(a,b,d,e) in enumerate([('条件','地面の判定','選択枠','一要因だけ替える比較')]+rows):
    y=149+i*55
    if i==0:rect(32,y-20,960,36,'#DDE6DA')
    for x,t in zip([47,153,333,510],[a,b,d,e]):text(x,y+2,t,14,i==0)
    rect(32,y+19,960,.6,rule)
block(448,'成立の検算','判定停止時は照会回数0、枠を戻したときの対象と画像は通常時に一致。','枠を消してもレイとヒット列は同じ。枠が元から出ていない区間は分ける。')
block(532,'分離できない版','共有されたヒット結果や描画依存を記録。通常／枠だけ停止とネストCPU計時を残す。','記録レイの再照会は参考値。独立比較できない列はNAと理由を残し、因果判定を保留。')
end('画角変更、空振り強制、HUD全消しを対照にしない。各切替後に通常へ戻して再現する。','診断機能は次の実装候補。現時点で照準処理・画素数を原因とは特定していない。')

begin('性能  /  診断順とゲート','照準で残った差を、描画側で一つずつ追う','BasinRendererは初期化時に影マップを作り、定常時はLANDの8バッファと水を描いて影を参照する。')
for idx,(t,a,b) in enumerate([
('1　全域提出','全域／画角外のみ除外。表示結果を揃え、提出頂点・可視区画・CPU／GPU時間を比較。','draw数だけで原因を決めない。'),
('2　地表材','同じ形・深度・影で通常材／一定材。別走で模様の尺度だけを変える。','飛行時だけちらつくか、世界座標で対応させた同じ地表を追う。'),
('3　草葉の重なり','同じ株・面でアルファ判定を保つ簡素材。別走で被覆回数と面ID・深度差を見る。','草の少ない砂礫と林縁を対にし、模様の位置と時間の差を独立に記録。'),
('4　影の参照','影生成回数を数え、定常参照あり／一定値を同じ形で比較。','地表の帯が見えた画角で材・影・面陰影を分離する。'),
('通常画質で再試験','姿勢ごとの中央値とp95、足元差・復帰差を5組で記録。旧版の反復幅を先に固定。','修正版の5組中央値が旧版中央値＋旧版幅以内。両地点・両動作で満たし、本人の操作感も確認。')]):
    block(153+idx*91,t,a,b)
end('画質・植生密度・描画距離を落とした走行は合格用の母集団から外す。','性能は未計測・未解決。ソロコピーの尾根開始、コマンド・LAN不要、保存再参加も実機待ち。')

begin('採用レビュー表','部位別に採用・差戻し・保留を記録する','頁番号を選ぶと該当の見本へ移動する。実機証拠は観察済みの範囲に限定し、設計案の採用と試遊採用は別に記録。')
items=[
('1–3','葉の厚み','A・控えめ・しっかり／3視点固定','枝間と谷の抜けを残し、板端が続かない','設計見本／移動時未確認',1),
('4','成木の骨格','5本の木部のみ／同縮尺','根張り・主軸・分岐を個体別に選ぶ','設計見本／実機未確認',4),
('5','斜面','同じ地表・光／通常と寄り','花の株元と硬い露岩の縁を残す','設計見本／実機未確認',5),
('6','道肩','道芯固定／通常と寄り','裸地→短草→群生が読める','設計見本／旧道肩写真あり',6),
('7','林縁','既存株・岩固定／通常と寄り','露岩の突端と林床の接点が読める','設計見本／旧林縁写真あり',7),
('8','波状帯','材・投影影・面陰影を分離','実機の発生画角と帯を特定して照合','設計見本／元の帯は未再現',8),
('9','倒木','同条件の接合標本と無地','連続部を閉じ、自然な割れを残す','設計見本／実機ID未確認',9),
('10–12','性能','3版・2地点／静止・飛行','主票の中央値・p95・復帰差を満たす','本人観察あり／実測なし',10)]
rect(32,126,960,38,'#DDE6DA')
for x,t in zip([38,103,225,485,770],['頁','項目','比較条件','採用基準','証拠の状態']):text(x,151,t,14,True)
for i,(pg,t,cond,crit,ev,dest) in enumerate(items):
    y=193+48*i
    for x,s in zip([38,103,225,485,770],[pg,t,cond,crit,ev]):text(x,y,s,12.4,x<225,green if x==38 else ink)
    c.linkRect('', 'p'+str(dest),(32,H-y-7,98,H-y+17),relative=0,thickness=0)
    rect(32,y+16,960,.6,rule)
text(32,592,'設計採用済み　草花C・T076-121の根元J修正版。踏み跡4状態は静的設計を継承し、遷移・保存は未検証。',14,True)
end('部位・区間・個体ID、判定者、日付と固定SHAを記録する。A全体の採用は未決。','設計採用後にDotsで /goal を作る。足元FPSの改善を確認するまで試遊版は採用保留、水工程も保留。')
c.save()
