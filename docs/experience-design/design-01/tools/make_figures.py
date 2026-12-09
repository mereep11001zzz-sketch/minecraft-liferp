"""Exact source sections and comparison boards for the design publication."""
from pathlib import Path
import json,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.font_manager import FontProperties

HERE=Path(__file__).resolve().parent;OUT=HERE.parent;REPO=OUT.parents[2]
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
BOLD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
FP=FontProperties(fname=FONT)
plt.rcParams.update({'font.family':FP.get_name(),'axes.unicode_minus':False,'font.size':12})
INK='#203641';BG='#f4f5f1';TEAL='#147d73';ORANGE='#b87430'
def font(n,b=False):return ImageFont.truetype(BOLD if b else FONT,n)
def cut(path,zcut,exclude_closed=False):
    d=json.loads(Path(path).read_text());origin=np.array(d.get('unhandled_root_fields',{}).get('world_origin_m',[0,0,0]))
    lines=[]
    for e in d['elements']:
        if exclude_closed and e.get('d01',{}).get('closed_body'):continue
        for f in e['faces'].values():
            p=np.array([e['vertices'][i]for i in f['vertices']])/16+origin
            for j in range(1,len(p)-1):
                tri=p[[0,j,j+1]];hits=[]
                for a,b in zip(tri,np.roll(tri,-1,axis=0)):
                    if (a[2]<=zcut<b[2]) or (b[2]<=zcut<a[2]):
                        t=(zcut-a[2])/(b[2]-a[2]);hits.append((a+t*(b-a))[:2])
                if len(hits)==2 and np.linalg.norm(hits[0]-hits[1])>1e-8:lines.append(hits)
    return np.array(lines)

def sections():
    old=REPO/'docs/experience-design/owner-reviews/supplement/d01-blockbench/terrain/futaiwa-b.compact.bbmodel'
    local=REPO/'docs/experience-design/rebaseline/books/D01/shelves.bbmodel'
    fig,axs=plt.subplots(2,1,figsize=(15,7.5),layout='constrained');fig.patch.set_facecolor(BG)
    counts=[]
    for ax,z in zip(axs,[50.5,59.5]):
        a=np.concatenate([cut(old,z,True),cut(local,z)]);n=cut(OUT/'models/futaiwa-r2.bbmodel',z)
        ax.add_collection(LineCollection(a,colors=ORANGE,linewidths=1.4,label='現行比較：地表＋局所岩棚'))
        ax.add_collection(LineCollection(n,colors=TEAL,linewidths=1.2,label='P01-R2：保存BBMODELの断面'))
        ax.set_xlim(20,111);ax.set_ylim(58,103);ax.set_aspect('equal');ax.grid(alpha=.15);ax.set_title(f'Z = {z} m  /  横・縦とも m（同じ縮尺）',fontproperties=FP);ax.set_xlabel('X (m)');ax.set_ylabel('Y (m)');ax.legend(prop=FP,fontsize=10,loc='upper left')
        counts.append({'z_m':z,'old_segments':len(a),'new_segments':len(n),'source':'saved bbmodel triangle-plane intersections'})
    fig.savefig(OUT/'figures/terrain-sections.png',dpi=160,facecolor=BG);plt.close(fig)
    fig,axs=plt.subplots(1,2,figsize=(14,5),layout='constrained');fig.patch.set_facecolor(BG)
    shelf=json.loads((OUT/'models/futaiwa-r2.bbmodel').read_text());so=np.array(shelf['unhandled_root_fields']['world_origin_m']);sv=np.array([q for e in shelf['elements'] if 'projecting-shelf' in e['name'] for q in e['vertices'].values()])/16+so;sy=float(sv[:,1].mean())
    for ax,path,z,lim in [(axs[0],OUT/'models/boundary-r1.bbmodel',2.5,((-1,7),(-.25,2.5))),(axs[1],OUT/'models/futaiwa-r2.bbmodel',59.5,((75.5,80),(sy-3,sy+3)))]:
        seg=cut(path,z);ax.add_collection(LineCollection(seg,colors=TEAL,linewidths=2));ax.set_xlim(*lim[0]);ax.set_ylim(*lim[1]);ax.set_aspect('equal');ax.grid(alpha=.2);ax.set_xlabel('X (m)');ax.set_ylabel('Y (m)')
    axs[0].set_title('岩側を切り欠いた受け口／土厚0.375 m',fontproperties=FP)
    axs[1].set_title('地形へ結合する張出し／厚0.50 m・突出0.75 m',fontproperties=FP)
    fig.savefig(OUT/'figures/contact-sections.png',dpi=170,facecolor=BG);plt.close(fig)
    (OUT/'section-check.json').write_text(json.dumps({'sections':counts,'not_a_schematic':True,'collision_runtime_checked':False},indent=2))

def plan():
    b=np.load(REPO/'docs/progress/09.1-01/futaiwa/terrain/basin.npz');n=np.load(OUT/'models/futaiwa-surface.npz');route=np.genfromtxt(REPO/'docs/progress/09.1-01/futaiwa/terrain/route.csv',delimiter=',',names=True)
    delta=np.max(np.abs(n['corners']-b['corners']),axis=-1);p=n['protected']
    fig,axs=plt.subplots(1,2,figsize=(12,8),layout='constrained');fig.patch.set_facecolor(BG)
    im=axs[0].imshow(n['corners'].mean(-1),origin='lower',cmap='terrain',extent=[0,112,0,128],vmin=45,vmax=100)
    fig.colorbar(im,ax=axs[0],shrink=.55,label='Y (m)')
    rgb=np.zeros((128,112,3));rgb[:]=[.84,.86,.80];rgb[delta>1e-7]=[.82,.62,.34];rgb[p]=[.25,.57,.64]
    axs[1].imshow(rgb,origin='lower',extent=[0,112,0,128])
    for ax in axs:
        ax.plot(route['x'],route['z'],color='#f8ec73',linewidth=3)
        ax.scatter([67.35,76.5],[86.5,121.5],s=[60,70],marker='s',color=['#ab2440','#524478'])
        ax.set_xlabel('X (m)');ax.set_ylabel('Z (m)');ax.set_xlim(0,112);ax.set_ylim(0,128)
    axs[0].set_title('新地盤の平面 / 黄：採用道',fontproperties=FP)
    axs[1].set_title('青：保護接地 / 黄土：改変 / 灰：同高\n赤：乾いた立点 / 紫：J根元',fontproperties=FP)
    fig.savefig(OUT/'figures/change-plan.png',dpi=155,facecolor=BG);plt.close(fig)
    fig,ax=plt.subplots(figsize=(14,4),layout='constrained');fig.patch.set_facecolor(BG)
    from verify_models import surface_support
    old_support=np.array([surface_support(b['corners'],float(q['x']),float(q['z'])) for q in route])
    new_support=np.array([surface_support(n['corners'],float(q['x']),float(q['z'])) for q in route])
    ax.plot(route['s'],old_support,color=ORANGE,lw=4,label='旧原本から計算した厳密支持');ax.plot(route['s'],new_support,color=TEAL,lw=1.5,ls='--',label='新原本から計算した厳密支持')
    ax.set(xlabel='採用経路の距離 (m)',ylabel='支持高 Y (m)',xlim=(0,float(route['s'][-1])))
    ax.grid(alpha=.2);ax.legend(prop=FP);ax.set_title('305地点 / 75.6942827 m / 中心線と0.60 m四方の支持を分けて照合',fontproperties=FP)
    fig.savefig(OUT/'figures/support-profile.png',dpi=160,facecolor=BG);plt.close(fig)

def materials():
    ns=[('stone','石'),('dirt','土'),('coarse_dirt','粗い土'),('dirt_path_top','踏まれた道'),('grass_block_top','草地'),('sand','砂'),('gravel','礫'),('basalt_top','固い火山地盤')]
    im=Image.new('RGB',(2200,1330),BG);d=ImageDraw.Draw(im);d.text((45,30),'原寸16×16画素と、同じ材の3×3反復',font=font(45,True),fill=INK)
    d.text((45,95),'比較用：Mojang / Microsoft Java 26.1.2保存材。1画素 = 0.0625 m。最近傍拡大。',font=font(24),fill=INK)
    for i,(n,label) in enumerate(ns):
        x=45+(i%4)*540;y=160+(i//4)*555;tile=Image.open(OUT/'materials/native16'/f'{n}.png').convert('RGB')
        d.text((x,y),label,font=font(30,True),fill=INK)
        im.paste(tile.resize((160,160),Image.Resampling.NEAREST),(x,y+55))
        rep=Image.fromarray(np.tile(np.array(tile),(3,3,1))).resize((300,300),Image.Resampling.NEAREST);im.paste(rep,(x+190,y+55))
        d.text((x,y+380),'16 px / 1 m',font=font(23),fill=INK);d.text((x+190,y+380),'48 px / 3 m',font=font(23),fill=INK)
        d.text((x,y+425),'画素の粒・反復・明暗をここで比較',font=font(20),fill=INK)
    im.save(OUT/'figures/material-native-board.png')

def revision():
    im=Image.new('RGB',(2000,1000),BG);d=ImageDraw.Draw(im)
    d.text((55,35),'同じ変更として確定する：地表・衝突・支持・素材の所在',font=font(42,True),fill=INK)
    cols=[(55,'変更前 r0',['見える地表 r0','当たり判定 r0','足が乗る面 r0','原地盤・残置・所持 r0']), (730,'確定前の照合',['掘る／回収／戻す量','場所と変更権限','人物・物との重なり','総量一致・同時操作']), (1405,'変更後 r1',['見える地表 r1','当たり判定 r1','足が乗る面 r1','同じ1回の量移動 r1'])]
    for x,title,lines in cols:
        d.rounded_rectangle((x,160,x+535,710),radius=18,outline=TEAL,width=4,fill='white');d.text((x+25,185),title,font=font(34,True),fill=INK)
        for i,line in enumerate(lines):d.text((x+25,285+i*92),line,font=font(27),fill=INK)
    for x in [620,1295]:
        d.line((x,420,x+70,420),fill=TEAL,width=8);d.polygon([(x+70,420),(x+48,406),(x+48,434)],fill=TEAL)
    d.text((65,780),'成立しない → 量・形・支持を変えず、理由を返す。確定後の再送 → 同じ結果を返す。',font=font(29,True),fill=INK)
    d.text((65,845),'保存は01の変更記録を30へ渡す。再入場で地表だけ・素材だけを先に復帰させない。',font=font(28),fill=INK)
    d.text((65,915),'設計上の契約図。実装・実保存・同時参加での試験は未実施。',font=font(25),fill='#5b6d76')
    im.save(OUT/'figures/revision-contract.png')

if __name__=='__main__':
    sections();plan();materials();revision()
    im=Image.open(OUT/'figures/material-sections.png')
    im.crop((0,145,2500,805)).save(OUT/'figures/material-section-upper.png')
    im.crop((0,895,2500,1545)).save(OUT/'figures/material-section-lower.png')
