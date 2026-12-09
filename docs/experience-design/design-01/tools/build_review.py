"""Paginated review book from the exact saved images, ledgers, and audit records.

Builds review.html and page-map.json from saved inputs. Print the same HTML with
WeasyPrint; this does not operate a website or implement any Minecraft feature.
"""
from pathlib import Path
import json,html,os,hashlib,re
HERE=Path(__file__).resolve().parent;OUT=HERE.parent;REPO=OUT.parents[2]
VERSION='P01-R2-20261210'
BASE='https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/'
SOURCE=os.environ.get('P01_SOURCE_COMMIT','').strip()
if not re.fullmatch(r'[0-9a-f]{40}',SOURCE):
 raise SystemExit('P01_SOURCE_COMMIT must be the verified 40-character GitHub commit containing the published sources. No provisional default is allowed.')
if SOURCE in {'e7d6e2ca154af10762dc82b4fcd7cf627dbe97a9','2c4c72a5d8515159dfd93b99e1370c0d162bced7'}:
 raise SystemExit('This checkpoint predates the recovered landscape sources. Publish those files first, then provide their verified source commit.')
PRE='docs/experience-design/design-01/'
refs=json.loads((OUT/'references/references.json').read_text())['records']
impact=json.loads((OUT/'phase-impact.json').read_text())
geo=json.loads((OUT/'geometry-check.json').read_text())
ledger=json.loads((OUT/'material-cycle.json').read_text())
validation=json.loads((OUT/'model-validation.json').read_text())
site_details=json.loads((OUT/'site-detail-manifest.json').read_text())
uv_report_path=OUT/'uv-continuity-check.json'
uv_report=json.loads(uv_report_path.read_text())
uv_render=json.loads((OUT/'uv-render-manifest.json').read_text())
render_manifest=json.loads((OUT/'render-manifest.json').read_text())
render_images={item['image']:item for item in render_manifest['images']}
image_evidence={}
_sha_cache={}
def sha256_file(path):
 path=Path(path).resolve()
 if path not in _sha_cache:
  _sha_cache[path]=hashlib.sha256(path.read_bytes()).hexdigest()
 return _sha_cache[path]

def figure_role(name):
 """Use saved filenames to declare publication roles, never to infer validation."""
 if (name.startswith('uv-') and '-before.' in name) or '-current-' in name or '-history47-' in name or name.endswith('-old.jpg') or name=='publication-backgrounds.png':
  return 'history','比較履歴'
 if (name.startswith('uv-') and '-after.' in name) or '-new-' in name or name.endswith('-new.jpg') or name.startswith('fps-'):
  return 'r2-candidate','現行候補 R2'
 if name.startswith('uv-') and name.endswith('-section.png'):
  return 'unchanged-section','保存断面 R1 / R2'
 if name.startswith('site-section-') or name=='terrain-sections.png':
  return 'inherited-geometry','保存R1形状記録 / R2同形'
 if name.startswith('boundary-') or name=='contact-sections.png':
  return 'inherited-specimen','保存境界試験片（R1から継承）'
 if name.startswith('cycle-') or name.startswith('material-section-'):
  return 'preserved-material','保存素材見本'
 return 'supporting-figure',''

def check_image_evidence(path):
 """Read-only checks: candidate R2 files, sidecars, manifests, and source hashes.

 Historical sidecars include obsolete cache labels. They remain history; only
 current candidates are required to resolve every saved source file here.
 """
 if path in image_evidence:return image_evidence[path]
 file=OUT/path
 role,label=figure_role(file.name) if path.startswith('figures/') else ('reference','出典画像')
 record={'image':path,'publication_role':role,'label':label,'image_sha256':sha256_file(file)}
 sidecar=file.with_suffix('.json')
 data=json.loads(sidecar.read_text()) if sidecar.is_file() else None
 if isinstance(data,dict) and data.get('image_sha256'):
  if data['image_sha256']!=record['image_sha256']:
   raise ValueError('Image differs from saved sidecar: '+path)
  record['sidecar']=str(sidecar.relative_to(OUT))
  record['sidecar_sha256']=sha256_file(sidecar)
 if role=='r2-candidate':
  if not isinstance(data,dict) or data.get('source_revision')!='r2':
   raise ValueError('Current candidate lacks an R2 sidecar: '+path)
  if data.get('Minecraft') is not False or data.get('Blockbench_UI_checked') is not False:
   raise ValueError('Candidate must retain unverified Minecraft/Blockbench status: '+path)
  expected_manifest='uv-render-manifest.json' if file.name.startswith('uv-') else 'render-manifest.json'
  entries=uv_render['images'] if expected_manifest.startswith('uv-') else render_images
  entry=entries.get(file.name)
  if not isinstance(entry,dict):
   raise ValueError('Candidate absent from saved manifest: '+path)
  for key in ('image_sha256','source_revision','geometry_and_uv_buffer_sha256','source_files'):
   if entry.get(key)!=data.get(key):
    raise ValueError('Candidate manifest/sidecar mismatch ('+key+'): '+path)
  sources=data.get('source_files',{})
  r2_sources=[name for name in sources if name.startswith(PRE+'models/') and name.endswith('-r2.bbmodel')]
  if len(r2_sources)!=1:
   raise ValueError('Candidate needs exactly one saved R2 terrain source: '+path)
  for name,digest in sources.items():
   source=(REPO/name).resolve()
   if not source.is_relative_to(REPO) or not source.is_file():
    raise FileNotFoundError('Candidate source is missing: '+name)
   if sha256_file(source)!=digest:
    raise ValueError('Candidate source hash mismatch: '+name)
  record.update({'source_revision':'r2','manifest':expected_manifest,
                 'source_files':sources,'source_hashes_match':True,
                 'Minecraft':False,'Blockbench_UI_checked':False})
 elif role=='unchanged-section':
  entry=uv_render.get('sections',{}).get(data.get('site')) if isinstance(data,dict) else None
  if not isinstance(entry,dict) or entry.get('image_sha256')!=record['image_sha256']:
   raise ValueError('Saved section differs from UV manifest: '+path)
  for name,digest in data.get('source_files',{}).items():
   if sha256_file(REPO/name)!=digest:raise ValueError('Section source hash mismatch: '+name)
  record.update({'manifest':'uv-render-manifest.json','source_files':data['source_files'],
                 'source_hashes_match':True,'runtime_collision_or_walk_test':False})
 image_evidence[path]=record
 return record

for site_id in ('futaiwa','estuary','coast','volcano'):
 for suffix in ('overview-before.jpg','overview-after.jpg','foot-before.jpg','foot-after.jpg','section.png'):
  required=OUT/'figures'/f'uv-{site_id}-{suffix}'
  if not required.is_file():raise FileNotFoundError(required)
pages=[]
def esc(s):return html.escape(str(s))
def link(path,label=None):
 target=(OUT/path).resolve()
 if not target.is_file() or not target.is_relative_to(REPO):
  raise FileNotFoundError('Internal source link has no saved file: '+path)
 return '<a href="'+BASE+SOURCE+'/'+str(target.relative_to(REPO))+'">'+esc(label or path)+'</a>'
def ref(i):
 r=refs[i-1];return '<a href="'+r['url']+'">'+esc(r['id']+' '+r['author']+'｜'+r['title'])+'</a>'
def img(path,caption='',height=255,cls=''):
 if not (OUT/path).is_file():raise FileNotFoundError('Review image is missing: '+path)
 evidence=check_image_evidence(path)
 if evidence['label'] and evidence['publication_role']!='reference':
  caption='<b>'+esc(evidence['label'])+'</b>｜'+caption
 return f'<figure class="{cls}"><img src="{path}" style="height:{height}px"><figcaption>{caption}</figcaption></figure>'
def fig(n,caption='',height=255):return img('figures/'+n,caption,height)
def photos(n,caption='',height=255):return img('references/'+n,caption,height)
def grid(items,cols=2):return '<div class="grid cols'+str(cols)+'">'+''.join(items)+'</div>'
def table(headers,rows,cls=''):
 return '<table class="'+cls+'"><thead><tr>'+''.join('<th>'+h+'</th>'for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(v)+'</td>'for v in row)+'</tr>'for row in rows)+'</tbody></table>'
def note(s,kind='note'):return '<div class="'+kind+'">'+s+'</div>'
def p(s):return '<p>'+s+'</p>'
def add(title,body,key,judgment='',sources=''):
 n=len(pages)+1;pages.append({'page':n,'key':key,'title':title,'judgment':judgment,'sources':sources,'body':body})
def page_refs(*groups):
 """Resolve explicit page keys after all pages exist; historical citations stay literal."""
 return '{{pages:'+'|'.join(groups)+'}}'
def pair(view,mode,title='双岩沢',height=300):
 return grid([fig(f'futaiwa-{view}-current-{mode}.jpg','旧比較候補：保存Bの地表＋再編版の局所岩棚',height),fig(f'futaiwa-{view}-new-{mode}.jpg','P01-R2候補：保存した編集原本から描画',height)])
def site(site,title):
 return grid([fig(f'{site}-history47-clay.jpg','旧47頁の不採用候補｜無地',220),fig(f'{site}-new-clay.jpg','P01-R2候補｜無地',220),fig(f'{site}-history47-textured.jpg','旧47頁の不採用候補｜材あり',220),fig(f'{site}-new-textured.jpg','P01-R2候補｜材あり',220)])
def smallrow(k,title,body):return '<div class="card"><b>'+title+'</b><div>'+body+'</div></div>'

add('地形・地表・歩行',
 '<div class="kicker">LifeRP / 設計01 / '+VERSION+'</div>'+fig('futaiwa-overview-new-textured.jpg','新候補の設計レンダー。Minecraftの実画面ではありません。',355)+
 grid([smallrow('','この冊で判断すること','地形全体・岩土の境界・歩行の支持・掘削から埋戻しまで。'),smallrow('','現在の状態','詳細設計・編集見本・比較資料。採用未判定／MOD未実装／実機未検証。')])+note('既決の道筋・支持面・作業立点・草花C・根元Jは継承。水の動き、天候、成長、溶岩の流動は他フェーズの担当。'),
 'cover',sources='対象ブランチ design/18-phases-terrain。原本保存点 '+esc(SOURCE)+'。')

add('見る順序と、今回変えたもの',
 table(['見る範囲','確認する図','採否の問い'],[
 [page_refs('legacy..native-materials')+'｜根拠と既決値','原本照合、作品・実写真、原寸材','参照から自作のどの形・材へ反映したか。'],
 [page_refs('overview-clay..boundary')+'｜双岩沢','全景→通常目線→足元→断面','局所棚だけでなく背景まで形が成立しているか。'],
 [page_refs('estuary..volcano-section-camera')+'｜別立地','全景・目線/足元・断面と固定カメラ','河口・砂浜/岩礁・火山の地盤を同条件で比べる。'],
 [page_refs('uv-futaiwa-overview..uv-volcano-section')+'｜4立地のUV修正前後','4立地の全景・足元・断面','材の継ぎ目と、形状そのものの品質残を区別できるか。'],
 [page_refs('ledger..reentry')+'｜素材と変更','4材×5状態、断面、同revision、再入場','拾わない分が残り、回収と戻しを二重計上していないか。'],
 [page_refs('acceptance..decisions')+'｜受入と出版','足元・FPS・全フェーズ影響・採否票','設計確認と実機検証、更新済と更新待ちを分けているか。']])+ 
 grid([fig('futaiwa-overview-current-clay.jpg','比較元：B地表＋局所棚',205),fig('futaiwa-overview-new-clay.jpg','新候補：自由域を全景で再構成',205)])+
 note('旧49頁・47頁は不採用の履歴。本冊の64頁とは別版。広い滑面・反復する段・背景の造形には品質判定が残る。資料の刊行やUV修正を、全景の合格・採用確定に置き換えない。','warn'),
 'reading-map','01-G01〜G12 / D01-MT01〜MT09')

add('旧決定を原本から固定する',
 grid([fig('change-plan.png','保護域と新候補の変更域。採用面を後から上書きしない。',340),table(['既決・原本照合','結果'],[
 ['世界の尺度','1ブロック＝1 m、16画素/m'],['道筋','route.csv 305点／75.6942827 m（表示75.694 m）'],
 ['支持範囲','0.60 m四方の最高面'],['衝突の解像度','水平1/32 m・鉛直1/256 m'],['乾いた作業立点','X67.35, Z86.50／支持Y64.790625 m'],
 ['採用C','草5737株・花519株'],['J修正版','foot.npy 1398頂点行・466三角面'],['新候補の保護域',str(geo['protected_cells'])+'セル／J中心から5 m']])])+ 
 p('作業立点の中心地表Y64.715625 mと、0.60 m四方の支持Y64.790625 mは異なる。64.791 mは表示の丸めであり、新仕様値ではない。')+
 note('支持を保つための保護幅・Jの5 m範囲は今回の作業上の保護条件。旧採用値と混同しない。旧09.1-01・09.1-02のファイル自体は編集しない。'),
 'legacy',sources=link('legacy-decisions.md')+' / '+link('geometry-check.json'))

add('公式Style Guideを、検査項目へ落とす',
 grid([photos('guide-uv_ratio.png','UVの縦横比と粒度。© MasterianoX / Blockbench Wiki',190),photos('guide-block_tiling.png','材の反復。© MasterianoX / Blockbench Wiki',190),photos('guide-rotations.png','回転と輪郭。© MasterianoX / Blockbench Wiki',190)],3)+
 table(['役割','01の仕様','判定する見本'],[
 ['立体','棚の厚み・上端/裾・乗れる面・掘った断面。等間隔の自動階段で面数を増やさない。','無地全景'+page_refs('overview-clay')+'、断面'+page_refs('terrain-sections..boundary')],
 ['平面','厚みがない被覆だけ。支持や岩棚の厚みを平面で代用しない。','境界'+page_refs('boundary')+'、断面'+page_refs('material-sections')],
 ['テクスチャ','細粒・色むら・細い岩肌。16画素/mを保ち、伸縮・ミクセル・過剰なノイズを検査。','原寸/3×3反復'+page_refs('native-materials')+'、UV前後'+page_refs('uv-futaiwa-overview..uv-volcano-section')+'、検証'+page_refs('verification')]])+
 note('ガイドは、全地形を1 m角の階段にする指示ではない。必要な形を少ない読みやすい面で作り、巨大な滑面や反復する縞も避ける。BBMODEL形式だけで適合済とは判定しない。'),
 'style-guide','01-G12 / D01-A05',ref(1))

add('作品から読む：岩棚の厚みと大きな面',
 photos('arctic-explorer-official.png','Wacky / Lenni Määttänen「Arctic explorer」© 作者。右奥の崖と下側の張出しを比較。',245)+
 grid([fig('futaiwa-ledge-detail-new-clay.jpg','自作：張出しの上面・裏面・地盤との接合',215),fig('coast-front-new-clay.jpg','自作：海側から見た岬の厚みと複数の高さ',215)])+
 note('作者はBlockbenchで造形・テクスチャ、Blenderで照明・レンダーと記載。完成画像を確認した。公開bbmodel・動画のフレームは未確認。形やテクスチャの直接転用はしていない。'),
 'reference-arctic','01-G03 / 01-G09',ref(2))

add('実地形から読む：層・割れ・崩れた裾',
 grid([photos('oboke-photo.jpg','大歩危小歩危の実写真：三好ジオパーク推進協議会。層の傾き・折れを見る。',225),photos('oboke-fracture-diagram.png','同協議会の亀裂の解説図。写真の縮尺はゲーム値に換算しない。',225)])+
 grid([fig('futaiwa-rock-new-clay.jpg','自作：母岩の上端と裾、土のくぼみ',220),fig('futaiwa-ledge-detail-new-textured.jpg','自作：岩棚の前面と土の裾。転石5個の全数を示す画角ではない。',220)])+
 note('露頭の主方向、交差する割れ、崖下の転石、土が残る凹部を別の役割で組む。大歩危の岩種や寸法の忠実な複製とはしない。転石の回収量は05へ渡す。'),
 'reference-oboke','01-G02 / 01-G03',ref(4)+' / '+ref(5))

add('作品から読む：道端・土だまり・硬い岩端',
 photos('cozy-cabin-official.png','Shroomy & RedstoneMvv / Mark「Cozy Cabin」© 作者。前景の土草境界と右岸の岩端を比べる。',240)+
 grid([fig('boundary-textured.jpg','自作：硬い岩端／土が受け止める草側／踏まれた道端',240),fig('contact-sections.png','岩を切り欠いた受け口に土層を置く。図は保存原本の断面。',240)])+
 note('公式掲載の完成図を確認。作者原本・制作動画・裏面・UVは未確認、作者SNSは取得できず。境目を一律にぼかす根拠にはしない。夕景の雰囲気を材の合格判定へ流用しない。'),
 'reference-cozy','01-G04/05',ref(3))

add('実写真を立地ごとに使い分ける',
 grid([photos('estuary-tidal-flats.jpg','河口の低い分流と細粒地。Photo: Research Planning, Inc. / NOAA。撮影地不明。',180),photos('coast-rockfall.jpg','硬い崖・岩屑・砂の低地。Photo: NPS, Point Reyes。',180),photos('lava-old-ground.jpg','古い固体面と粗い岩屑。Photo: USGS / NPS, Kīlauea 2016。',180)],3)+
 grid([fig('estuary-new-textured.jpg','河口：非対称な主水路、細粒棚、砂礫の舌',165),fig('coast-front-new-textured.jpg','海岸：湾入する砂浜、複数の岩端、落石',165),fig('volcano-new-textured.jpg','火山：古い固体ローブ、冷却割れ、灰の低所',165)],3)+
 table(['実写真から使う考え方','自作へ固定する範囲'],[['堆積/侵食・粒の違い・固体の輪郭','固定した地盤と支持面のみ。水面は位置関係の基準。'],['撮影地・年代・作品の確認範囲','各REFに明記。生成画像は実写真の代用に使わない。'],['WorldPainter作品','広域構成の参考に限定。Blockbenchで造形した証拠には使わない。']]),
 'reference-sites','01-G08〜G10',ref(6)+' / '+ref(7)+' / '+ref(8)+' / '+ref(9)+' / '+ref(11))

add('材の基準：原寸16×16と3×3反復',
 fig('material-native-board.png','Minecraft既存材を比較基準にし、画素の粒・色・陰影・繰り返しを揃える。',450)+
 note('原寸は16画素で1 m。埋込256画素シートは同じ16画素材の反復を16 m分並べたもので、高精細化ではない。草色は固定比較用#91BD59。境界マスクは既存画素を選び分け、厚みのある別層にしない。')+
 p('材出典：Mojang / Microsoft Java 26.1.2の固定比較ソース。新しいバージョンという主張ではない。原寸PNG・反復シート・SHAは '+link('materials/provenance.json')+'。'),
 'native-materials','D01-A05',ref(1)+' / '+ref(10))

add('全景①：材を外して尾根から岸まで見る',pair('overview','clay',height=338)+
 table(['同じ条件','判断すること'],[['同じ眼・注視点・画角・光・縮尺。植物と基準水面を外して地盤を露出。','尾根→斜面→谷→岸がつながるか。棚だけ良くて背後が旧版に残っていないか。'],['保護する接地面以外は新候補の地盤へ再構成。','長い板、等間隔の段、広い滑面、反復する縞が景観を支配していないか。']])+
 note('判断欄：採用 □／条件付き □／差戻し □。ここで全景を通過しなければ、局所の岩棚だけで01全景の合格にしない。'),
 'overview-clay','01-G01 / 01-G02',link('scene.json')+' / '+link('models/futaiwa-r2.bbmodel'))

add('全景②：既存材との粒度と色のつながり',pair('overview','textured',height=338)+
 p('旧新の比較では同じCの草花とJの代表木を使う。林全体の樹種構成・成長を決め直すものではない。地表の材ID、土の低所、露岩端を形と照合する。')+
 table(['差し戻す見え方','図で確認する場所'],[['材だけで崖の厚みを描く／岩と土の境目が一律の帯になる','東側露頭の上端・裾、谷底の岸'],['草の色や量だけで凹凸不足を隠す／旧斜面の材替えだけになる','左奥から右岸、道の背後までの全景']]),
 'overview-textured','01-G01 / D01-A05',link('render-manifest.json'))

add('通常目線①：無地の輪郭・張出し・接続',pair('eye','clay',height=350)+
 p('通常の目線で大きい面の向きが読めるかを確認する。遠景だけの印象で採用せず、上端・側壁・裾・足元へつながる面をたどる。')+
 note('設計カメラはscene.jsonへ固定。MinecraftのプレイヤーカメラやFOVの一致を実機で測ったものではない。'),
 'eye-clay','01-G02 / 01-G03',link('scene.json'))

add('通常目線②：材を付けても形が読めるか',pair('eye','textured',height=350)+
 table(['確認','採用条件'],[['岩肌','伸びた画素や材の細かさで厚み不足を隠していない。'],['道端','歩行できる裸地・踏まれにくい脇・土が残る凹部の違いが見える。'],['背景','局所棚だけ新しく、背景全体が旧版の形に取り残されていない。']]),
 'eye-textured','01-G02 / D01-A05')

add('足元：形と材を同じ位置で比べる',
 grid([fig('futaiwa-foot-current-clay.jpg','旧比較候補／無地',220),fig('futaiwa-foot-new-clay.jpg','新候補／無地',220),fig('futaiwa-foot-current-textured.jpg','旧比較候補／材あり',220),fig('futaiwa-foot-new-textured.jpg','新候補／材あり',220)])+
 note('採用面の形は固定。画像での見え方と、足が接する0.60 m四方の支持を別々に判定する。足浮き・穴への落下・段差越えは実機未検証。'),
 'foot-comparison','01-G06 / D01-W01〜04')

add('乾いた作業立点と、水辺の陸側',pair('bank','textured',height=335)+
 table(['守るもの','原本の値・判定'],[['作業立点','X67.35 m／Z86.50 m／最高支持Y64.790625 m'],['見える地面と支持','水際に近くても、洗い場の乾いた支持面を今回の景観変更で動かさない。'],['他フェーズへの入力','陸側境界・材・支持面版を02へ渡す。流れ・波・上陸動作の詳細は01で再設計しない。']]),
 'dry-workpoint','01-G06 / D01-R05',link('legacy-decisions.md'))

add('道全体の支持：305点を比較する',
 fig('support-profile.png','旧CSVの距離に沿った支持高。保存モデルからの独立照合結果は下表。',310)+
 table(['照合','結果・意味'],[['旧NPZと新NPZの厳密支持','全305点の0.60 m四方で差0 m。'],['旧近似と新近似（32×256）','全305点で差0 m。'],['旧CSVと厳密支持','最大約0.000003425 mの既存丸め差。'],['32×256近似と厳密支持','最大約0.008733 mの差が既存入力にある。新旧一致と誤差ゼロは異なる。']])+ 
 note('この検査は原本の数値照合。実機での足裏・ジャンプ・落下ダメージ・衝突の受入を通過したことにはしない。'),
 'support-profile','01-G06 / D01-R03',link('model-validation.json'))

add('採用C・J：接地を保った比較用の背景',pair('J','textured',height=340)+
 table(['原本','今回の扱い'],[['草花C','6256株のアンカーを使用。地盤変更による接地高差0 mを配列で照合。'],['根元J','採用foot.npyと代表木を引き継ぐ。保護域内の地盤を変更しない。'],['林全体','ここに示すのは代表木＋草花の固定背景。08の群落・樹形・林床全体の再設計や採用はしていない。']])+
 note('根接地の隙間・ちらつきは拡大図と実機で再確認が必要。原本の不変だけをもって、描画の全条件で合格としない。'),
 'cj-preservation','01-G07 / D01-R07〜08',link('legacy-decisions.md'))

add('断面：旧地形と新候補を同じ切断位置で比較',
 fig('terrain-sections.png','保存BBMODELから切断。Z=50.5 m／59.5 m。横と縦は同じメートル尺度。',470)+
 note('輪郭線は実メッシュの交線。材の色で厚みを補っていないか、旧地表が二重に残っていないかを確認する。外周の深い側面は試験場の切断端で、自然な崖の提案ではない。'),
 'terrain-sections','01-G02 / 01-G03',link('section-check.json'))

add('岩棚：張出し・裏面・地盤との結合',
 grid([fig('futaiwa-ledge-detail-new-clay.jpg','無地：上面・裏面・転石',235),fig('futaiwa-ledge-detail-new-textured.jpg','材あり：硬い岩端・土の裾',235)])+
 fig('contact-sections.png','右：張出し0.75 m／厚み0.50 mの候補。左：独立した土層の受け口。',235)+
 note('実際に裏面を持つ張出しはeast-middleの1見本。全棚が同じ構造という主張ではない。転石は5個の固定接地見本で、採取・運搬実装は05以降へ渡す。'),
 'shelf-detail','01-G03 / 01-G04')

add('境界を理由で変える：3種の設計見本',
 grid([fig('boundary-clay.jpg','無地：厚みを持つ地盤と土の受け口',260),fig('boundary-textured.jpg','材あり：硬い岩端／土草／踏圧',260)])+
 table(['境界','立体と材の分担','差し戻す条件'],[['露岩の端','厚い岩と切り欠いた受け口。硬い輪郭を保つ。','全てをぼかして岩厚が消える。'],['土が残る縁','0.375 mの独立土層と草の入り込み。','浮く土・岩と二重の体積・均一幅の縞。'],['踏まれた道端','支持面を共通にし、画素の分布で被覆を変える。','薄い被覆を別の足場の厚みにしてしまう。']])+
 note('局所の区画は比較用の試験片。これを同じ間隔で全景へ並べる設計ではない。'),
 'boundary','01-G04/05 / D01-A06')

add('河口：低い分流・細粒棚・砂礫の舌',site('estuary','河口')+
 note('非対称の主水路、支流と小流路、低い泥棚、内側の砂舌、上流側の礫舌、外側の侵食岸。双岩沢の高い棚を縮小・着色した形にはしない。固定水位は比較用。'),
 'estuary','01-G08',link('models/estuary-v2-design.json')+' / '+ref(6)+' / '+ref(7))

add('砂浜と岩礁：湾入する岸線と背後の低い尾根',site('coast','海岸')+
 note('同じ112×128 mでも、海岸は湾の凹み、砂浜、複数の高さの岬、背後の尾根と受けるくぼみで構成する。人工的な試験場外周は自然な海食崖の対象から除く。'),
 'coast','01-G09',link('models/coast-v2-design.json')+' / '+ref(8)+' / '+ref(11))

add('海側から見る：硬い岩端・割れ・落石',
 grid([fig('coast-front-history47-clay.jpg','旧47頁候補／海側・無地',220),fig('coast-front-new-clay.jpg','新候補／同じ海側・無地',220),fig('coast-front-history47-textured.jpg','旧47頁候補／材あり',220),fig('coast-front-new-textured.jpg','新候補／材あり',220)])+
 note('陸の背後から隠れる厚い側面を別の同条件カメラで確認。上・中・下の岩端を同幅の板にせず、割れた母岩と離れた岩塊を区別する。波・潮汐の運動は未制作。'),
 'coast-front','01-G09',ref(2)+' / '+ref(8))

add('火山：古い固体面・割れ・灰の低所',site('volcano','火山')+
 note('3つの形の異なる古い固定ローブ、開いた冷却割れ、粗い裾、間に灰が残る低所を組む。黒い材を別立地へ貼るだけにしない。流動・発光・熱・冷却過程は06へ渡す。'),
 'volcano','01-G10',link('models/volcano-v2-design.json')+' / '+ref(9))

def vector_m(values):
 return '('+', '.join(f'{float(value):.3f}' for value in values)+') m'

for site_id,title,judgment in [('estuary','河口','01-G08'),('coast','砂浜・岩礁','01-G09'),('volcano','火山の固定地盤','01-G10')]:
 detail=site_details['sites'][site_id]
 cam=detail['camera'];section=detail['section_and_plan']
 add(title+'：同じ立点から通常目線と足元を見る',
  grid([fig(f'site-detail-{site_id}-eye-old.jpg','旧47頁候補／通常目線',208),
        fig(f'site-detail-{site_id}-eye-new.jpg','今回の候補／同じ通常目線',208),
        fig(f'site-detail-{site_id}-foot-old.jpg','旧47頁候補／足元',208),
        fig(f'site-detail-{site_id}-foot-new.jpg','今回の候補／同じ足元',208)])+
  note(esc(detail['question'])+' 同じ眼と注視点を旧新で共有。これは保存原本の設計レンダーであり、歩行・衝突・上陸の実機映像ではない。'),
  site_id+'-eye-foot',judgment+' / D01-A04',link('site-detail-manifest.json'))
 add(title+'：同じ切断平面とカメラ条件',
  img(section['image'],'上：同じZの実断面。下：旧候補と保存R1の平面（R2も同形）。縦横は同じm尺度。形状不変のため同じ断面を継承。',345)+
  table(['同条件の項目','記録値（表示のみ小数3桁）'],[
   ['共通の眼座標 X/Y/Z',vector_m(cam['eye_m'])+'／水平FOV '+str(cam['horizontal_fov_degrees'])+'°／1600×900 px'],
   ['注視点 X/Y/Z','通常 '+vector_m(cam['normal_target_m'])+'／足元 '+vector_m(cam['foot_target_m'])],
   ['地面から眼まで','旧 '+f"{cam['old_eye_clearance_m']:.3f}"+' m／新 '+f"{cam['new_eye_clearance_m']:.3f}"+' m。眼を共通固定したため差がある。'],
   ['平面と切断位置','X=0–112 m、Z=0–128 m／断面Z='+f"{section['plane_z_m']:.3f}"+' m。表面の標本間隔1 m。']],'dense')+
  note('光・画角・解像度は同一。数値の完全精度、元原本SHAと図版SHAはリンク先に保存。固定水面は位置の参照で、火山には水面を置かない。実際の立位支持・足浮きは未検証。'),
  site_id+'-section-camera',judgment+' / D01-A01 / D01-A04',link('site-detail-manifest.json')+' / '+link('models/'+site_id+'-r2.bbmodel'))

def fmtvec(values):
 return ' / '.join(f'{float(x):.3f}' for x in values)

def add_uv_evidence(report):
 for site_id,title in [('futaiwa','双岩沢'),('estuary','河口'),('coast','砂浜・岩礁'),('volcano','火山の固定地盤')]:
  row=report['models'][site_id]
  density=row['density'];before=row['before'];after=row['after']
  overview_meta=uv_render['images'][f'uv-{site_id}-overview-after.jpg']
  if row.get('all_fields_except_face_uv_unchanged') is not True:
   raise ValueError('Non-UV fields changed in '+site_id)
  add(title+'｜UV修正前後の全景',
   grid([fig(f'uv-{site_id}-overview-before.jpg','修正前：0dd5b28の保存原本 R1',330),
         fig(f'uv-{site_id}-overview-after.jpg','修正後：同じ形状・材・光・カメラの R2',330)])+
   table(['固定したカメラ・光','値'],[['眼 X/Y/Z m → 注視点 m',fmtvec(overview_meta['eye_m'])+' → '+fmtvec(overview_meta['target_m'])],['水平画角・解像度・光',str(overview_meta['horizontal_fov_degrees'])+'° / 1600×900 / 光(-0.31,0.79,-0.41)、環境0.59・指向0.46']])+
   note('変えたものは面UVの座標。頂点、面のつながり、材ID、埋込画像、道と支持面の形は一致。C/Jの元原本・配置は維持。手前から背景まで修正版から描画。')+
   p('5°は保存済み診断の対象選別、0.05 pxは不連続の検出しきい値。採用の許容値ではない。厳密16 px/mは未合格。形・材の見え方の採否も未判定。見本は保存原本のオフライン描画で、Minecraft実画面ではない。'),
   f'uv-{site_id}-overview','D01-A01 / D01-A05 / D01-W03',link(f'models/{site_id}-r1.bbmodel')+' → '+link(f'models/{site_id}-r2.bbmodel'))
  add(title+'｜UV修正前後の足元',
   grid([fig(f'uv-{site_id}-foot-before.jpg','修正前：固定した足元視点',285),
         fig(f'uv-{site_id}-foot-after.jpg','修正後：位置・画角・光を固定',285)])+
   table(['測定・条件','R1 → R2 / 結果'],[
    ['UV以外の全フィールド','完全一致。頂点・面・材・道と支持面の形を保持。'],
    ['診断対象5°以下・検出0.05 px超',f"{before['angle_le_5']['seams_over_0_05px']:,} → {after['angle_le_5']['seams_over_0_05px']:,} / 対象 {after['angle_le_5']['shared_edges']:,} 辺"],
    ['10° / 15° / 30°以下の残る不連続', ' / '.join(f"{after[f'angle_le_{angle}']['seams_over_0_05px']:,}" for angle in (10,15,30))+' 辺（累積範囲。5°を超える折れに残る）'],
    ['R2の実面密度・最大偏差',f"{density['min_px_per_m']:.5f}–{density['max_px_per_m']:.5f} px/m / {density['max_abs_deviation_percent']:.5f}%"],
    ['密度偏差の95%点 / 厳密16 px/m',f"{density['p95_abs_deviation_percent']:.5f}% / 未合格。新しい許容値は設定しない。"]],'dense')+
   note('同材面の模様の向き・粒度と、材境界・折れを分けて見る。5° / 0.05 pxは既存診断の選別・検出しきい値で、採用許容値ではない。足浮き・ちらつき・Blockbenchエディタ・実機は未確認。','warn'),
   f'uv-{site_id}-foot','D01-A05 / D01-W03',link('uv-render-manifest.json')+' / '+link('uv-continuity-check.json'))
  add(title+'｜同じ位置の断面と検査結果',
   fig(f'uv-{site_id}-section.png','保存原図。横X・縦Yはm・同縮尺。R1実線とR2破線は一致（頂点差0 m）。',510)+
   p('密度・診断数は '+page_refs(f'uv-{site_id}-foot')+'。厳密16 px/m・Blockbenchエディタ・実機は未完。図は実機の衝突・歩行合格を示さない。'),
   f'uv-{site_id}-section','D01-A01 / D01-A05 / D01-R03',link('uv-render-manifest.json')+' / '+link('uv-continuity-check.json')+' / '+link('uv-repair.md'))

add_uv_evidence(uv_report)

add('素材の所在：4つの置き場所を同時に数える',
 grid([fig('cycle-soil_dry-collected.png','保存原本の数量見本。容器は所在を示す記号で、容器体積＝所持量ではない。',300),table(['状態','原地盤','残置','所持','埋戻'],[['掘る前','100%','0','0','0'],['掘った直後','50%','50%','0','0'],['回収後','50%','12.5%','37.5%','0'],['埋戻し後','50%','12.5%','12.5%','25%'],['再入場（期待）','50%','12.5%','12.5%','25%']])])+ 
 p('<b>提案する記録単位：乾燥固形分の整数mg。</b> 素材ID・由来層/ロットID・量・排他的な所在を記録する。水分は別。見かけ体積は密度と締固め状態から派生し、量そのものにしない。')+
 note('元量を作るときだけ一度丸め、分割・移動では整数を保存する。変換に端数が出る場合は由来ロットの残余として持つ。回収と埋戻しを同時加算しない。精度・密度・操作粒度は候補で未採用。'),
 'ledger','D01-M01 / D01-MT01',link('material-cycle.md')+' / '+link('material-cycle.json'))

for mid,title in [('soil_dry','乾いた土'),('sand','砂'),('gravel','礫'),('stone','硬い岩')]:
 m=next(m for m in ledger['materials']if m['material_id']==mid)
 states=m['states']
 panels=[fig('cycle-'+mid+'-'+st['state_id']+'.png',str(k+1)+'. '+st['label_ja'],155) for k,st in enumerate(states)]
 rows=[]
 for label,key in [('原地盤 kg','original_ground'),('残置 kg','loose_in_world'),('所持 kg','inventory'),('埋戻し kg','backfilled_ground')]:
  rows.append([label]+[f"{st['balances_kg'][key]:g}" for st in states])
 rows.append(['合計 kg']+[f"{int(st['sum_mg'])/1000000:g}" for st in states])
 for label,key in [('残置体積 m³','loose_pile_volume_m3'),('埋戻し体積 m³','backfill_volume_m3'),('戻し厚 m','backfill_thickness_m')]:
  rows.append([label]+[f"{st[key]:.4f}" for st in states])
 add(title+'：掘る前から再入場まで',
  grid(panels,5)+table(['所在・量']+[str(k+1)+'. '+st['label_ja'] for k,st in enumerate(states)],rows)+
  note('全5原本・元画像・数量JSONは保存点から変更なし。数値は表示丸め、収支は元の整数mgで照合。5番目は保存・復帰後に一致すべき期待状態。実保存の結果ではない。'+(' 硬い母岩を砕いた後は礫として戻し、母岩・鉱脈を自動復元しない。' if mid=='stone' else ' 体積が変わっても素材の総量は増やさない。')),
  'cycle-'+mid,'D01-MT01〜03 / D01-A08',link('material-cycle.json'))

add('掘った断面：材によって何を変えるか',
 p('上：保存BB原本をZ=0.50 mで切った4材の数量断面。下：自然な側崩れが起きた場合の追加移動を示す模式図。')+
 fig('material-section-upper.png','実原本の断面と、材ごとに変える形・支持。',250)+
 fig('material-section-lower.png','崩れた分は原地盤から残置へ移す。模式図の角度は採用した安定角ではない。',250),
 'material-sections','D01-MT03 / D01-MT09',ref(11)+' / '+link('material-cycle.md'))

add('見た目・衝突・支持・所在を、同じ変更にする',
 fig('revision-contract.png','設計契約：1つの操作IDで地表と量の所在を確定。実装済みの画面ではない。',430)+
 table(['成立前','成立後'],[['対象revision・量・権限・重なり・行き先を確認。失敗時は全て維持。','表示面／衝突面／支持面／量の所在が同じrevisionで見える。'],['掘削中の入力重複・通信再送で量を加算しない。','同じ操作IDの再送には同じ結果を返す。']]),
 'revision','D01-MT05〜07',link('material-cycle.md'))

add('保存と復帰：穴だけ・所持だけを先に戻さない',
 grid([fig('cycle-soil_dry-backfilled.png','埋戻し直後の設計原本',280),fig('cycle-soil_dry-reentered.png','再入場で一致すべき期待原本',280)])+
 table(['30へ渡す記録','受入条件'],[['地表revision、素材ID/由来、4つの所在、操作ID、残余','保存・復帰後に穴、残置、所持、埋戻し面、支持面が同じ確定状態。'],['確定前に中断','全て旧状態。半分だけ掘れたり素材だけ回収済みにならない。'],['確定後に中断・同時操作','一度だけ反映。二人が同じ分を回収しない。旧revisionの要求は再照会へ。']])+
 note('設計原本の5番目と4番目の幾何は同一。これは保存機能を試した証拠ではない。保存形式・同期実装は30の担当。'),
 'reentry','D01-MT06〜07',link('acceptance.md'))

add('個別の受入：足浮き・隙間・ちらつき・歩行',
 grid([fig('futaiwa-foot-new-textured.jpg','支持の境目を近接で観察',210),fig('futaiwa-J-new-textured.jpg','採用根元と地盤の接触を確認',210)])+
 table(['判定項目','同条件で切り分ける手順','現在の状態'],[['足浮き','同じ支持四角と足裏高を記録。モデル・衝突・姿勢を順に照合。','数値照合済／実機未測定'],['隙間','無地・断面・下側・通常目線を同じ原本で確認。','設計断面あり／ゲーム描画未確認'],['ちらつき','同じ位置で静止→微移動、材/被覆を1つずつ外す。','重複面検査あり／実機未確認'],['歩行違和感','同じ75.694 m経路、往復・停止・段差・ジャンプ・再入場。','新候補の実機は未実施']])+
 note('設計レンダーは固定画像。時間方向のちらつきや操作感を画像だけで合格にしない。'),
 'acceptance','D01-W01〜05',link('acceptance.md'))

add('FPS：同じ立点で 正面→足元→正面',
 grid([fig('fps-front-a.jpg','①正面／設計視点の基準',225),fig('fps-foot.jpg','②同じ立点で足元へ',225),fig('fps-front-b.jpg','③正面へ戻す',225)],3)+
 table(['固定する条件','計測と切り分け'],[['経路・座標・画角・時刻・天候・描画距離・画面解像度・ハード','60秒以上暖機。正面①→足元85°→正面②を各15秒、切替後2秒を除外して5組。p50/p95/p99/最大msと停止frameを記録。'],['原因を決めつけない','選択枠と生の照準判定/ヒット記録再生を独立比較。材・透過・影・形を1つずつ切替し、毎回通常へ戻す。'],['安定120 FPSは目標','通常設定でp95≤8.33 msが絶対目標。飛行4 m/3秒×5通過と通常歩行は静止と別集計。未測定欄へ仮の実測値を入れない。']])+
 note('上の3枚は受入視点を指定する設計レンダーで、性能測定結果ではない。現状：全項目未測定。原因未特定。','warn'),
 'fps','D01-P01',link('acceptance.md')+' / '+link('scene.json'))

for start,end in [(0,7),(7,14),(14,20),(20,26),(26,31)]:
 rows=[]
 for x in impact['design_phases'][start:end]:
  state='01を本冊で更新' if x['phase']=='01' else ('従来変更の影響なし' if x['impact_class']=='変更の影響なし' else '従来変更の反映待ち')
  rows.append([x['phase']+' '+x['name'],x['impact_class'],x['reason'],state])
 body=table(['現行フェーズ','従来の地形改訂','理由・受渡範囲','状態'],rows,'impact')
 body+=note('今回のR1→R2はUVだけを変更。地形・支持・素材循環の追加変更はない。旧冊にR1画像の再利用が確認されないため、今回のUV差分で差し替える刊行物は01。従来の地形改訂による後続冊の更新待ちは継承。')
 add(f'全フェーズの影響：設計{start+1:02d}–{end:02d}',body,'impact-'+str(start+1),sources=link('phase-impact.md')+' / '+link('phase-impact.json'))
add('全フェーズの影響：実装01–05',
 table(['実装順','従来の地形改訂から渡す条件','今回のUV差分'],
  [[x['phase']+' '+x['name'],x['required_action'],'地形・支持は不変。実装開始なし。']for x in impact['implementation_phases']])+ 
 note('受入条件の反映待ちと、MODを実装した状態は別。Codex起動・MOD実装・設計02への着手は行っていない。')+
 p('設計31行・実装5行の照合結果、旧資料の正本と確認した範囲は '+link('phase-impact.json')+'。'),
 'implementation-impact',sources=link('phase-impact.md'))

add('他冊の背景も、更新対象として残す',
 fig('publication-backgrounds.png','旧PDFの実ページから抽出した縮小見本。新候補を反映した画像ではない。',285)+
 table(['共有する背景','同一画像を確認した旧ページ','状態'],[['河岸／砂浜／岩岸','再編D02 p.1・4／owner d01 p.45–47、d02 p.98–99・104、d03 p.10','更新待ち'],['晴天と前線','再編D02 p.5／owner d02 p.103・105、d25 p.5','更新待ち'],['火山の古い固定面','再編D05-V p.1・3／owner d05-v p.1・10・14、d05 p.3','更新待ち']])+
 note('旧39冊441頁を開き直し、SHA・頁数・本文を照合。回収R1画像31点の完全一致転載は0。今回のUVによるPDF差替えは01。以前の全景再設計による後続26行の更新待ちは維持。全441頁の再目視・動画全フレーム確認は未実施。'),
 'publication','出版受入',link('publication-audit.md'))

for start,end in [(0,6),(6,len(refs))]:
 add('出典索引：'+str(start+1)+'–'+str(end),
  table(['資料・作者とリンク','該当箇所／自作への反映','確認範囲'],[[ref(i+1)+('<br><a href="'+esc(r['support_url'])+'">写真の直接出典：ESI Shoreline Types</a>' if r['id']=='REF-07' else ''),esc(r['locator'])+'<br>'+esc(r['application']),esc(r['verification'])]for i,r in enumerate(refs) if start<=i<end],'refs')+
  note('作者作品と実物写真を区別。作者原本・動画・寸法を未確認の資料から、確認済みの事実を作らない。'),
  'sources-'+str(start+1),sources=link('references/references.json')+' / '+link('reference-application.md'))

add('編集原本と、再開できる入口',
 table(['ファイル','内容'],[
 [link('README.md'),'今回の原本・仕様・図・採否・未確認事項の入口'],
 [link('models/futaiwa-r2.bbmodel'),'双岩沢／テクスチャ埋込・世界座標原点付き'],
 [link('models/estuary-r2.bbmodel')+'<br>'+link('models/coast-r2.bbmodel')+'<br>'+link('models/volcano-r2.bbmodel'),'河口・砂浜/岩礁・古い火山固定面'],
 [link('models/boundary-r1.bbmodel'),'厚い岩端・土の受け口・踏圧の3区画'],
 [link('model-manifest.json')+' / '+link('material-cycle.json'),'地形R1/R2、境界見本、素材4×5状態の編集原本へ接続'],
 [link('tools/repair_uv_continuity.py')+' / '+link('tools/render_uv_review.py')+' / '+link('scene.json'),'保存R1からのUV修正・固定カメラ・レンダーの再現。原本の再生成は不要。'],
 [link('materials/provenance.json')+' / '+link('references/references.json'),'原寸材・出典・取得状態・SHA']])+
 note('前回のBlockbench Web確認は「Error creating WebGL context」で停止。今回はエディタ確認を実施していない。BBMODELの読戻し・材の埋込PNG・UV・メッシュの設計レンダーを確認したが、エディタ画面での最終確認は未完了。','warn'),
 'files',sources='原本リンクは、表紙に記載したソース保存コミットへ固定。')

add('検証の結果と、未確認を分ける',
 table(['確認項目','今回できた確認','残る確認'],[
 ['元の採用仕様','route/basin/C/Jの出典と数値を照合。元ファイル無変更。','今後の実装変更でも同じ原本を守る。'],
 ['支持面','305点の旧新厳密支持・32×256近似支持が一致。','ゲーム衝突・姿勢・足裏接触。'],
 ['原本形式・UV','R1の保存検査に加え、R2のUV以外が全一致。連続性・密度は今回のUV表で照合。','厳密16 px/mは実測差があり未合格。Blockbench GUI・作風の採否は別途。'],
 ['4材×5状態','整数mgの総量・移動12件・体積と戻し厚・期待再入場幾何を照合。','保存/ロード・通信・同時操作の実行。'],
 ['全景の形状','無地/材あり/通常目線/足元/断面で候補を提示。','広い面・段の反復・背景の造形を含め未判定。数値一致やUV修正だけで合格にしない。'],
 ['性能','経路・視点・切り分け・記録項目を定義。','FPSもフレーム時間も未測定。'],
 ['他フェーズ','設計31＋実装5を監査。旧背景を実ページで特定。','関連冊の原本・図・PDFを新版へ更新。']])+ 
 p('独立検証の詳細は '+link('model-validation.json')+'（R1原本の検査）、R2差分は '+link('revision-validation.json')+'、数量は '+link('references/cycle-build-checks.json')+'。ファイルSHAと検査対象版を残し、R1の測定をR2の新測定と呼ばず、形状不変の差分証拠を接続する。')+
 note('全体更新済み・実機済み・採用済みという状態にはしていない。01の候補資料を一まとまりでレビューできる保存点。','warn'),
 'verification')

add('採否票：このページ範囲で判断する',
 table(['判断する対象','見るページ','採否／記録'],[
 ['01-G01〜03 全景・岩棚・割れ・裾',page_refs('overview-clay..eye-textured','terrain-sections..shelf-detail'),'未判定 □採用 □条件付き □差戻し'],
 ['01-G04/05・D01-A05 境界・材の粒度',page_refs('style-guide','reference-cozy','native-materials','foot-comparison','boundary','uv-futaiwa-overview..uv-volcano-section'),'未判定。厳密16 px/mは未合格。'],
 ['01-G06/07 道・作業面・C/J',page_refs('legacy','foot-comparison..cj-preservation'),'既決の継承を照合。新候補の実機は別途。'],
 ['01-G08 河口',page_refs('reference-sites','estuary','estuary-eye-foot..estuary-section-camera','uv-estuary-overview..uv-estuary-section'),'未判定 □採用 □条件付き □差戻し'],
 ['01-G09 海岸',page_refs('reference-sites','coast..coast-front','coast-eye-foot..coast-section-camera','uv-coast-overview..uv-coast-section'),'未判定 □採用 □条件付き □差戻し'],
 ['01-G10 火山の固定面',page_refs('reference-sites','volcano','volcano-eye-foot..volcano-section-camera','uv-volcano-overview..uv-volcano-section'),'未判定 □採用 □条件付き □差戻し'],
 ['01-G11・D01-MT01〜03 素材の量と見た目',page_refs('ledger..material-sections'),'mg単位・密度・形・戻し厚は候補。'],
 ['D01-MT05〜09 同じ変更・保存・受渡',page_refs('revision..reentry','impact-1..implementation-impact'),'05/20/21/30へ渡す。担当先を01で実装しない。'],
 ['D01-W01〜05 / D01-P01 足元・操作・性能',page_refs('acceptance..fps','verification'),'実機未実施。安定120 FPSは目標。'],
 ['出版 全フェーズの一貫性',page_refs('impact-1..files'),'01候補を刊行。後続の図・PDFは更新待ち。']])+ 
 note('決定を書いたら、詳細仕様・編集原本・図・PDF・影響表・進捗を同じ版で更新する。冊子の文章だけを変え、図や背景を旧版のまま最新扱いにしない。'),
 'decisions','採否はユーザーが確定する',link('review-decisions.md'))

canonical={
 'reading-map':'01-G01〜G12 / D01-MT01〜MT09',
 'style-guide':'01-G12 / D01-A05', 'reference-cozy':'01-G04/05',
 'reference-arctic':'01-G03 / 01-G09','reference-sites':'01-G08〜G10',
 'native-materials':'D01-A05', 'overview-textured':'01-G01 / D01-A05',
 'eye-textured':'01-G02 / D01-A05', 'foot-comparison':'01-G06 / D01-W01〜04',
 'dry-workpoint':'01-G06 / D01-R05','support-profile':'01-G06 / D01-R03',
 'cj-preservation':'01-G07 / D01-R07〜08','boundary':'01-G04/05 / D01-A06',
 'estuary':'01-G08','coast':'01-G09','coast-front':'01-G09','volcano':'01-G10',
 'ledger':'D01-M01 / D01-MT01','material-sections':'D01-MT03 / D01-MT09',
 'revision':'D01-MT05〜07','reentry':'D01-MT06〜07','acceptance':'D01-W01〜05','fps':'D01-P01',
 'uv-continuity':'D01-A05 / D01-W03'
}
for item in pages:
 if item['key'] in canonical:item['judgment']=canonical[item['key']]
 if item['key'].startswith('cycle-'):item['judgment']='D01-MT01〜03 / D01-A08'

EXPECTED_PAGES=len(pages)
assert EXPECTED_PAGES==64,EXPECTED_PAGES
page_numbers={item['key']:item['page'] for item in pages}
if len(page_numbers)!=len(pages):raise ValueError('Duplicate page key')
def resolve_page_refs(match):
 output=[]
 for group in match.group(1).split('|'):
  keys=group.split('..')
  if len(keys)>2 or any(key not in page_numbers for key in keys):
   raise ValueError('Unknown page reference: '+group)
  numbers=[page_numbers[key] for key in keys]
  if len(numbers)==2 and numbers[0]>numbers[1]:
   raise ValueError('Reversed page range: '+group)
  output.append('–'.join(str(number) for number in numbers))
 return 'p.'+'、'.join(output)
for item in pages:
 item['body']=re.sub(r'\{\{pages:([^}]+)\}\}',resolve_page_refs,item['body'])
 if '{{pages:' in item['body']:raise ValueError('Unresolved page reference: '+item['key'])
for page in pages:
 page['images']=re.findall(r'<img[^>]+src="([^"]+)"',page['body'])
 page['image_evidence']=[image_evidence[path] for path in page['images']]
css='''
@page { size:A4 landscape; margin:0; }
*{box-sizing:border-box} body{margin:0;font-family:"Noto Sans CJK JP",sans-serif;color:#223b43;background:#e5eceb;font-size:14px;line-height:1.5}
.page{width:297mm;height:210mm;padding:11mm 14mm 12mm;background:#fbfcf9;page-break-after:always;position:relative;overflow:hidden}
.page:last-child{page-break-after:auto} .running{display:flex;justify-content:space-between;font-size:10px;color:#57716f;border-bottom:1px solid #b8ceca;padding-bottom:5px;margin-bottom:10px}
h1{font-size:29px;font-weight:700;line-height:1.25;margin:7px 0 15px;letter-spacing:.02em} .kicker{font-size:14px;letter-spacing:.1em;color:#377c72;margin-bottom:8px}
p{margin:9px 0} b{color:#173b40} a{color:#126b68;text-decoration:none;overflow-wrap:anywhere} figure{margin:0 0 8px;background:#eef2ef;border:1px solid #d7e0dc;padding:5px;break-inside:avoid}
figure img{width:100%;object-fit:contain;display:block} figcaption{font-size:11px;color:#4d6567;padding:5px 4px;line-height:1.4}
.grid{display:grid;gap:11px;align-items:start}.cols2{grid-template-columns:1fr 1fr}.cols3{grid-template-columns:1fr 1fr 1fr}.cols5{grid-template-columns:repeat(5,1fr)}.impact{font-size:12px;line-height:1.45}.impact td{padding:8px 7px}.impact td:first-child{width:16%}.impact td:nth-child(2){width:12%}.impact td:last-child{width:14%}
table{width:100%;border-collapse:collapse;margin:9px 0;font-size:13px;line-height:1.45;table-layout:auto} th{background:#244b50;color:white;font-weight:500;text-align:left;padding:6px 8px} td{border-bottom:1px solid #cddad5;padding:6px 8px;vertical-align:top} tr:nth-child(even){background:#f0f4ef} td:first-child{font-weight:500} .dense{font-size:11px;line-height:1.4}.dense td{padding:6px 7px}.tiny{font-size:10px}.tiny td{padding:4px 7px}.refs{font-size:12px;line-height:1.45}.refs td{padding:5px 6px}.refs td:first-child{width:24%}
.note,.warn{background:#e9f3ee;border-left:4px solid #3c8d7a;padding:9px 12px;font-size:12px;line-height:1.5;margin:10px 0}.warn{background:#fff2df;border-color:#bd8539}.card{padding:9px 12px;border-top:3px solid #368879;background:#eef3ef;font-size:13px}.card b{display:block;margin-bottom:3px}
.footer{position:absolute;bottom:6mm;left:14mm;right:14mm;display:flex;justify-content:space-between;gap:15px;font-size:9px;color:#58716e;border-top:1px solid #c8d7d0;padding-top:5px}.footer .sources{max-width:85%;max-height:28px;overflow:hidden}.footpage{white-space:nowrap;font-size:12px;font-weight:700}
@media print{body{background:white}}
'''
parts=['<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>LifeRP 設計01 P01-R2</title><style>'+css+'</style></head><body>']
for r in pages:
 parts.append('<section class="page" id="p'+str(r['page'])+'"><div class="running"><span>LifeRP｜設計01 地形・地表・歩行</span><span>'+VERSION+'　設計候補／実機未検証</span></div><h1>'+esc(r['title'])+'</h1>'+r['body']+'<div class="footer"><span class="sources">'+(r['sources'] or (r['judgment']+'｜設計レンダー・原本は本冊の版に対応'))+'</span><span class="footpage">'+str(r['page']).zfill(2)+' / '+str(EXPECTED_PAGES)+'</span></div></section>')
parts.append('</body></html>')
(OUT/'review.html').write_text('\n'.join(parts))
(OUT/'page-map.json').write_text(json.dumps({'version':VERSION,'source_commit':SOURCE,'pages':[{k:v for k,v in x.items()if k!='body'}for x in pages]},ensure_ascii=False,indent=2)+'\n')
print('review.html / '+str(EXPECTED_PAGES)+' explicit pages; source_commit='+SOURCE)
