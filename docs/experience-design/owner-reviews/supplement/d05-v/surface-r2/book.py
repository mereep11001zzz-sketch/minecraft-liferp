"""Review layout, standalone strips and exact sampled sections for the D05-V owner booklet."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import subprocess
import numpy as np
from PIL import Image
import fitz
from fontTools import subset
from fontTools.ttLib import TTFont

HERE=Path(__file__).resolve().parent
OUT=HERE.parents[2]/'d05-v.pdf'
PAPER=(.966,.956,.927); INK=(.15,.16,.18); SUB=(.33,.34,.35); RULE=(.77,.75,.71)
RUST=(.57,.25,.15); SLATE=(.27,.35,.36)
WIDTH,HEIGHT=960,666
LABELS=['流動中','冷却中','固化・放熱後']
CHAPTERS=['西の岩棚と溶岩の三時点','履歴　水供給の比較','履歴　旧83頁の流路','履歴　火山地形','履歴　旧判定条件','履歴　西岸の接触縁','履歴　旧横断線の高さ','履歴　旧退路・横断候補','履歴　外皮の断面',
          '発光オフで前縁を見る','表面の画素を揃えて読む','同じ場所で切った三つの断面','西の退路と両縁の取り付き','側流が触れる範囲','地盤と画面全体の判定','別提案　奥の火口縁の断面']

def fonts(tmp):
    face=TTFont('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',fontNumber=0)
    sub=subset.Subsetter(options=subset.Options(retain_gids=True))
    sub.populate(text=Path(__file__).read_text()+'0123456789.+−～→≤×％')
    sub.subset(face)
    dest=Path(tmp)/'review.otf';face.save(dest);return str(dest)

def text(p,x,y,s,size=14,color=INK):
    p.insert_text((x,y),s,fontname='JR2',fontsize=size,color=color)

def image(p,box,path):
    p.insert_image(fitz.Rect(*box),filename=str(path),keep_proportion=True)

def box(p,coords,col):
    p.draw_rect(fitz.Rect(*coords),fill=col,color=None)

def page(doc,font,no,title,kicker,sub):
    p=doc.new_page(width=WIDTH,height=HEIGHT)
    box(p,(0,0,WIDTH,HEIGHT),PAPER);p.insert_font(fontname='JR2',fontfile=font)
    text(p,32,30,'LifeRP    /    D05-V     火山の受け皿',13,SLATE)
    text(p,652,30,kicker,12,RUST)
    text(p,32,80,title,30)
    text(p,32,108,sub,14,SUB)
    p.draw_line((32,624),(928,624),color=RULE)
    text(p,32,649,'設計レビュー   ／   採用待ち      ・      画面全体の記録は15頁',12,SUB)
    text(p,846,649,f'{no:02d}   /   16',14,SLATE)
    return p

def strip(work,files,where,panel=(700,379)):
    out=Image.new('RGB',(3*panel[0]+12,panel[1]),'#efece5')
    for i,file in enumerate(files):
        im=Image.open(work/file);out.paste(im.resize(panel,Image.Resampling.LANCZOS),(i*(panel[0]+6),0))
    out.save(where,quality=91,subsampling=0,optimize=True)

def assemble(work,baseline,out):
    strip(work,[f'wide-{i}-0.jpg' for i in range(3)],HERE/'stages-off.jpg')
    strip(work,[f'old-wide-{i}.jpg' for i in range(3)],work/'old-strip.jpg')
    strip(work,[f'wide-{i}-1.jpg' for i in range(3)],work/'normal-strip.jpg')
    data=np.loadtxt(HERE/'cuts.csv',skiprows=1,delimiter=',')
    with TemporaryDirectory() as tmp,fitz.open(baseline) as original,fitz.open() as doc:
        if len(original)!=9: raise ValueError('Expected the fixed 3301c22 nine-page booklet.')
        font=fonts(tmp)
        p=page(doc,font,1,'流れた岩は、いつ横断の候補になるか','火山の固定地形・溶岩・接触水　／　改訂 02',
               '西の古い岩棚に立ち、同じ溶岩体の前進、殻の割れ、放熱後の取り付きを順に読む。')
        image(p,(32,132,928,299),HERE/'stages-off.jpg')
        for j,title in enumerate(LABELS):text(p,34+302*j,321,'0'+str(j+1)+'  '+title,16)
        p.draw_line((32,343),(928,343),color=RULE)
        text(p,32,374,'今回の変更と見る頁',21)
        lines=[('10','旧版／修正案を同じ立点で上下に比較。発光を消し、舌端の位置と殻の輪郭を見る。'),
               ('11–12','同じ2 m角の表面を等倍画素で照合。上流の同じ測線で外皮と内部を切り分ける。'),
               ('13','西の棚へ戻る経路と、両岸を結ぶ候補。高さが揃う場所は幅・荷重・温度を別途確認。'),
               ('14–15','D02と共通の給水差、D01と共通の無流下地盤。16頁に火口の支持変更を別提案。')]
        for j,(n,caption) in enumerate(lines):
            y=411+j*44;text(p,32,y,n,19,RUST);text(p,119,y,caption,15)
        text(p,32,568,'判定票の映像（14秒）　0–8秒は三時点・発光の有無、8–14秒は元の退路と横断候補。',14,RUST)
        text(p,32,596,'2–9頁は旧比較・旧判定条件。元のページ番号で参照できる。',14,SUB)
        doc.insert_pdf(original,from_page=1,to_page=8,links=True)
        for i in range(1,9):
            pp=doc[i];pp.insert_font(fontname='JR2',fontfile=font)
            # The imported range excludes the old cover. Reinstate the original back-to-cover targets.
            for old_link in original[i].get_links():
                if old_link['kind'] == fitz.LINK_GOTO and old_link['page'] == 0:
                    pp.insert_link({'kind':fitz.LINK_GOTO, 'from':old_link['from'], 'page':0,
                                    'to':old_link['to'], 'zoom':old_link.get('zoom',0)})
            w=pp.rect.width;box(pp,(w-276,7,w-17,38),PAPER)
            text(pp,w-268,28,'比較履歴  3301c22    ／    改訂案 10–16頁',12,RUST)
        p=page(doc,font,10,'前縁の移動と外皮の輪郭','全景    ／    発光オフ',
            '旧83頁の広角。西棚の同一立点で、R2の背景と旧支持地盤、給水、日照、画角を両段に固定。')
        for j,t in enumerate(LABELS):text(p,32+302*j,145,'E'+str(j+1)+'    '+t,17)
        text(p,32,175,'溶岩 3301c22   ／   背景R2・発光オフ',13,SUB)
        image(p,(32,184,928,346),work/'old-strip.jpg')
        text(p,32,374,'修正案 R2   ／   発光オフ',14,RUST)
        image(p,(32,384,928,546),HERE/'stages-off.jpg')
        text(p,32,577,'E1は太い舌が奥にあり手前の川床が空く。E2は西棚まで板が張り出し、E3は同じ前縁が沈む。',15)
        text(p,32,604,'画面左の近い岩棚には既存の段が残る。全景の採用はD01の背景確認と合わせて保留。',13,SUB)
        p=page(doc,font,11,'同じ2 m角で、何を見分けるか','地表の照合    ／    16 画素・m⁻¹',
            '上段は通常発光の全景。下段は測線Z＝8 mの同じ2 m角を真上から採った発光オフの32×32画素。')
        for j,t in enumerate(LABELS):text(p,32+302*j,143,'E'+str(j+1)+'    '+t,17)
        image(p,(32,153,928,315),work/'normal-strip.jpg')
        for j in range(3):
            x=32+302*j;image(p,(x,339,x+212,551),work/f'pixels-{j}.png')
        for j,t in enumerate(['流れに曲がる、太い皺の群れ','縁の片側が立つ、裂けた板','つながった面に残る短い筋']):
            text(p,32+j*302,582,t,16)
        text(p,32,609,'採取位置はX＝流路中心、Z＝8 m。最近傍で9倍に拡大し、画素の向きとまとまりを比較。',13,SUB)
        p=page(doc,font,12,'足元から切ると、どの層が残るか','断面 S    ／    Z = 8 m',
            '西から東へ同じ上流側測線を切る。黒線は実際の表示上面、地盤と上面の間を状態別に塗り分けた。')
        cut=data[data[:,0]==8];x=cut[:,1]
        # All three diagrams have the same X/Y ratio; layers below the top are a schematic state key.
        for j in range(3):
            low=213+j*141; sx=83;scale_x=88;scale_y=30
            bed=cut[:,2];hi=cut[:,3+j*2];active=cut[:,4+j*2]>0
            def points(val):return [(sx+(a+2)*scale_x,low-(y-.0)*scale_y) for a,y in zip(x,val)]
            ground=points(bed);profile=points(hi)
            sh=p.new_shape();sh.draw_polyline([(ground[0][0],low+19)]+ground+[(ground[-1][0],low+19)])
            sh.finish(color=None,fill=(.76,.72,.65),closePath=True);sh.commit()
            idx=np.nonzero(active)[0];a,b=idx.min(),idx.max()+1
            top=profile[a:b];btm=ground[a:b];c=[(.74,.43,.32),(.73,.50,.40),(.48,.55,.53)][j]
            sh=p.new_shape();sh.draw_polyline(top+btm[::-1]);sh.finish(color=None,fill=c,closePath=True);sh.commit()
            p.draw_polyline(ground,color=(.42,.40,.37),width=.65)
            p.draw_polyline(top,color=INK,width=.85)
            if j==1:
                from render import nearest_plate
                gap,_,_,_=nearest_plate(x,np.full(x.shape,8.))
                # Breaks in this line come from the same fracture mask that shaped the actual plates.
                for k in range(a,b-1):
                    if gap[k]>.09 and gap[k+1]>.09:
                        p.draw_line(profile[k],profile[k+1],color=(.22,.21,.24),width=4.0)

            text(p,32,139+j*141,'E'+str(j+1)+'   '+LABELS[j],16)
            for xp in (-2,0,2,4,6):
                xx=sx+(xp+2)*scale_x;p.draw_line((xx,low+20),(xx,low+25),color=SUB,width=.6)
                text(p,xx-4,low+39,str(xp),10,SUB)
            text(p,834,low+39,'X（m）',11,SUB)
            for ylab in (0,2):
                yy=low-ylab*scale_y;text(p,47,yy+3,f'{ylab} m',10,SUB)
            text(p,564,139+j*141,['高い舌端の内側まで流動','割れた外皮の下に流動・残熱','残った凹凸も同じ岩体の上面'][j],14,SUB)
        text(p,32,590,'上流SではE3にも段が残る。横断候補は13頁のD。縦横の倍率は異なる。外皮の太線は模式表示。',14)
        p=page(doc,font,13,'西棚へ戻る。両岸を結ぶ面は別に調べる','横断線 D    ／    Z = 2 m',
            '旧6頁と同じ西棚の立点。左岸の地盤から眼高1.62 m、発光オフ。カメラと前縁の位置を固定。')
        for j,(s,label) in enumerate(((1,'E2   持ち上がった外皮と裂け目'),(2,'E3   両岸へ沈む舌端'))):
            x=32+j*451;text(p,x,146,label,17)
            image(p,(x,158,x+443,398),work/f'edge-{s}.jpg')
        text(p,32,434,'既存の退路',20)
        text(p,32,465,'どちらの時点でも、手前の西棚から同じ岩棚沿いに戻る。',15)
        text(p,32,494,'Z＝2 mを西から東へ渡る段差は、E2の西が＋0.352 m、東が−0.264 m。',15)
        text(p,32,533,'固化後の横断候補',20)
        text(p,32,564,'E3の西・東の段差は各0.000 m。新しい岩体が断面で接続しても、荷重支持・温度・残流・有効幅は未検証。',14)
        text(p,32,599,'E1ではこの測線に舌がまだ到達していない。8頁の旧経路図と照合できる。',13,SUB)
        p=page(doc,font,14,'支流の水は、どこまで外皮を変えるか','D02 共有図    ／    V-SIDE-01',
            '同じ側流のE2。支流への供給だけを変える。立点・日照・溶岩体・上流状態は固定。発光オフ、蒸気を省いた。')
        text(p,32,158,'給水なし　／　支溝が露出',19);text(p,485,158,'給水あり　／　水が届く側面',19)
        image(p,(32,173,928,415),HERE/'contact-pair.jpg')
        text(p,32,460,'先端で見るもの',21)
        text(p,32,496,'右コマの水面を上流からたどると、側面の小さな灰色の張り出しで止まる。手前の割れには届かない。',15)
        text(p,32,532,'D02は給水・残水・蒸気相当量、D05-Vは接触部の皮膜と残熱を同じ接触番号で照合する。',15)
        text(p,32,580,'図の皮膜は水セルから0.37 m以内の到達域。量と熱の収支、実時間、実機での蒸気越しの視認性は未確認。',13,SUB)
        p=page(doc,font,15,'火口と古い岩棚を含めた画面判定','D01 共有図    ／    固定地盤',
            '流下前の同一地盤。中央の受け皿、手前の西棚、奥の火口縁を同時に見る。')
        image(p,(32,135,617,452),HERE/'fixed-basin.jpg')
        text(p,643,166,'同じ地盤を使う範囲',18)
        for j,t in enumerate(['D01の火口・旧棚、D02の側流、','D05-Vの三時点を同一の地形へ','置いた。旧退路の支持と両岸の','接触点を元の高さに固定した。']):
            text(p,643,201+j*28,t,14)
        text(p,643,339,'背景の保留',18,RUST)
        for j,t in enumerate(['手前の旧棚には段が繰り返す。','左奥の火口縁が垂直に切れる。','火口の支持変更は16頁に分離。']):text(p,643,371+j*27,t,14)
        text(p,32,493,'資料全体の扱い',20)
        text(p,32,530,'2–9頁は比較履歴。10–11・13–15頁は上記の棚または固定地形を含む下書き。12頁は断面の採用待ち。',14)
        text(p,32,563,'遠景の転石・崖錐は見かけの薄層だけを補間した。元の支持面との差は最大0.115 m、元の退路は除外。',14)
        text(p,32,598,'各図の版・担当・未検証条件はD05-Vの判定票に記録。実機の通行・採掘は保留。',13,SUB)
        p=page(doc,font,16,'支流の外で火口縁を戻す案','D01 別提案    ／    支持面の変更あり',
               '同じ西棚から溶岩を外した。左は本冊の固定地盤、右は支溝から離れた火口で高さ制限を局所化した案。')
        text(p,32,146,'共有中の地盤　／　左奥で急に切れる',17)
        text(p,484,146,'別提案　／　元の火口の勾配が現れる',17)
        image(p,(32,158,928,400),HERE/'crater-proposal.jpg')
        section=np.loadtxt(HERE/'crater-z40.csv',delimiter=',',skiprows=1)
        def samples(column):
            return [(78+(a+5)*26,557-b*7.3) for a,b in section[:,[0,column]]]
        for yy in (0,5,10,15):
            y=557-yy*7.3;p.draw_line((78,y),(598,y),color=RULE,width=.5);text(p,40,y+4,str(yy),10,SUB)
        p.draw_polyline(samples(2),color=RUST,width=2.4)
        p.draw_polyline(samples(1),color=SLATE,width=1.6,dashes='[4 3] 0')
        for xx in (-5,0,5,10,15):text(p,72+(xx+5)*26,578,str(xx),11,SUB)
        text(p,32,425,'Z＝40 m    ／    Y（m）',13)
        text(p,616,569,'X（m）',11,SUB)
        text(p,642,429,'破線　使用中の地盤',14,SLATE)
        text(p,642,457,'実線　別提案の地盤',14,RUST)
        text(p,642,495,'X＝3 mで＋8.774 m。',15)
        text(p,642,524,'Z＜19 mの手前の退路、',14)
        text(p,642,549,'接触部・横断候補は同高。',14)
        text(p,32,604,'奥の支持面が変わるため、D01で旧通路・流域・岩体IDへの影響を別審査する。共有図は旧支持のまま。',14)
        for i in [0,*range(9,16)]:
            pp=doc[i]
            if i:
                pp.insert_link({'kind':fitz.LINK_GOTO,'from':fitz.Rect(31,628,429,657),'page':14})
        for j,num in enumerate([10,11,13,14]):
            doc[0].insert_link({'kind':fitz.LINK_GOTO,'from':fitz.Rect(30,385+j*44,899,420+j*44),'page':num-1})
        doc.set_toc([[1,s,i+1] for i,s in enumerate(CHAPTERS)])
        doc.set_metadata({'title':'LifeRP D05-V ｜ 西の岩棚と溶岩の三時点','subject':'設計レビュー　採用待ち'})
        doc.save(out,garbage=3,deflate=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('rendered',type=Path);ap.add_argument('baseline_pdf',type=Path)
    ap.add_argument('--output',type=Path,default=OUT)
    args=ap.parse_args();assemble(args.rendered.resolve(),args.baseline_pdf.resolve(),args.output)
