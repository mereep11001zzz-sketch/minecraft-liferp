"""Rebuild only the changed cross-owner pages, with their original folios and links.

Run against the three owner PDFs at 3301c22 (pass --base-dir); output next to their
decision sheets. Source photographs are used verbatim, without regrading or cropping.
"""
import argparse
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import fitz
from fontTools import subset
from fontTools.ttLib import TTCollection

HERE=Path(__file__).resolve().parent
OWNER=HERE.parents[1]
LAND=HERE.parent/'d01-ridge-shore'
WATER=HERE.parent/'d02-sky-shore'
LAVA=HERE.parent/'d05-v/surface-r2'
PAPER=(.985,.978,.953); INK=(.085,.17,.16); GREEN=(.07,.35,.29); GRAY=(.26,.34,.32)
BASE='https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3301c22bca498cd1b86d4e422cd4f809310d1ad0/docs/experience-design/owner-reviews/'
SPECS={
 'd03': {
  3:('同じ若マツを、二つの葉量で比べる', '双岩沢の実生・若木・成木。中央の二本は同じ個体で、枝の付け根と幹径は共通。',
     [('同じ方向光・直交投影　｜　目盛 1 m、36画面画素/m',HERE/'age.jpg')],
     ['若マツの内部がどこで開き、葉先がどれだけ残るかを中央二枚で追う。','個体間の違いは第一分岐・幹径・樹高で読む。一個体が育つ経過は未観察。']),
  4:('海岸の一本に、空がどこまで入るか', '砂浜の個体127。根の位置・太枝・画角・光・縮尺を合わせ、枝先の造形を比較。',
     [('比較履歴　｜　水平',LAND/'coast-eye-before.jpg'),('修正案　｜　水平',LAND/'coast-eye-after.jpg'),
      ('比較履歴　｜　見上げ',LAND/'coast-under-before.jpg'),('修正案　｜　見上げ',LAND/'coast-under-after.jpg')],
     ['先端の面から付け根へたどる。上段に現れた隙間が、下段でも葉の厚さと両立するか。','海岸の低い分岐はこの設計個体の特徴。樹種名・樹齢の判定には別の資料が要る。']),
  10:('根を支える場所は、三つの岸でどう違うか','D01・D02の共用画像。各地点の水際から後背地へ、根を保てる材と高さを追う。',
     [('川岸　｜　低い岸と根元',WATER/'river-after.jpg'),('砂浜　｜　汀線と後浜',WATER/'sand-after.jpg'),('岩礁　｜　岩の割れと土だまり',WATER/'rock-after.jpg')],
     ['川岸左は道材が直角に切れ、砂浜の濡れ帯は幅広く続き、岩礁中央には平行な段が残る。','三つの全景は下書き。植生の接地はD01、冠水の経過はD02、根づきと季節ごとの生残はD03で照合する。'])},
 'd05': {
  3:('固化岩を受け取るまでの三時点','D05-Vの発光オフ図を共有。三コマとも同じ受け皿・同じ視点・同じ光。',
     [('左　流動中　　　　　　　　　　　中央　冷却中　　　　　　　　　　右　固化・放熱後', LAVA/'stages-off.jpg')],
     ['左奥で火口の縁が垂直に切れ、西の棚では段が反復する。三つの全景は下書き。','受け渡すのは発行済みの岩体IDと体積。元の退路は4頁の比較履歴、今の固定地形はD01の48頁で照合する。'])},
 'd25': {
  5:('同じ天気の変化を、海岸と高地でどう読むか','上は砂浜の同位相・同水位。下は双岩沢の尾根を使った寒冷地の試験例。条件は各段で固定。',
     [('砂浜　｜　晴天',WATER/'weather-clear.jpg'),('砂浜　｜　嵐前',WATER/'weather-front.jpg'),('尾根　｜　風の当たる面に残った雪',HERE/'upland-rest.jpg'),('尾根　｜　雪の残る面が広がる条件',HERE/'upland-after.jpg')],
     ['上段はD02と同じ砂浜。中央下に一様な濡れ帯が続くため、晴天も嵐前も全景は下書き。','下段は尾根の上向き面と遮られた面で着雪を比較。共通の擾乱後の雪量・海風と経過時間は未校正。'])}
}
COVERS={'d03':'差し替え　3頁　若マツの基準　／　4頁　海岸個体127　／　10頁　三つの岸',
        'd05':'差し替え　3頁　発光オフの三時点。固化岩の受領・残量は2・9頁。',
        'd25':'差し替え　5頁　海岸の晴天・嵐前と、寒冷地の斜面に残る雪。'}

def font(weight,chars):
    t=TTCollection('/usr/share/fonts/opentype/noto/NotoSansCJK-'+weight+'.ttc',lazy=True).fonts[0]
    sub=subset.Subsetter(options=subset.Options(retain_gids=True));sub.populate(text=chars);sub.subset(t)
    buf=BytesIO();t.save(buf);return fitz.Font(fontbuffer=buf.getvalue())

def write(pg,xy,msg,size,bold=False,color=INK):
    face=F[bold]
    pg.insert_font(fontname='ShareB' if bold else 'ShareR',fontbuffer=face.buffer)
    assert xy[0]+face.text_length(msg,fontsize=size)<948,(msg,size)
    pg.insert_text(xy,msg,fontname='ShareB' if bold else 'ShareR',fontsize=size,color=color)

def region(pg,rect):
    pg.add_redact_annot(rect,fill=PAPER)
    pg.apply_redactions(images=fitz.PDF_REDACT_IMAGE_REMOVE,graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED)

def paste(pg,index,count,label,path):
    if count in (3,4):
        x=36+(index%2)*451
        y=135+(index//2)*177
        area=fitz.Rect(x,y+8,x+436,y+147)
        if count==3 and index==2:
            x=260;area=fitz.Rect(x,y+8,x+436,y+147)
    elif count==2:
        x=36+index*451;y=190;area=fitz.Rect(x,y+18,x+436,y+248)
    else:
        x=36;y=154;area=fitz.Rect(x,y+24,924,486)
    write(pg,(x,y),label,14,True,GREEN)
    pg.insert_image(area,filename=str(path),keep_proportion=True)

def book(key,source):
    d=fitz.open(source/f'{key}.pdf')
    # The physical page order and incoming links are retained.
    for n,(title,intro,images,notes) in SPECS[key].items():
        pg=d[n-1];region(pg,fitz.Rect(0,0,960,632))
        write(pg,(35,33),f'LifeRP  /  {key.upper()}     担当原本からの差し替え　　設計レビュー',14,True,GREEN)
        write(pg,(35,82),title,26,True);write(pg,(36,111),intro,14)
        for i,(label,p) in enumerate(images):paste(pg,i,len(images),label,p)
        pg.draw_line((36,511),(924,511),color=(.68,.73,.68),width=.8)
        for j,note in enumerate(notes):write(pg,(36,545+28*j),note,14)
        write(pg,(36,612),'前の同頁を固定版で開く　↗',12,False,GREEN)
        pg.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(33,591,300,626),'uri':BASE+key+'.pdf#page='+str(n)})
        # Keep only relevant footer labels below the rule.
        region(pg,fitz.Rect(204,634,823,665))
    if key=='d05':
        pg=d[3]
        write(pg,(402,33),'旧地図の起点　／　現行の固定地形 D01 48頁　・　発光オフの三時点 本冊3頁',12,True,GREEN)
        pg.insert_link({'kind':fitz.LINK_GOTO,'from':fitz.Rect(400,12,922,42),'page':2})
    toc=d.get_toc()
    for row in toc:
        if row[1]=='統合版から引き継ぐ比較':row[1]='担当原本の現行図と比較履歴'
        elif row[0]==2 and row[2] in SPECS[key]:row[1]=SPECS[key][row[2]][0]
    d.set_toc(toc)
    pg=d[0];region(pg,fitz.Rect(33,207,925,257))
    write(pg,(36,238),COVERS[key],16,True,GREEN)
    region(pg,fitz.Rect(33,302,520,337))
    write(pg,(39,327),'担当原本の差し替え・比較履歴',16,True,GREEN)
    pg.insert_link({'kind':fitz.LINK_GOTO,'from':fitz.Rect(34,305,518,337),'page':3 if key=='d03' else 2})
    pg.insert_link({'kind':fitz.LINK_GOTO,'from':fitz.Rect(34,212,925,250),'page':min(SPECS[key])-1})
    d.save(OWNER/f'{key}.pdf',garbage=4,deflate=True);d.close()

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--base-dir',required=True,type=Path)
    parser.add_argument('owners',nargs='*',default=list(SPECS))
    args=parser.parse_args()
    chars=Path(__file__).read_text()
    F={False:font('Regular',chars),True:font('Bold',chars)}
    for owner in args.owners:book(owner,args.base_dir)
