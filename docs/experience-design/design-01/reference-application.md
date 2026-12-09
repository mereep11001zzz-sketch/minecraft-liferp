# 出典と実在原本の反映表｜P01-R2-20261210

出典は形・材・比較条件を考えるための資料。作者の作品や実物写真を自作のテクスチャへ取り込まない。以下の「反映」は原本に存在する形と規則に限定し、設計要求として残るものを区別する。作者原本・動画を未確認のまま制作工程を断定しない。

[調査記録](references/references.json) ／ [地形の詳細仕様](terrain-spec.md) ／ [編集原本](model-manifest.json) ／ [カメラと比較条件](scene.json)

## 保存済みR1→R2のUV修正と出典の対応

刊行再開点は [`9b9851a`](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/9b9851a1d64f3a247dfcacd42060a130520883f5)。R1基準点`0dd5b28`に保存された4立地の形は保持する。このページの露岩・岩棚・土だまり等の反映先は、回収したR1原本に既に存在する形である。今回作り直した形として扱わない。4立地のR2は保存済みの面UV修正版で、非UV項目の同一性と密度・継ぎ目の結果は [UV照合結果](uv-continuity-check.json)を継承する。5°・0.05 pxは保存済み測定の対象選択・検出しきい値で、採用許容値ではない。実面16px/mの厳密一致、Blockbenchエディタ確認、実機検証は未完のまま残す。

| 出典 | 今回確かめる項目 | 比較原本・判定の入口 |
|---|---|---|
| REF-01 公式Style Guide / UV Mapping | テクスチャ画素とモデルの単位の比率、伸び・つぶれ、面をまたぐ模様の連続性。位相がそろっても密度を別に検査する | `models/futaiwa-r1.bbmodel`〜`volcano-r1.bbmodel`と対応する`*-r2.bbmodel`。4立地の全景・足元・断面、測定結果と[頁索引](page-map.json) |
| REF-10 voxelatedの制作手順 | 単一面の正面だけで判断せず、同材の隣接面をまたいで反復を読む | 同じ視点・縮尺・光の修正前後。作者の図柄は採用せず、保存済みのMinecraft材のまま比較 |
| REF-02〜09・11の作品/実写真 | 既存R1に反映した岩層・崩れ裾・河口・砂礫・固定地盤の形を維持する | 下表のmesh名はR1/R2に共通。形状変更の提案・採用として再計上しない |

以下の外部本文・画像の確認範囲は、前回作業の2026-12-10 JSTの記録を継承する。前回は11件の参照本文を開き直し、回収済み14図版が[出典台帳](references/references.json)のSHA-256と全て一致することを記録した。今回の刊行作業で全11件を新たに閲覧したという意味ではない。REF-05の写真とREF-10の画像・作者編集原本は未取得/未確認のまま明記し、別の生成画像で埋めない。Blockbench公式ギャラリーへの掲載はMinecraft Style Guide適合の保証ではなく、作者作品のUVや制作工程は完成画像から断定しない。

## 出典ごとの対応

| ID・作者／出典 | 写真・作品の該当部分 | 使う考え方 | 実在する反映先 | 原本への反映と未確認 |
|---|---|---|---|---|
| REF-01 MasterianoX / Blockbench Wiki／[Minecraft Style Guide](https://blockbench.net/wiki/guides/minecraft-style-guide/) | Modeling: Element Count / Shape Depiction / UV Mapping / Mixels; Texturing: Shading / Block Textures。[guide-uv_ratio.png](references/guide-uv_ratio.png) / [guide-block_tiling.png](references/guide-block_tiling.png) / [guide-rotations.png](references/guide-rotations.png) | 形はモデル、細部は材。斜面の機械的な階段化を避け、UVの比率・粒度・反復を確認する。 | 全原本の実上面・側面、`boundary--rock-base`、`boundary--soil-in-cut-recess`、`materials/native16/` と `repeat256/`。双岩沢の材境は`build_futaiwa.build_bodies`が元三角面の中で分割する。 | 輪郭・厚み・割れを実形に、細粒を材に分け、原寸16px/mと反復シートを保持する。材境は元の支持平面の中で分割する。UV密度の数値、位相、3×3反復、全景の自然さは個別の確認項目。BBMODEL形式や面数だけでガイド適合としない。 |
| REF-02 Wacky / Lenni Määttänen／[Arctic explorer](https://wackyblocks.artstation.com/projects/r9oyq2) | 1920×810：右奥の崖 x1590–1919,y40–620、下端の岩棚。[arctic-explorer-official.png](references/arctic-explorer-official.png) | 上面と側壁、厚みのある張出しを大形で読む。 | `futaiwa--east-upper-buttress--stone`、`futaiwa--east-middle-projecting-bed--stone`、`futaiwa--east-lower-rock-toe--andesite`、独立した`futaiwa--east-middle-projecting-shelf`。海岸は`coast--upper-headland--top--stone`、`coast--middle-bedding-ledge--top--andesite`と各thickness群。 | 長い平行板棚を、異なる輪郭・向き・上端/裾を持つ露岩へ変更した。局所張出しはX77.25〜78/Z59〜61m、厚み0.50m・張出し0.75m。海岸も別輪郭の高/中/低の岩層を持つ。全景は高さ場主体で、裏面を持つ張出しは指定した局所meshの範囲。作者のbbmodel・裏面・UV・埋込動画フレームは未確認。自然さと支持は採否/実機確認待ち。 |
| REF-03 Shroomy & RedstoneMvv / Mark／[Cozy Cabin](https://blockbench.net/gallery/) | 1920×823：前景土と草 x240–980,y545–800；右岸岩 x1500–1919,y390–790。[cozy-cabin-official.png](references/cozy-cabin-official.png) | 通路の土が草側へ不均一に入り、硬い岩の輪郭とは異なる境界を持つ。 | `futaiwa--upper-pocket--dirt`、`futaiwa--middle-pocket--dirt`、`futaiwa--east-soil-receiving-hollow--dirt`、`futaiwa--retained-contact--dirt_path_top`。局所は`boundary--soil-shoulder`と`boundary--trampled-path`。 | 岩上の2ポケットと大きな受ける凹地を実形で分け、露岩端とは異なる場所に土を残す。双岩沢の材境はポリゴンで元面を分割。局所土肩と道端は既存画素から選ぶ別マスクで比較する。採用道とC/Jは不変。草の侵入・踏圧回復を実装したものではない。rock_soil_hardは埋込のみで面には未使用、硬い岩端は実形と無混合の材で比較する。 |
| REF-04 三好ジオパーク推進協議会／[大歩危小歩危・祖谷渓エリア](https://miyoshi-geopark.jp/area_tag/tag4/) | 「背斜構造と微褶曲・石英脈群」3枚組：北傾斜部/軸部/南傾斜部；「険しい渓谷」亀裂図。[oboke-photo.jpg](references/oboke-photo.jpg) / [oboke-fracture-diagram.png](references/oboke-fracture-diagram.png) | 岩層の主方向と交差する亀裂、崩落後の裾を区別する。写真中央は堂床、左右はWestWestとまんなか。 | [5露岩の位置と実在mesh](terrain-spec.md)の`east-crown-break`、`east-upper-buttress`、`east-middle-projecting-bed`、`east-lower-rock-toe`、`west-rock-nose`。4割れの線と切下げ、`upper-pocket` / `middle-pocket`のポリゴンを[形状入力](tools/build_futaiwa.py)へ保存。 | 5露岩、4本の物理的な割れ、2つの土凹部、下方の礫裾と5つの離れた塊へ反映。割れは露岩の頂点を下げ、暗い材の線だけでは示さない。岩種・層厚・実地形の厳密再現ではない。全景のポケットは表面の下げ量であり、地下土層量ではない。回収できる量は素材循環へ別接続する。 |
| REF-05 U.S. National Park Service, Yosemite／[Rockfall](https://www.nps.gov/yose/learn/nature/rockfall.htm) | What Is a Rockfall? / What Causes Rockfall?。画像未取得。本文による制作/地形規則の参照。 | 割れ目で母岩から離れた岩と、崖下の岩屑堆積を区別する。 | `futaiwa--east-toe-fragment-apron--gravel`、`futaiwa--detached-talus-1`〜`5`、`futaiwa--exposed-sides--stone`。海岸は`coast--cliff-toe-coarse-deposit--top--gravel`と`coast--fallen-block-01--top--andesite`等5か所。 | 母岩・粗細の裾・離れた大塊を区別し、双岩沢の5接地塊と海岸の形が異なる5か所の崩れ塊を比較する。海岸の塊は固定地表へ統合した形で、独立回収物・落下運動・破砕・数量保存の実装ではない。Yosemite写真は未取得のためREF-08の実写真を併用し、生成画像で埋めない。 |
| REF-06 U.S. National Park Service / Phil Reiker (diagram)／[Fluvial Features — Meandering Stream](https://www.nps.gov/articles/meandering-stream.htm) | Gates of the Arcticの河谷写真；point bar / cutbankの模式図。[meander-photo.jpg](references/meander-photo.jpg) / [meander-diagram.jpg](references/meander-diagram.jpg) | 外岸側の侵食縁と内岸側の堆積域を分けて読み取る。 | 双岩沢の谷/尾根制御点と保護された岸。河口は`estuary--main-channel--top--gravel`、`estuary--east-erosion-bank--top--dirt`、`estuary--inner-sand-tongue--top--sand`、`estuary--upper-gravel-pointbar--top--gravel`。 | 谷の左右を異なる形とし、河口は広がる主水路の侵食岸と砂/礫が残る側を別の形・材にした。双岩沢の採用水際は維持。流速・流量・侵食時間は01で確定しない。Y60mの静水比較は動く水の証拠ではなく、水位との関係は02へ同じ地盤版を渡す。 |
| REF-07 NOAA National Ocean Service; photo: Research Planning, Inc.／[Estuarine Habitats / ESI Shoreline Types](https://oceanservice.noaa.gov/education/tutorial_estuaries/est06_habitats.html) | Estuarine Habitats: Salt Marshes；ESI 9 Sheltered Tidal Flatsの写真。[estuary-tidal-flats.jpg](references/estuary-tidal-flats.jpg) | 枝分かれする低い流路と広い細粒地、島状の植生域が共存する。 | `estuary--west-mud-shelf--top--mud`、`estuary--tributary--top--mud`、`estuary--inner_creek--top--mud`、`estuary--inner-sand-tongue--top--sand`。主流路/2支流の制御点と低地ポリゴンは[河口入力](models/estuary-v2-design.json)。 | 低い泥棚へ主水路・2支流が切り込む構成を作り、砂舌・礫舌・乾いた肩を異なる輪郭と高さで組む。写真の分流網・植生島を全て再現したとは扱わない。撮影地・植生種・潮位/泥の運搬/成長をこの画像から確定しない。 |
| REF-08 U.S. National Park Service／[Coastal Processes — Sediment Transport and Deposition](https://www.nps.gov/articles/coastal-processes-sediment-transport-and-deposition.htm) | Point Reyes, Arch Rock：中央崖の硬い上端/大きい側面、下方の岩塊、左下の砂のたまり。[coast-rockfall.jpg](references/coast-rockfall.jpg) | 硬い崖・崩落塊の裾・低い砂浜が一つの景色で区別できる。 | `coast--bay-beach--top--sand`、`coast--upper-headland--top--stone`、`coast--middle-bedding-ledge--top--andesite`、`coast--lower-wave-platform--top--stone`、`coast--headland-open-joint--top--stone`、各thickness群と崩れ裾。 | 湾入する緩砂浜、高/中/低の硬い岩層、対岸の岩端、2割れ、崩れ裾、土の凹部と内陸の肩/低所を112×128mの実座標で組み直す。固定地表と露出側面の比較であり、独立した張出し下面や運べる転石の完成ではない。岩端のセル刻みや層の自然さは最終図で採否を判断する。 |
| REF-09 U.S. National Park Service; photograph: USGS／[Lava Flow Forms](https://www.nps.gov/articles/000/lava-flow-forms.htm) | vhp_img4413：右手前の古いpāhoehoe地盤、中央奥の粗い‘a‘āの外形。[lava-old-ground.jpg](references/lava-old-ground.jpg) | 古い連続地盤の面と割れ、粗い岩塊状の表面の差。 | `volcano--west-old-lobe--top--basalt_top`、`volcano--east-old-lobe--top--basalt_top`、`volcano--low-terminal-lobe--top--basalt_top`、`volcano--west-cooling-rift--top--basalt_side`、`volcano--central-ash-hollow--top--tuff`、`volcano--west-rubble-toe--top--gravel`等。 | 異なる輪郭の西/東/低い末端の3古いローブ、5割れ、2灰凹地、岩屑裾と6つの粗い形へ反映。活動中の溶岩・冷却・発光・熱・安全性を01で制作済みにしない。tuffは既存材による比較であり、灰の物性を確定したものではない。 |
| REF-10 voxelated／[How to make seamless textures](https://blockbenchworkshop.com/tutorial/voxelated/how-to-make-seamless-textures) | Getting started: 複数面を並べ、材の端をまたいで検査する工程。画像未取得。本文による制作/地形規則の参照。 | 作者の手順本文の再確認と画像取得不可は、前回作業から継承した記録。今回の刊行作業でも掲載画像の直接取得と作者bbmodel読込は行っていない。 | `materials/native16/`、`repeat256/`、保存BBMODELの面UV、[原寸/反復比較](figures/material-native-board.png)。 | 原寸・反復・斜視で境界材と各面のUVを確認する工程へ反映。作者モデルの取得/Blockbench読込は未確認。作者の図柄やモデルを自作へ取り込まず、掲載の解像度だけで16px/m適合を断定しない。 |
| REF-11 NOAA OR&R; photographs: Research Planning, Inc.／[ESI Shoreline Types — Fine-grained Sand Beaches / Gravel Beaches](https://response.restoration.noaa.gov/esi-shoreline-types) | ESI 3 Fine-grained Sand Beaches；ESI 6a Gravel Beaches。[fine-sand.jpg](references/fine-sand.jpg) / [gravel-beach.jpg](references/gravel-beach.jpg) | 細砂の連続面と足跡、礫浜の大きい石と石の間の空隙は形状の見え方が異なる。 | [素材循環](material-cycle.md)の土/砂/礫/石の断面規則。海岸は`coast--bay-beach--top--sand`と`coast--cliff-toe-coarse-deposit--top--gravel`。[砂礫の側崩れと数量移動](figures/material-sections.png)は別の模式図。 | 細粒は材、輪郭・支持・回収単位に関わる大塊は形で扱う。砂礫の側崩れは原地盤から残置への追加移動として量を保つ。写真から密度・正確な粒径・安息角を確定しない。5状態の数量試験柱と自然な側崩れの模式断面は別の証拠である。 |

## 自作を比較する図

下表のリンクは保存した原本からの設計レンダー・断面図。原資料の見た目をそのまま再現したという判定ではない。原寸材は元のMinecraft材と並べて読み、形は先に無地で確認する。本文中のmesh名で材名を`/`で並べた箇所は、同じ接頭辞を持つ各meshの略記である。

| 出典 | 自作の形を読む図 | 材・量・接地を読む図 |
|---|---|---|
| REF-01 Style Guide | [境界の無地](figures/boundary-clay.jpg)・[地形全景の無地](figures/futaiwa-overview-new-clay.jpg) | [原寸材比較](figures/material-native-board.png)・[境界の材あり](figures/boundary-textured.jpg) |
| REF-02 Arctic explorer | [棚寄りの無地](figures/futaiwa-ledge-detail-new-clay.jpg)・[張出し断面](figures/contact-sections.png) | [棚寄りの材あり](figures/futaiwa-ledge-detail-new-textured.jpg) |
| REF-03 Cozy Cabin | [境界の無地](figures/boundary-clay.jpg)・[採用道の足元](figures/futaiwa-foot-new-clay.jpg) | [3種の境界](figures/boundary-textured.jpg)・[足元の材](figures/futaiwa-foot-new-textured.jpg) |
| REF-04 大歩危 | [通常目線・岩層](figures/futaiwa-eye-new-clay.jpg)・[地形断面](figures/terrain-sections.png) | [通常目線の材](figures/futaiwa-eye-new-textured.jpg) |
| REF-05 Rockfall | [棚と5個の離れた岩塊](figures/futaiwa-eye-new-clay.jpg) | [母岩・裾・転石の材](figures/futaiwa-eye-new-textured.jpg)・[石の量と所在](figures/cycle-stone.png) |
| REF-06 Meandering Stream | [双岩沢の全景](figures/futaiwa-overview-new-clay.jpg)・[河口の無地](figures/estuary-new-clay.jpg) | [採用岸の立点](figures/futaiwa-bank-new-textured.jpg) |
| REF-07 Estuarine Habitats | [河口の無地](figures/estuary-new-clay.jpg)・[実断面](figures/site-section-estuary.png) | [泥・砂・地表の材](figures/estuary-new-textured.jpg)・[通常目線](figures/site-detail-estuary-eye-new.jpg) |
| REF-08 Coastal Processes | [海岸の無地](figures/coast-new-clay.jpg)・[海側の厚み](figures/coast-front-new-textured.jpg)・[実断面](figures/site-section-coast.png) | [砂浜・岩・礫の材](figures/coast-new-textured.jpg)・[足元](figures/site-detail-coast-foot-new.jpg) |
| REF-09 Lava Flow Forms | [火山固定地盤の無地](figures/volcano-new-clay.jpg)・[実断面](figures/site-section-volcano.png) | [固定面の材](figures/volcano-new-textured.jpg)・[通常目線](figures/site-detail-volcano-eye-new.jpg)・[足元](figures/site-detail-volcano-foot-new.jpg) |
| REF-10 Seamless Textures | [境界の無地](figures/boundary-clay.jpg) | [原寸材比較](figures/material-native-board.png)・[境界の斜視](figures/boundary-textured.jpg) |
| REF-11 Sand / Gravel | [材別の断面設計](figures/material-sections.png) | [砂の5状態](figures/cycle-sand.png)・[礫の5状態](figures/cycle-gravel.png) |

## 写真・作品の図版と確認範囲

図版の権利者は下記の出典名で示す。設計比較に必要な該当箇所を読むための参照画像で、LifeRPの配布用テクスチャではない。実物写真は現地団体・公的機関が掲載した写真。生成画像で代用していない。

### REF-01 Minecraft Style Guide

**作者・出典**：MasterianoX / Blockbench Wiki。[Minecraft Style Guide](https://blockbench.net/wiki/guides/minecraft-style-guide/)。

**確認範囲**：原文全節確認。自作の適合は個別判定であり、Blockbench形式だけでは証明しない。

![Minecraft Style Guide：Modeling: Element Count / Shape Depiction / UV Mapping / Mixels; Texturing: Shading / Block Textures](references/guide-uv_ratio.png)

![Minecraft Style Guide：Modeling: Element Count / Shape Depiction / UV Mapping / Mixels; Texturing: Shading / Block Textures](references/guide-block_tiling.png)

![Minecraft Style Guide：Modeling: Element Count / Shape Depiction / UV Mapping / Mixels; Texturing: Shading / Block Textures](references/guide-rotations.png)

Guide diagrams: MasterianoX / Blockbench Wiki

**自作で読む場所**：全原本の実上面・側面、`boundary--rock-base`、`boundary--soil-in-cut-recess`、`materials/native16/` と `repeat256/`。双岩沢の材境は`build_futaiwa.build_bodies`が元三角面の中で分割する。

**反映状況**：輪郭・厚み・割れを実形に、細粒を材に分け、原寸16px/mと反復シートを保持する。材境は元の支持平面の中で分割する。UV密度の数値、位相、3×3反復、全景の自然さは個別の確認項目。BBMODEL形式や面数だけでガイド適合としない。

### REF-02 Arctic explorer

**作者・出典**：Wacky / Lenni Määttänen。[Arctic explorer](https://wackyblocks.artstation.com/projects/r9oyq2)。

**確認範囲**：作者がBlockbench造形/テクスチャ・Blender照明/レンダーと明記。完成画像視認済み。公開bbmodel未確認、埋込動画フレーム未確認。

補助出典：[https://blockbench.net/gallery/](https://blockbench.net/gallery/)。

![Arctic explorer：1920×810：右奥の崖 x1590–1919,y40–620、下端の岩棚](references/arctic-explorer-official.png)

Artwork © Wacky / Lenni Määttänen. Official Blockbench gallery, splash 4.6.

**自作で読む場所**：`futaiwa--east-upper-buttress--stone`、`futaiwa--east-middle-projecting-bed--stone`、`futaiwa--east-lower-rock-toe--andesite`、独立した`futaiwa--east-middle-projecting-shelf`。海岸は`coast--upper-headland--top--stone`、`coast--middle-bedding-ledge--top--andesite`と各thickness群。

**反映状況**：長い平行板棚を、異なる輪郭・向き・上端/裾を持つ露岩へ変更した。局所張出しはX77.25〜78/Z59〜61m、厚み0.50m・張出し0.75m。海岸も別輪郭の高/中/低の岩層を持つ。全景は高さ場主体で、裏面を持つ張出しは指定した局所meshの範囲。作者のbbmodel・裏面・UV・埋込動画フレームは未確認。自然さと支持は採否/実機確認待ち。

### REF-03 Cozy Cabin

**作者・出典**：Shroomy & RedstoneMvv / Mark。[Cozy Cabin](https://blockbench.net/gallery/)。

**確認範囲**：公式の作品説明と完成画像を確認。作者原本・制作動画・裏面/UV未確認。作者Xページは取得不可。大きい滑面や夕景をMinecraft適合根拠にしない。

補助出典：[https://contests.blockbench.net/artists/696654394866794526](https://contests.blockbench.net/artists/696654394866794526)。

![Cozy Cabin：1920×823：前景土と草 x240–980,y545–800；右岸岩 x1500–1919,y390–790](references/cozy-cabin-official.png)

Artwork © Shroomy & RedstoneMvv / Mark. Official Blockbench gallery, splash 4.2.

**自作で読む場所**：`futaiwa--upper-pocket--dirt`、`futaiwa--middle-pocket--dirt`、`futaiwa--east-soil-receiving-hollow--dirt`、`futaiwa--retained-contact--dirt_path_top`。局所は`boundary--soil-shoulder`と`boundary--trampled-path`。

**反映状況**：岩上の2ポケットと大きな受ける凹地を実形で分け、露岩端とは異なる場所に土を残す。双岩沢の材境はポリゴンで元面を分割。局所土肩と道端は既存画素から選ぶ別マスクで比較する。採用道とC/Jは不変。草の侵入・踏圧回復を実装したものではない。rock_soil_hardは埋込のみで面には未使用、硬い岩端は実形と無混合の材で比較する。

### REF-04 大歩危小歩危・祖谷渓エリア

**作者・出典**：三好ジオパーク推進協議会。[大歩危小歩危・祖谷渓エリア](https://miyoshi-geopark.jp/area_tag/tag4/)。

**確認範囲**：公式写真を取得・目視済み。画像は実物であり、生成画像ではない。自作の岩種・層厚を実物の厳密な再現としない。

![大歩危小歩危・祖谷渓エリア：「背斜構造と微褶曲・石英脈群」3枚組：北傾斜部/軸部/南傾斜部；「険しい渓谷」亀裂図](references/oboke-photo.jpg)

![大歩危小歩危・祖谷渓エリア：「背斜構造と微褶曲・石英脈群」3枚組：北傾斜部/軸部/南傾斜部；「険しい渓谷」亀裂図](references/oboke-fracture-diagram.png)

写真・解説図：三好ジオパーク推進協議会（掲載ページより設計比較のため参照）

**自作で読む場所**：[5露岩の位置と実在mesh](terrain-spec.md)の`east-crown-break`、`east-upper-buttress`、`east-middle-projecting-bed`、`east-lower-rock-toe`、`west-rock-nose`。4割れの線と切下げ、`upper-pocket` / `middle-pocket`のポリゴンを[形状入力](tools/build_futaiwa.py)へ保存。

**反映状況**：5露岩、4本の物理的な割れ、2つの土凹部、下方の礫裾と5つの離れた塊へ反映。割れは露岩の頂点を下げ、暗い材の線だけでは示さない。岩種・層厚・実地形の厳密再現ではない。全景のポケットは表面の下げ量であり、地下土層量ではない。回収できる量は素材循環へ別接続する。

### REF-05 Rockfall

**作者・出典**：U.S. National Park Service, Yosemite。[Rockfall](https://www.nps.gov/yose/learn/nature/rockfall.htm)。

**確認範囲**：本文確認。Yosemite花崗岩の性質を双岩沢の全岩種へ一般化しない。図の対応はREF-08の海岸実写真を併用。

この資料の画像は未取得。ここに架空の写真や生成見本は挿入しない。

**自作で読む場所**：`futaiwa--east-toe-fragment-apron--gravel`、`futaiwa--detached-talus-1`〜`5`、`futaiwa--exposed-sides--stone`。海岸は`coast--cliff-toe-coarse-deposit--top--gravel`と`coast--fallen-block-01--top--andesite`等5か所。

**反映状況**：母岩・粗細の裾・離れた大塊を区別し、双岩沢の5接地塊と海岸の形が異なる5か所の崩れ塊を比較する。海岸の塊は固定地表へ統合した形で、独立回収物・落下運動・破砕・数量保存の実装ではない。Yosemite写真は未取得のためREF-08の実写真を併用し、生成画像で埋めない。

### REF-06 Fluvial Features — Meandering Stream

**作者・出典**：U.S. National Park Service / Phil Reiker (diagram)。[Fluvial Features — Meandering Stream](https://www.nps.gov/articles/meandering-stream.htm)。

**確認範囲**：実物空撮と模式図を取得・目視済み。写真の流速・勾配はゲーム値に換算しない。水面の動きは02へ引継ぐ。

![Fluvial Features — Meandering Stream：Gates of the Arcticの河谷写真；point bar / cutbankの模式図](references/meander-photo.jpg)

![Fluvial Features — Meandering Stream：Gates of the Arcticの河谷写真；point bar / cutbankの模式図](references/meander-diagram.jpg)

Photo: NPS. Diagram: Phil Reiker, NPS Geologic Resources Division.

**自作で読む場所**：双岩沢の谷/尾根制御点と保護された岸。河口は`estuary--main-channel--top--gravel`、`estuary--east-erosion-bank--top--dirt`、`estuary--inner-sand-tongue--top--sand`、`estuary--upper-gravel-pointbar--top--gravel`。

**反映状況**：谷の左右を異なる形とし、河口は広がる主水路の侵食岸と砂/礫が残る側を別の形・材にした。双岩沢の採用水際は維持。流速・流量・侵食時間は01で確定しない。Y60mの静水比較は動く水の証拠ではなく、水位との関係は02へ同じ地盤版を渡す。

### REF-07 Estuarine Habitats / ESI Shoreline Types

**作者・出典**：NOAA National Ocean Service; photo: Research Planning, Inc.。[Estuarine Habitats / ESI Shoreline Types](https://oceanservice.noaa.gov/education/tutorial_estuaries/est06_habitats.html)。

**確認範囲**：NOAA掲載写真を取得・目視。撮影地は掲載ページに記載なし。植生種・成長や潮汐動態の設計根拠へ拡張しない。

補助出典：[https://response.restoration.noaa.gov/esi-shoreline-types](https://response.restoration.noaa.gov/esi-shoreline-types)。

![Estuarine Habitats / ESI Shoreline Types：Estuarine Habitats: Salt Marshes；ESI 9 Sheltered Tidal Flatsの写真](references/estuary-tidal-flats.jpg)

Photo: Research Planning, Inc.; NOAA OR&R, ESI Shoreline Types, sheltered tidal flats.

**自作で読む場所**：`estuary--west-mud-shelf--top--mud`、`estuary--tributary--top--mud`、`estuary--inner_creek--top--mud`、`estuary--inner-sand-tongue--top--sand`。主流路/2支流の制御点と低地ポリゴンは[河口入力](models/estuary-v2-design.json)。

**反映状況**：低い泥棚へ主水路・2支流が切り込む構成を作り、砂舌・礫舌・乾いた肩を異なる輪郭と高さで組む。写真の分流網・植生島を全て再現したとは扱わない。撮影地・植生種・潮位/泥の運搬/成長をこの画像から確定しない。

### REF-08 Coastal Processes — Sediment Transport and Deposition

**作者・出典**：U.S. National Park Service。[Coastal Processes — Sediment Transport and Deposition](https://www.nps.gov/articles/coastal-processes-sediment-transport-and-deposition.htm)。

**確認範囲**：NPS実写真を取得・目視。波や飛沫は01の造形根拠から除外する。

![Coastal Processes — Sediment Transport and Deposition：Point Reyes, Arch Rock：中央崖の硬い上端/大きい側面、下方の岩塊、左下の砂のたまり](references/coast-rockfall.jpg)

Photo: NPS, Point Reyes National Seashore, California.

**自作で読む場所**：`coast--bay-beach--top--sand`、`coast--upper-headland--top--stone`、`coast--middle-bedding-ledge--top--andesite`、`coast--lower-wave-platform--top--stone`、`coast--headland-open-joint--top--stone`、各thickness群と崩れ裾。

**反映状況**：湾入する緩砂浜、高/中/低の硬い岩層、対岸の岩端、2割れ、崩れ裾、土の凹部と内陸の肩/低所を112×128mの実座標で組み直す。固定地表と露出側面の比較であり、独立した張出し下面や運べる転石の完成ではない。岩端のセル刻みや層の自然さは最終図で採否を判断する。

### REF-09 Lava Flow Forms

**作者・出典**：U.S. National Park Service; photograph: USGS。[Lava Flow Forms](https://www.nps.gov/articles/000/lava-flow-forms.htm)。

**確認範囲**：USGS写真をNPSから取得・目視。写真の活動中溶岩・火・煙を01で制作/判定する根拠にはしない。

![Lava Flow Forms：vhp_img4413：右手前の古いpāhoehoe地盤、中央奥の粗い‘a‘āの外形](references/lava-old-ground.jpg)

Photo: USGS; NPS Lava Flow Forms, image vhp_img4413, Kīlauea 2016.

**自作で読む場所**：`volcano--west-old-lobe--top--basalt_top`、`volcano--east-old-lobe--top--basalt_top`、`volcano--low-terminal-lobe--top--basalt_top`、`volcano--west-cooling-rift--top--basalt_side`、`volcano--central-ash-hollow--top--tuff`、`volcano--west-rubble-toe--top--gravel`等。

**反映状況**：異なる輪郭の西/東/低い末端の3古いローブ、5割れ、2灰凹地、岩屑裾と6つの粗い形へ反映。活動中の溶岩・冷却・発光・熱・安全性を01で制作済みにしない。tuffは既存材による比較であり、灰の物性を確定したものではない。

### REF-10 How to make seamless textures

**作者・出典**：voxelated。[How to make seamless textures](https://blockbenchworkshop.com/tutorial/voxelated/how-to-make-seamless-textures)。

**確認範囲**：手順本文確認済み。原本をBlockbenchで開いた証拠はなし。7KB/3要素/64×64など掲載値から16px/m適合を断定しない。

補助出典：[https://blockbenchworkshop.com/model/voxelated/rock-formation](https://blockbenchworkshop.com/model/voxelated/rock-formation)。

この資料の画像は未取得。ここに架空の写真や生成見本は挿入しない。

**自作で読む場所**：`materials/native16/`、`repeat256/`、保存BBMODELの面UV、[原寸/反復比較](figures/material-native-board.png)。

**反映状況**：原寸・反復・斜視で境界材と各面のUVを確認する工程へ反映。作者モデルの取得/Blockbench読込は未確認。作者の図柄やモデルを自作へ取り込まず、掲載の解像度だけで16px/m適合を断定しない。

### REF-11 ESI Shoreline Types — Fine-grained Sand Beaches / Gravel Beaches

**作者・出典**：NOAA OR&R; photographs: Research Planning, Inc.。[ESI Shoreline Types — Fine-grained Sand Beaches / Gravel Beaches](https://response.restoration.noaa.gov/esi-shoreline-types)。

**確認範囲**：写真取得・目視済み。撮影地不明。粒径の実測や密度値を写真から確定しない。

![ESI Shoreline Types — Fine-grained Sand Beaches / Gravel Beaches：ESI 3 Fine-grained Sand Beaches；ESI 6a Gravel Beaches](references/fine-sand.jpg)

![ESI Shoreline Types — Fine-grained Sand Beaches / Gravel Beaches：ESI 3 Fine-grained Sand Beaches；ESI 6a Gravel Beaches](references/gravel-beach.jpg)

Photos: Research Planning, Inc.; NOAA OR&R, ESI Shoreline Types.

**自作で読む場所**：[素材循環](material-cycle.md)の土/砂/礫/石の断面規則。海岸は`coast--bay-beach--top--sand`と`coast--cliff-toe-coarse-deposit--top--gravel`。[砂礫の側崩れと数量移動](figures/material-sections.png)は別の模式図。

**反映状況**：細粒は材、輪郭・支持・回収単位に関わる大塊は形で扱う。砂礫の側崩れは原地盤から残置への追加移動として量を保つ。写真から密度・正確な粒径・安息角を確定しない。5状態の数量試験柱と自然な側崩れの模式断面は別の証拠である。

## 最終のmesh名・形状入力・確認範囲

3立地の追加通常目線・足元・実断面は[詳細仕様の比較一覧](terrain-spec.md)と[入力/カメラ記録](site-detail-manifest.json)へ接続する。旧新の同じ視点から保存原本を比較する図であり、実機歩行の証拠ではない。

本表は5露岩・18件の形状記録を持つ最終候補へ更新した。6長方形領域や材別`rebuilt-ground`へ統合していた旧候補の名前は使用しない。旧候補の目視所見は[地形仕様のsuperseded節](terrain-spec.md)に分離した。

| 対象 | 実在する編集単位 | 形を再開できる入力 |
|---|---|---|
| 双岩沢 | `futaiwa--east-crown-break--stone`等5露岩、`upper-pocket` / `middle-pocket`、`east-soil-receiving-hollow`等。割れ4本は該当露岩の形状変更であり、独立meshではない。 | [build_futaiwa.py](tools/build_futaiwa.py)の`INPUTS`、[geometry-check.json](geometry-check.json)の18件。谷/尾根制御点、岩輪郭、割れ線、ポケット、接続9m、自由変位上限16m。 |
| 河口 | `estuary--main-channel--top--gravel`、`west-mud-shelf`、`tributary`、`inner_creek`、砂舌/礫舌/侵食岸の実在群。 | [estuary-v2-design.json](models/estuary-v2-design.json)。112×128mの実座標、主流路/支流の制御点と堆積体ポリゴン。 |
| 海岸 | `coast--upper-headland--top--stone`等の上/中/下層と各`thickness`群、湾の砂浜、2割れ、5落石形、土凹部、内陸の肩/低所。 | [coast-v2-design.json](models/coast-v2-design.json)。岸線、岩層/凹部の輪郭、割れ線、落石形を別入力で保持。 |
| 火山固定地盤 | `volcano--west-old-lobe--top--basalt_top`等3ローブ、割れ面の`basalt_side`、灰低所の`tuff`、岩屑裾の`gravel`。 | [volcano-v2-design.json](models/volcano-v2-design.json)。3ローブ、5割れ、2低所と6つの岩屑形。 |

双岩沢の名前付き材境は元の三角面をポリゴン境界で分割して作る。形と支持面を増やさず、セル単位の階段状の塗り分けを除く。保護セルは分割せず元の面を保持する。全景の土ポケットは表面を下げた形であり、地下の独立土層を示す`boundary--soil-in-cut-recess`とは証拠の範囲が異なる。

海岸の`fallen-block`と火山の`old-angular-rubble`は個別に選択できるmesh群を持つが、現段階は固定地表の上面/厚みを表す。閉じた回収物の原本や、落下運動を実装した物体とは扱わない。双岩沢の独立した`detached-talus-1`〜`5`も、数量/所持/加工との接続は素材循環の契約へ渡す。

WorldPainter作品を使う場合は流域や海岸線など広域構成の比較に限定する。今回の自作がBlockbench編集可能である証拠にはしない。Potetoの作品/動画など旧索引で未確認だった原本は、今回も未確認のまま決定根拠へ昇格させない。

写真から物性値や実寸を測定したと装わず、採用済み尺度と自作の比較寸法を分ける。写真と完成作品で不足する裏面・断面・素材の量・支持は自作原本と図で検証する。Jの比較は[採用修正原本 T076-121](../review-sources/tree-revision/T076-121.bbmodel)を元の世界原点[76.5,77.9375,121.5] mへ配置する。採用根元と接点だけを維持し、背景の全樹形を採用し直さない。最終図の目視記録・原本ハッシュは[地形仕様の最終所見](terrain-spec.md)へまとめ、自然さの採否、Blockbench画面での編集、Minecraft実機は別々の確認として残す。

## 刊行時の出典本文確認（2026-12-10 JST）

回収記録を引き継いだ後、REF-01〜11の一次ページ本文を再度開き、題名・作者/機関・記載された制作手段・参照部位の説明を確認した。参考画像14件は回収バイトを維持し、台帳のSHAと一致した。写真/作品と自作の形の対応は設計上の解釈であり、作者の編集原本・UV・裏面・動画を今回開いた意味ではない。
