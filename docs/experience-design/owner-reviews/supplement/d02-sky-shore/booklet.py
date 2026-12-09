"""Replace affected pages and append identified studies without renumbering existing evidence."""
from pathlib import Path
import io, subprocess, tempfile
import fitz
from PIL import Image
from fontTools import subset
from fontTools.ttLib import TTFont
from shore_inputs import HERE,DESIGN

OWN=HERE.parents[1];SCHEME={'ink':(.07,.16,.18),'muted':(.26,.36,.36),'teal':(.045,.38,.37),'bg':(.974,.975,.952),'line':(.77,.81,.78)}
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
def build(out):
    raw=subprocess.check_output(['git','show','3301c22bca498cd1b86d4e422cd4f809310d1ad0:docs/experience-design/owner-reviews/d02.pdf'],cwd=OWN)
    doc=fitz.open(stream=raw,filetype='pdf')
    face=TTFont(FONT,fontNumber=0);sub=subset.Subsetter(options=subset.Options(retain_gids=True));sub.populate(text=Path(__file__).read_text()+'0123456789');sub.subset(face)
    with tempfile.NamedTemporaryFile(suffix='.otf') as f:
        face.save(f.name)
        for num in [1,4,5,6]+list(range(98,106)):
            if num<=len(doc):
                page=doc[num-1]
                # The base PDF shares footer annotation objects across pages.
                # Detach only this page instead of deleting those shared objects.
                doc.xref_set_key(page.xref, 'Annots', '[]')
                page = doc.reload_page(page)
                page.add_redact_annot(page.rect,fill=(1,1,1));page.apply_redactions()
            else:page=doc.new_page(width=960,height=666)
            def text(x,y,txt,size=16,color='ink'):
                page.insert_text((x,y),txt,fontsize=size,fontname='NewShoreJP',color=SCHEME[color])
            def img(name,box,crop=None):
                path = HERE / name
                if crop is None:
                    # D01, D03 and D05-V use these exact encoded originals.
                    page.insert_image(fitz.Rect(*box), filename=str(path), keep_proportion=True)
                    return
                with Image.open(path) as original:
                    detail = original.crop(crop).convert('RGB')
                buffer = io.BytesIO()
                detail.save(buffer, 'PNG')
                page.insert_image(fitz.Rect(*box), stream=buffer.getvalue(), keep_proportion=True)
            def line(y):page.draw_line((35,y),(925,y),color=SCHEME['line'],width=.8)
            def head(title,sub):
                text(35,76,title,28);text(36,106,sub,14,'muted')
            def gallery(cells):
                for name,x0,y0,x1,y1,label in cells:
                    text(x0,y0+17,label,14,'teal');img(name,(x0,y0+25,x1,y1))
            def body(y,lines):
                for i,line_ in enumerate(lines):text(37,y+i*24,line_,15,'ink')
            page.insert_font(fontname='NewShoreJP',fontfile=f.name)
            page.draw_rect(page.rect,color=None,fill=SCHEME['bg'])
            text(35,28,'LifeRP     設計レビュー     /     D02　水辺・空と天候',13,'teal')
            text(736,28,'全景は下書き　判定待ち',13,'teal');line(40);line(627)
            text(35,650,'目次　／　判定票・原本の版　／　履歴と下書きは担当票へ',12,'muted')
            text(823,650,f'{num:02d}  /  105',13,'teal')
            if num==1:
                head('岸を読む、空を追う','変更頁と見る順番　　固定の海岸・双岩沢の洗い場・火山支溝をそれぞれの担当原本に登録')
                img('clock-000.jpg',(36,124,923,355))
                body(388,['04–05　砂浜・岩礁の波を、D01の岸と今回の空で再撮影。06はD05-Vと共通の支溝。','98–100　川岸・砂浜・岩礁の濡れ際と、水面から見える出口。補助表示を外した初見で読む。','101–103　海岸の朝から翌朝、星と雲の重なり、晴天・曇天・嵐前。判定票から映像を開く。','104–105　岸と時刻を固定し、水面の反射と、空だけを切り替えた比較。'])
                line(492)
                body(521,['12–80は旧統合版の比較履歴。87–97は波・積雪・薄氷・上陸の保存済み部分比較。','全景の判定では今回の岸・空・木を参照する。各頁の残件と旧映像の全区間を判定票に記録。'])
            if num in (4,5):
                head('うねりが浅瀬で立ち上がる' if num==4 else '砕ける場所と、引いた後の水','上が砂浜、下が岩礁。海側の立点・光・位相・水位を共通にして、材と岩鼻で変わる水面を追う。')
                takes=[('offshore','0.00 秒　沖から到来'),('shoal','2.60 秒　波頭の持ち上がり')] if num==4 else [('strike','3.45 秒　砕波'),('retreat','5.60 秒　引き際')]
                for j,(name,label) in enumerate(takes):
                    x=35+j*450;text(x,138,label,16,'teal')
                    img('sand-'+name+'.jpg',(x,145,x+432,358));img('rock-'+name+'.jpg',(x,367,x+432,580))
                text(36,608,'同じ沖波　周期 6 秒・波長 15 m　　潮位 0 m　　泡・飛沫あり　　D01共通の樹冠と土地',14,'muted')
            if num==6:
                head('水はどこで止まるか','D05-Vの給水比較と同じ画像。接触側枝 V-SIDE-01 の終端を、元からある岩棚の際で読む。')
                img('../d05-v/surface-r2/contact-pair.jpg',(34,143,926,407))
                body(452,['左は給水なし、右は給水あり。同じE2・目線・縮尺・地形・光。発光と水蒸気を切った状態。','右は枝を下った水と接触した狭い範囲に皮膜が生じる。周囲の溶岩内部には高温部が残る。','水の供給・到達と残水をD02で、外皮・熱・支持候補はD05-V 14頁の同図で照合する。'])
            if num==98:
                head('川岸　洗い場の礫は浅い水を通して見えるか','上陸口を見る立点。左は前の岸材、右はD01の岸材。水面・流れ・空・木・草花・視点を固定。')
                gallery([('river-before.jpg',35,133,471,417,'履歴との比較　｜　前の岸材'),('river-after.jpg',489,133,925,417,'修正案　｜　浅底から乾いた道肩へ')])
                body(465,['手前の水を通して見える河床、対岸へ向かう灰色の礫、その上の乾いた道肩を順番に指す。','波は流れに沿う細い起伏。川の水位は元ワールドの頂点高で、横断線 Z=86.5 m の最大深は0.625 m。','T061-094の根・群落と支持面は元の座標。波打ち際の粒子は足していない。','初見で上陸口を選べるか、浅底から陸への接地切替は確認待ち。'])
            if num==99:
                head('砂浜と岩礁　波頭の奥で岸はどう変わるか','上が砂浜、下が岩礁。左は3.45秒、右は5.60秒。陸側の判定図と同じ場面・光・水位。')
                for j,(n,label) in enumerate([('hit','3.45 秒　水面の泡・空中の飛沫'),('after','5.60 秒　薄膜・露出した岩')]):
                    x=35+j*450;text(x,137,label,14,'teal');img('sand-'+n+'.jpg',(x,150,x+432,350));img('rock-'+n+'.jpg',(x,364,x+432,565))
                text(36,604,'砂では濡れた帯が広く残る。岩では段と溝の間に残る水、泡、岩の露出を別々に追う。',15)
            if num==100:
                head('水面から陸へ　無印のまま帰り口を探す','先に上段で岸を選ぶ。下段は中央付近の同倍率の寄り。水位0 m、目高0.44 m、引き際5.60秒。')
                gallery([('sand-exit.jpg',35,126,470,384,'砂浜　｜　水面から'),('rock-exit.jpg',490,126,925,384,'岩礁　｜　水面から')])
                for j,n in enumerate(['sand','rock']):
                    x=35+455*j;img(n+'-exit.jpg',(x,393,x+432,515),(120,167,660,320))
                body(552,['砂は浅底から低い砂縁に続く。岩礁は高い岩鼻の横を避け、段の低い切れ目を探す。','この図にはピンや足跡を置かない。実際の初見選択と荷重・歩行成立は判定票で別々に記録。'])
            if num==101:
                head('海岸　朝から翌朝まで、同じ立点に立つ','連続映像 coast-day.mp4 の5時点。上段は朝と昼、下段は夕・夜・翌朝。時間の長さはレビュー用。')
                for j,(n,t) in enumerate([(0,'朝　0.00 秒'),(48,'昼　4.00 秒')]):
                    x=35+452*j;text(x,142,t,15,'teal');img(f'clock-{n:03}.jpg',(x,150,x+434,361))
                for j,(n,t) in enumerate([(93,'夕　7.75 秒'),(143,'夜　11.92 秒'),(192,'翌朝　16.00 秒')]):
                    x=35+301*j;text(x,388,t,14,'teal');img(f'clock-{n:03}.jpg',(x,400,x+284,548))
                text(36,598,'東は右、西は左。低い太陽の光路、昼の短い地上影、樹冠に隠れる夕日を同じ岸で追う。',15)
            if num==102:
                head('星の並びは保たれ、雲だけが前を通る','同じ星6個のうち隣接するA・Bの角距離は2.70°。画面上の位置は刻々と移る。')
                for j,(n,t) in enumerate([(125,'10.42 秒　Aは雲の外'),(143,'11.92 秒　Aの透過率35%'),(153,'12.75 秒　Aの透過率3%')]):
                    x=35+302*j;text(x,151,t,13,'teal');img(f'clock-{n:03}.jpg',(x,167,x+284,312))
                    centers={125:(521,77),143:(394,36),153:(316,37)};cx,cy=centers[n]
                    img(f'clock-{n:03}.jpg',(x,329,x+284,465),(cx-53,max(0,cy-27),cx+53,max(0,cy-27)+52))
                body(513,['上段は画面全体。下段は同じ6星を追った等倍率の切り出し。夜の岸と水は同じ時計で暗くなる。','明け方15.50秒で太陽高度−3.5°、16.00秒で＋2.8°。同じ星Aの可視係数は0.36から0へ。','雲の隠れと薄明の減光は別の係数。星の個々の時刻・角度・位置は sky-check.json に保存。'])
            if num==103:
                head('晴天・曇天・嵐前　同じ昼の海岸','全図の世界時計位相0.230、風の観測時点2.00秒、岸・海面位相・カメラを固定。')
                for j,(n,label) in enumerate([('clear','晴天　｜　高低の雲に隙間'),('cloud','曇天　｜　日射が散る'),('front','嵐前　｜　低い暗部が続く')]):
                    x=35+301*j;text(x,151,label,13,'teal');img('weather-'+n+'.jpg',(x,165,x+283,320))
                    img('weather-'+n+'.jpg',(x,334,x+283,450),(0,106,312,236))
                body(498,['下段は同じ樹冠・地表の寄り。日差しが遮られると木陰との明るさの差が弱まり、水面にも空色が映る。','低層660 m、高層1,650 mの比較設定。層ごとに移動方向・速さを変えた。','coast-front.mp4 は晴天／嵐前を左右に並べた6秒。低雲の先端と地上の影を同時に追う。'])
            if num==104:
                head('水面の反射　空の色と向きが合うか','5.60秒の同時刻。新しい岸・空・光・波・濡れ際を両列で固定して、反射光の計算のみを切り替えた。')
                for j,(n,t) in enumerate([('optical-base','比較元　｜　既存の固定反射色'),('after','修正案　｜　水面法線から見た空')]):
                    x=35+450*j;text(x,140,t,15,'teal');img('sand-'+n+'.jpg',(x,150,x+432,352));img('rock-'+n+'.jpg',(x,369,x+432,570))
                text(36,607,'上段は砂、下段は岩。浅所の底色と空色の反射をたどり、濡れた陸の光沢との違いを判定。',15)
            if num==105:
                head('空だけを入れ替える　旧方式と世界時計の空','同じ樹冠・地面・水・光を固定。左は保存版の空の式を同じ視線に適用した比較用の切替。')
                gallery([('weather-baseline.jpg',35,136,470,387,'比較元　｜　固定色と散在する一層雲'),('weather-clear.jpg',490,136,925,387,'修正案　｜　二層の雲と太陽')])
                body(437,['空の切替で太陽の位置と雲の重なりを比較する。世界時計と地上影・水面の連動は101–103頁と映像で読む。','101–103頁の雲・影・太陽・星に独立した時計を設けず、保存時は共有の位相・雲移流の状態を記録。','日長が変更されても、同位相の天体方向は保つ。割当秒数、季節・緯度の軌道差、低負荷時の実測は保留。'])
            if page.get_text().count('LifeRP')!=1:raise ValueError(f'Unexpected page content {num}')
        # Add destinations after all pages exist. Old pages keep their stored links.
        new_pages = [1, 4, 5, 6, *range(98, 106)]
        root = ('https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/'
                'design/18-phases-terrain/docs/experience-design/owner-reviews/')
        for number in new_pages:
            page = doc[number - 1]
            page.insert_link({'kind': fitz.LINK_GOTO, 'from': fitz.Rect(30, 631, 68, 659), 'page': 0})
            page.insert_link({'kind': fitz.LINK_URI, 'from': fitz.Rect(76, 631, 420, 659),
                              'uri': root + 'd02.md#shore-sky'})
        cover = doc[0]
        for line, target in enumerate([4, 98, 101, 104]):
            y = 368 + 24 * line
            cover.insert_link({'kind': fitz.LINK_GOTO, 'from': fitz.Rect(31, y, 929, y + 23),
                               'page': target - 1})
        for number, film, phrase in [(101, 'coast-day.mp4', 'coast-day.mp4'),
                                     (103, 'coast-front.mp4', 'coast-front.mp4')]:
            page = doc[number - 1]
            rect, = page.search_for(phrase)
            page.insert_link({'kind': fitz.LINK_URI, 'from': rect,
                              'uri': root + 'supplement/d02-sky-shore/' + film})
        outline = doc.get_toc()
        outline += [[1, '三つの岸・同じ立点の一日', 98],
                    [2, '川岸の礫と出口', 98], [2, '砂浜・岩礁の砕波と引き波', 99],
                    [2, '水面から見る上陸口', 100], [2, '太陽と海面・朝から翌朝', 101],
                    [2, '星の移動と雲の遮蔽', 102], [2, '同時刻の三つの天候', 103],
                    [2, '水面の反射だけを切り替える', 104], [2, '旧方式と時計に沿った空', 105]]
        doc.set_toc(outline)
        doc.save(out,garbage=4,deflate=True);doc.close()
if __name__=='__main__':build(OWN/'d02.pdf')
