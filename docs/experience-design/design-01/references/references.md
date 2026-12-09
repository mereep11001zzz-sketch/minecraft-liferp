# 設計01｜出典と反映指定の調査表

調査日：2026-12-10 JST。保存済み `references-terrain.md` を起点に一次資料を再確認した。ここでは制作事実、実写真・作品画像の観察、自作設計への指定を区別する。**最終原本・頁への反映済み判定は主担当の照合欄で確定する。**

## 対応表

| ID | 作者・一次出典 | 写真・作品の該当箇所 | 自作へ反映する考え方 | 原本で照合する箇所 | 確認範囲 |
|---|---|---|---|---|---|
| REF-01 | MasterianoX / Blockbench Wiki / [Minecraft Style Guide](https://blockbench.net/wiki/guides/minecraft-style-guide/) | Modeling: Element Count / Shape Depiction / UV Mapping / Mixels; Texturing: Shading / Block Textures | 全景の無地判定、16 px/mの原寸材、同一材3×3と斜面UV検査を設ける。 | `all:form_material_split`、`materials:pixel_density`、`materials:tiling` | 原文全節確認。自作の適合は個別判定であり、Blockbench形式だけでは証明しない。 |
| REF-02 | Wacky / Lenni Määttänen / [Arctic explorer](https://wackyblocks.artstation.com/projects/r9oyq2) | 1920×810：右奥の崖 x1590–1919,y40–620、下端の岩棚 | 母岩から連続する棚上面/側壁/欠けを別形にし、無地・下側・断面で厚みを示す。 | `futaiwa:rock_shelves`、`coast:bedrock_platform` | 作者がBlockbench造形/テクスチャ・Blender照明/レンダーと明記。完成画像視認済み。公開bbmodel未確認、埋込動画フレーム未確認。 |
| REF-03 | Shroomy & RedstoneMvv / Mark / [Cozy Cabin](https://blockbench.net/gallery/) | 1920×823：前景土と草 x240–980,y545–800；右岸岩 x1500–1919,y390–790 | 主通行域/踏み外し域/土だまりの面積分布を区別。土草の入り込みと硬い岩端を別比較にする。 | `futaiwa:path_margin`、`materials:three_boundaries` | 公式の作品説明と完成画像を確認。作者原本・制作動画・裏面/UV未確認。作者Xページは取得不可。大きい滑面や夕景をMinecraft適合根拠にしない。 |
| REF-04 | 三好ジオパーク推進協議会 / [大歩危小歩危・祖谷渓エリア](https://miyoshi-geopark.jp/area_tag/tag4/) | 「背斜構造と微褶曲・石英脈群」3枚組：北傾斜部/軸部/南傾斜部；「険しい渓谷」亀裂図 | 双岩沢の露頭を主方向のある母岩・交差する割れ・裾の別方向の礫・凹部の土に分ける。写真の寸法は推定して固定しない。 | `futaiwa:bedrock_structure`、`futaiwa:talus_soil_pockets` | 公式写真を取得・目視済み。画像は実物であり、生成画像ではない。自作の岩種・層厚を実物の厳密な再現としない。 |
| REF-05 | U.S. National Park Service, Yosemite / [Rockfall](https://www.nps.gov/yose/learn/nature/rockfall.htm) | What Is a Rockfall? / What Causes Rockfall? | 尾根から裾までの連続を設計。母岩の割れ方向と、崩落礫の配置方向を分ける。 | `futaiwa:bedrock_structure`、`coast:talus` | 本文確認。Yosemite花崗岩の性質を双岩沢の全岩種へ一般化しない。図の対応はREF-08の海岸実写真を併用。 |
| REF-06 | U.S. National Park Service / Phil Reiker (diagram) / [Fluvial Features — Meandering Stream](https://www.nps.gov/articles/meandering-stream.htm) | Gates of the Arcticの河谷写真；point bar / cutbankの模式図 | 双岩沢の谷底と岸の左右を同形にせず、広い堆積棚と急な露岩岸を分ける。河口の低地へのつながりを別形で示す。 | `futaiwa:valley_bank`、`estuary:deposition_flat` | 実物空撮と模式図を取得・目視済み。写真の流速・勾配はゲーム値に換算しない。水面の動きは02へ引継ぐ。 |
| REF-07 | NOAA National Ocean Service; photo: Research Planning, Inc. / [Estuarine Habitats / ESI Shoreline Types](https://oceanservice.noaa.gov/education/tutorial_estuaries/est06_habitats.html) | Estuarine Habitats: Salt Marshes；ESI 9 Sheltered Tidal Flatsの写真 | 河口は浅い分流溝・低い土縁・広い泥砂面として組み、双岩沢の高い岩棚を流用しない。 | `estuary:tidal_channel`、`estuary:deposition_flat` | NOAA掲載写真を取得・目視。撮影地は掲載ページに記載なし。植生種・成長や潮汐動態の設計根拠へ拡張しない。 |
| REF-08 | U.S. National Park Service / [Coastal Processes — Sediment Transport and Deposition](https://www.nps.gov/articles/coastal-processes-sediment-transport-and-deposition.htm) | Point Reyes, Arch Rock：中央崖の硬い上端/大きい側面、下方の岩塊、左下の砂のたまり | 海岸は割れた固定岩盤と裾礫、その間の砂たまりを立体で分け、土草移行のように全端をぼかさない。 | `coast:bedrock_platform`、`coast:talus`、`coast:sand_pocket` | NPS実写真を取得・目視。波や飛沫は01の造形根拠から除外する。 |
| REF-09 | U.S. National Park Service; photograph: USGS / [Lava Flow Forms](https://www.nps.gov/articles/000/lava-flow-forms.htm) | vhp_img4413：右手前の古いpāhoehoe地盤、中央奥の粗い‘a‘āの外形 | 火山の固定地盤は大きい連続面・割れ・岩屑被覆を分け、別立地の岩棚を黒く塗っただけにしない。 | `volcano:fixed_crust`、`volcano:rubble_cover` | USGS写真をNPSから取得・目視。写真の活動中溶岩・火・煙を01で制作/判定する根拠にはしない。 |
| REF-10 | voxelated / [How to make seamless textures / Rock Formation](https://blockbenchworkshop.com/tutorial/voxelated/how-to-make-seamless-textures) | Getting started: 複数面を並べ、材の端をまたいで検査する工程 | 自作材を原寸と3×3、斜視で検査。作者の図柄やモデルは転用しない。 | `materials:tiling` | 手順本文確認済み。原本をBlockbenchで開いた証拠はなし。7KB/3要素/64×64など掲載値から16px/m適合を断定しない。 |
| REF-11 | NOAA OR&R; photographs: Research Planning, Inc. / [ESI Shoreline Types — Fine-grained Sand Beaches / Gravel Beaches](https://response.restoration.noaa.gov/esi-shoreline-types) | ESI 3 Fine-grained Sand Beaches；ESI 6a Gravel Beaches | 微粒はテクスチャ、拾える大きさと支持を変える塊は立体とする。掘削断面の崩れ方と回収単位の見え方を砂/礫で分ける。 | `materials:fine_sand`、`materials:gravel`、`excavation:material_sections` | 写真取得・目視済み。撮影地不明。粒径の実測や密度値を写真から確定しない。 |

## 写真・作品の保存一覧

実物写真を生成画像で代用していない。第三者の作品は出典を併記した比較資料として扱い、LifeRPの素材や自作原本の一部としない。大歩危は地質の方向、Cozy Cabinは地表境界、Arctic explorerは岩棚の厚みを比較する。作品の画風全体をMinecraftの合格例とは扱わない。

| ID | 保存画像 | 出典URL・クレジット |
|---|---|---|
| REF-01 | [guide-uv_ratio.png](guide-uv_ratio.png) | Guide diagrams: MasterianoX / Blockbench Wiki / [原画像](https://github.com/JannisX11/blockbench.net/blob/00cb31a153a9d22ae4260267ff1f6c48a7e7798a/static/images/wiki/guides/minecraft_style_guide/uv_ratio.png) |
| REF-01 | [guide-block_tiling.png](guide-block_tiling.png) | Guide diagrams: MasterianoX / Blockbench Wiki / [原画像](https://github.com/JannisX11/blockbench.net/blob/00cb31a153a9d22ae4260267ff1f6c48a7e7798a/static/images/wiki/guides/minecraft_style_guide/block_tiling.png) |
| REF-01 | [guide-rotations.png](guide-rotations.png) | Guide diagrams: MasterianoX / Blockbench Wiki / [原画像](https://github.com/JannisX11/blockbench.net/blob/00cb31a153a9d22ae4260267ff1f6c48a7e7798a/static/images/wiki/guides/minecraft_style_guide/rotations.png) |
| REF-02 | [arctic-explorer-official.png](arctic-explorer-official.png) | Artwork © Wacky / Lenni Määttänen. Official Blockbench gallery, splash 4.6. / [原画像](https://github.com/JannisX11/blockbench.net/blob/00cb31a153a9d22ae4260267ff1f6c48a7e7798a/assets/gallery/4.6.png) |
| REF-03 | [cozy-cabin-official.png](cozy-cabin-official.png) | Artwork © Shroomy & RedstoneMvv / Mark. Official Blockbench gallery, splash 4.2. / [原画像](https://github.com/JannisX11/blockbench.net/blob/00cb31a153a9d22ae4260267ff1f6c48a7e7798a/assets/gallery/4.2.png) |
| REF-04 | [oboke-photo.jpg](oboke-photo.jpg) | 写真・解説図：三好ジオパーク推進協議会（掲載ページより設計比較のため参照） / [原画像](https://miyoshi-geopark.jp/wp-content/uploads/2024/03/4a04a26caef61583244c11109754ab65-900x540.jpg) |
| REF-04 | [oboke-fracture-diagram.png](oboke-fracture-diagram.png) | 写真・解説図：三好ジオパーク推進協議会（掲載ページより設計比較のため参照） / [原画像](https://miyoshi-geopark.jp/wp-content/themes/geopark202410/assets/img/area/oboke-koboke-iyakei/origin1.png) |
| REF-06 | [meander-photo.jpg](meander-photo.jpg) | Photo: NPS. Diagram: Phil Reiker, NPS Geologic Resources Division. / [原画像](https://www.nps.gov/common/uploads/stories/images/nri/20161208/articles/C04A2B82-1DD8-B71B-0B670854A934F77D/C04A2B82-1DD8-B71B-0B670854A934F77D.jpg) |
| REF-06 | [meander-diagram.jpg](meander-diagram.jpg) | Photo: NPS. Diagram: Phil Reiker, NPS Geologic Resources Division. / [原画像](https://www.nps.gov/common/uploads/stories/images/nri/20161208/articles/C015D4D2-1DD8-B71B-0B0B418CE6CE708B/C015D4D2-1DD8-B71B-0B0B418CE6CE708B.jpg) |
| REF-07 | [estuary-tidal-flats.jpg](estuary-tidal-flats.jpg) | Photo: Research Planning, Inc.; NOAA OR&R, ESI Shoreline Types, sheltered tidal flats. / [原画像](https://response.restoration.noaa.gov/download/file/fid/1508) |
| REF-08 | [coast-rockfall.jpg](coast-rockfall.jpg) | Photo: NPS, Point Reyes National Seashore, California. / [原画像](https://www.nps.gov/articles/images/PORE_Arch-Rock_Rockfall.JPG?autorotate=false&maxwidth=1300) |
| REF-09 | [lava-old-ground.jpg](lava-old-ground.jpg) | Photo: USGS; NPS Lava Flow Forms, image vhp_img4413, Kīlauea 2016. / [原画像](https://www.nps.gov/articles/000/images/vhp_img4413.jpg?autorotate=false&maxwidth=1300) |
| REF-11 | [fine-sand.jpg](fine-sand.jpg) | Photos: Research Planning, Inc.; NOAA OR&R, ESI Shoreline Types. / [原画像](https://response.restoration.noaa.gov/download/file/fid/1500) |
| REF-11 | [gravel-beach.jpg](gravel-beach.jpg) | Photos: Research Planning, Inc.; NOAA OR&R, ESI Shoreline Types. / [原画像](https://response.restoration.noaa.gov/download/file/fid/1503) |

## ガイドを設計に使う範囲

原文の全節を読み、形と材の役割、UV、画素粒度、色と陰影、反復を確認した。**01独自の受入条件**として、無地の全景、原寸素材、3×3配置、斜面と側面、同じ支持面の断面を組み合わせる。1ブロック＝1m・16画素/mはユーザー固定値。衝突の水平1/32m・鉛直1/256mは別の精度であり、見える画素を高密度化する許可にしない。

## 未確認と除外

- 第三者のBBMODELをBlockbenchで開いて裏面・接合・UVを確認できた件数は0。voxelatedの原本と工程画像は、公式配布URLへ正常なGETを試したがHTTP 403。取得失敗を原本確認済みにしない。
- Wackyの作者ページは制作ソフトを明記している。埋込動画のフレームは未確認で、タイムコードを付けない。Cozy Cabinの制作動画・編集原本も未確認。
- Shroomy/RedstoneMvvのXページは取得できず、公式ギャラリーと作者コンテストページを一次根拠にした。SNSミラーは制作事実の根拠にしない。
- WorldPainter作品は今回の自作モデル制作証拠に用いていない。今後加える場合も、広域の尾根・谷・海岸配置の参照に限定し、Blockbench造形の証明にしない。
- 写真から勾配・密度・層厚・粒径の数値を確定しない。地質・工学の実物説明とLifeRPの提案値は別欄とする。
- 写真の水・波・火・煙、参考作品の雪・光・霞は、01の固定地盤の形の良否を隠す演出に使わない。

## 原本への最終接続

各 `target_keys` は設計論点の指定であり、存在確認前のファイル名ではない。主担当は完成原本のメッシュ/グループ名、比較画像名、PDF頁を同じIDへ追記し、反映を確認したものだけ「反映済み」に変更する。
