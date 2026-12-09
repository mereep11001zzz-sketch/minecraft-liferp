# 設計01｜地形・地表・歩行の資料索引

> **2026-12-10 設計01：P01-R2・64頁比較PDFは検版済み・GitHub保存と再取得照合済み。** [64頁PDFの固定版](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/275ee748df0e246d8cbbdfe3327de1bdecd5387b/docs/experience-design/design-01/review.pdf) ／ [保存・再取得の記録](design-01/publication-audit.md) [原本・比較PDF・回収記録](design-01/README.md) ／ [全31設計・5実装の影響](design-01/phase-impact.md)。保存済みR1/R2、UV比較16画像・4断面、素材20原本・画像を継承。形・道・支持・C/Jは維持。採用未判定・実機未実施。後続26設計行・実装5セットの更新待ちは全体の完成に数えない。

[フェーズ構成](phase-sequence.md#design-order) ／ [調査した固定コミット `89ba861`](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/89ba8610ed8ee261e4d21998d0d36c0553f449ee)

以下は `89ba861` 時点の資料整理を引き継ぐ索引。保存済み資料を **採用済み・比較候補・不採用の履歴・実機証拠・外部参考・不足** に分けた。以前の47/49頁、地形A/B、再編版の局所岩棚は採用版にしない。「実物写真」「自作の設計図・レンダー」「Minecraft実画面」は別物。この旧索引の作成時は資料収集のみ。今回のR2原本・比較資料は上の現在地から開く。既決仕様は維持。双岩沢は試験場であり完成対象は各地で使える地形・地表・歩行の規則。

## 1. 先に読む採用記録と数値原本

| 対象 | 使う資料 | 判定・注意 |
|---|---|---|
| 基準・引き継ぎ | [09.1-01の採用](../progress/09.1-01.md)・[D01全景判定票](owner-reviews/d01.md)・[採用条件と原本の監査](owner-reviews/supplement/d01-blockbench/baseline-audit.md)・[背景を含む判定](whole-frame-review.md) | 1ブロック＝1m・16画素/m、採用道と支持、乾いた作業立点。見える地形の全面再設計やB案の採用とは別。 |
| 地形・歩行支持・乾いた岸 | [測定仕様](../progress/09.1-01/futaiwa/terrain/measurements.md)・[地形配列](../progress/09.1-01/futaiwa/terrain/basin.npz)・[道の座標305地点](../progress/09.1-01/futaiwa/terrain/route.csv)・[岸と水面断面](../progress/09.1-01/futaiwa/terrain/water-sections.csv) | 道75.694m、立点 X67.35/Y64.791/Z86.50m、足幅0.60m四方の支持。旧仕様の水平1/32m・鉛直1/256mの衝突解像度を引き継ぐ。[旧仕様本文（不採用案の記述も含む）](phase-01.md) |
| 土・草・礫・岩の材 | [採用した材の記録と見本](../progress/09.1-01/futaiwa/material-family/README.md)・[材の全景](../progress/09.1-01/futaiwa/material-family/overview.png)・[接する材](../progress/09.1-01/futaiwa/material-family/junctions.png) | 採用記録の「素材右案」を出発点にする。別地形での材境や新しい色・形まで採用済みとはしない。 |
| 植生との境界・踏み跡 | [09.1-02の採用記録](../progress/09.1-02.md)・[草花Cの設計・生成原本](../progress/09.1-02/futaiwa/meadow/README.md)・[根元J修正版](../progress/09.1-02/futaiwa/foot/README.md) | 01では根元・株の接地と通路、踏み跡の状態を照合。草花C・根元Jは保全。樹形・群落を決め直すのは設計08、種と成長は03。 |
| 元要素・前提 | [既存D01の4要素](rebaseline/coverage/d01.md)・[自然要素台帳](legacy/nature.md)・[全要素索引](inventory.md) | 4行を設計項目の上限にしない。岩場、材境、接合、接地、歩行、性能は以下で独立して追う。 |

## 2. 編集可能な原本・比較資料

| グループ | 原本・画像 | 扱い |
|---|---|---|
| 初期A/B/Cの歩行比較 | [A：P1–P8・地図と座標](../progress/09.1-01/a/) ／ [B：歩行面変更の比較](../progress/09.1-01/b/) ／ [C：接地・断面・歩行設計動画](../progress/09.1-01/c/) | 古い比較候補。ここでのA/B/C記号は下の再設計原本A/B、草花Cとは別。Bを採用版にしない。 |
| 再設計の地形A/B | [A原本](owner-reviews/supplement/d01-blockbench/terrain/futaiwa-a.compact.bbmodel)・[B原本](owner-reviews/supplement/d01-blockbench/terrain/futaiwa-b.compact.bbmodel)・[両原本から切った同一断面](owner-reviews/supplement/d01-blockbench/saved-a-b-section-z50_5.svg)・[比較の位置と条件](owner-reviews/supplement/d01-blockbench/integrated-scene.md) | 不採用確定とはせず部分比較に使用。断面は実モデル由来。別の[模式図](owner-reviews/supplement/d01-blockbench/integrated-section.svg)は考え方の図で、原本との差を測る証拠ではない。 |
| 土・草・石のつなぎ方 | [材の見本](owner-reviews/supplement/d01-blockbench/materials/material-reference-board.png)・[境界比較](owner-reviews/supplement/d01-blockbench/materials/boundary-control-board.png)・[境界3種の編集マスク](owner-reviews/supplement/d01-blockbench/materials/masks/)・[材と版の記録](owner-reviews/supplement/d01-blockbench/materials/material-manifest.json) | 硬い岩端、土だまりに入り込む草、踏圧帯の比較候補。一律ぼかし・色の縁取りとは区別する。 |
| 別立地と全景・断面の履歴 | [双岩沢](owner-reviews/supplement/d01-landscape/terrain/futaiwa-new.bbmodel)・[河口](owner-reviews/supplement/d01-landscape/terrain/estuary-new.bbmodel)・[砂浜・岩礁](owner-reviews/supplement/d01-landscape/terrain/coast-new.bbmodel)・[火山](owner-reviews/supplement/d01-landscape/terrain/volcano-new.bbmodel) ／ [平面・6断面・歩行照合表](owner-reviews/supplement/d01-landscape/terrain/) ／ [全景レンダーと出力条件](owner-reviews/supplement/d01-landscape/render/) | 旧47頁案に対応する原本。47頁PDF自体は確認したGitHub版にない。原本が残っていることと、案が採用されたことは別。 |
| 不採用49頁・再編版 | [49頁の比較履歴](owner-reviews/history/d01-a3666fb.pdf)・[旧判定票](owner-reviews/history/d01-a3666fb.md) ／ [再編版の比較PDF](rebaseline/books/D01/review.pdf)・[局所岩棚の4メッシュ](rebaseline/books/D01/shelves.bbmodel)・[座標・光・画角](rebaseline/books/D01/scene.json)・[編集画面](rebaseline/books/D01/editor.png) | 49頁は不採用。再編版は岩棚と土の局所差分。白い編集画面は材未復元、材付きはゲーム外レンダー。地形全体の完成・Minecraft実機の証拠に使わない。 |
| 01に残す植生見本と他担当への引継ぎ | [根・幹・草花の照合記録](owner-reviews/supplement/d01-landscape/flora/verification.json)・[既存の植生モデル・比較図](owner-reviews/supplement/d01-blockbench/flora/README.md)・[植生参考集](owner-reviews/supplement/d01-blockbench/references-vegetation.md) | 01では足元と背景の整合に使う。大木の大きさ・太さ・葉量や草花の群落は08の資料として保持。 |

### 画像で区別する

**土・草・石の境界（設計比較）**  
[![境界比較ボード](owner-reviews/supplement/d01-blockbench/materials/boundary-control-board.png)](owner-reviews/supplement/d01-blockbench/materials/boundary-control-board.png)

**局所岩棚を置いた設計レンダー（実ゲームではない）**  
[![再編版比較の通常目線](rebaseline/books/D01/new-eye.jpg)](rebaseline/books/D01/new-eye.jpg)

**09.1-01の尾根（当時のMinecraft実機、現行の局所岩棚ではない）**  
[![Minecraft実機の尾根](../progress/09.1-01/futaiwa/trial/evidence/ridge-day.jpg)](../progress/09.1-01/futaiwa/trial/evidence/ridge-day.jpg)

## 3. Blockbench作品・制作資料

[保存済みの詳細調査表](owner-reviews/supplement/d01-blockbench/references-terrain.md)に画像の注目部位、制作根拠、除外したものがある。下記の作品をコピー・資材化しない。完成画像からUVや裏面の作り方まで断定しない。

| 作品・資料 | どこを見るか | 01で何を比較するか |
|---|---|---|
| [Blockbench公式 Minecraft Style Guide](https://blockbench.net/wiki/guides/minecraft-style-guide/) | Modeling・Texturingの形状と細部の分担、画素密度、反復 | 大きな輪郭は無地、細かな表面は材。既存Minecraft素材と並べて、原寸・斜視・3×3配置で見る。 |
| [Cozy Cabin／Shroomy & RedstoneMvv（公式ギャラリー4.2）](https://blockbench.net/gallery/) | 手前の土が草へ入り込む部分と、右の硬い岩の縁 | 形・堆積・踏まれ方によって境界を変える。完成画像の参照。編集原本は未確認。 |
| [Arctic explorer／Wacky（作者ページ）](https://wackyblocks.artstation.com/projects/r9oyq2) | 画面右奥の崖と下端の張り出し、上面と側面の差 | 大きな岩棚の厚み・欠けを無地で読めるか。作者の照明・レンダーとBlockbench造形を区別。公開原本は未確認。 |
| [Fantasy／morange & PeacedoveWum（公式ギャラリー4.9）](https://blockbench.net/gallery/) | 左右の岩塊の形、揃う岩層と異なる崩落塊、右島の足元 | 主方向のある母岩と崩落した石を分ける。完成画像の参照で、全地形の制作工程は未確認。 |
| [Overgrown train station／NeptuneCoffee & Dankbarkeit（公式ギャラリー4.7）](https://blockbench.net/gallery/) | 線路脇の小草と通路中央、前景葉との密度差 | 道端に余白を残して境界を読む。背景群落の詳細は08へ。 |
| voxelated：[Rock Formation](https://blockbenchworkshop.com/model/voxelated/rock-formation)・[Rock](https://blockbenchworkshop.com/model/voxelated/rock)・[シームレス材の作者解説](https://blockbenchworkshop.com/tutorial/voxelated/how-to-make-seamless-textures) | 複数岩塊と単一岩の対照、複数ブロックを並べた材の制作工程 | 形状の役割分担と反復確認。配布ページは確認したが外部BBMODELは開けていない。掲載要素数だけで合格扱いしない。 |
| Poteto：[Floating Island作品](https://sketchfab.com/3d-models/floating-island-2f61868b62994f2fb2c06c2de5ffa697)・[作者の制作動画](https://www.youtube.com/watch?v=GJEoSsmyD7Q) | 上面と側面の作り分けを検証する候補 | 作品ページを今回の取得手段では読めず、動画も該当フレーム未確認。決定の根拠にはまだ使わない。 |

## 4. 実物写真・断面・理論

| 設計対象 | 写真・図の一次資料 | 01に使う部分 |
|---|---|---|
| 崖・岩棚・転石・崩れ裾 | [NPS・ヨセミテの落石（崖・崩落写真）](https://www.nps.gov/yose/learn/nature/rockfall.htm) | 母岩の割れ・棚・落ちた岩の分布を分ける。岩肌の模様だけで地形を描かない。 |
| 流域・谷筋・河川の陸側 | [NPS・蛇行河川（空撮・模式図）](https://www.nps.gov/articles/meandering-stream.htm)・[USGS・Powder Riverの洪水堆積（空撮・地点写真・断面）](https://pubs.usgs.gov/publication/sir20265122/full) | 侵食側の急な岸と、反対側の堆積棚、草と細粒土の境界を読む。現地の厚みや速度をゲーム固定値にはしない。 |
| 河口の干潟・土と砂 | [NOAA・河口の生息環境](https://oceanservice.noaa.gov/education/tutorial_estuaries/est06_habitats.html) | 泥・砂・植生帯が同じ一本線で分かれない条件。水位・流れそのものは02の参照。 |
| 砂浜・岩礁 | [NPS・海岸の砂礫の移動と堆積](https://home.nps.gov/articles/coastal-processes-sediment-transport-and-deposition.htm) | 緩い砂の堆積と硬い岩岸を色替えで済ませない。岩の割れ・砂のたまりの地形を見分ける。 |
| 火山の陸側・古い岩棚 | [NPS・溶岩地形の実物写真と分類](https://www.nps.gov/articles/000/lava-flow-forms.htm) | なめらかな表層と粗い岩塊を区別。固定した外周・足場に参照し、流動・発光・熱は06へ。 |
| 土の道・路肩・斜行と断面 | 米国森林局の道の手引き：[道と斜面の線形図](https://www.fs.usda.gov/eng/pubs/pdfpubs/pdf11232804/pdf11232804dpi100.pdf#page=13)・[掘り込み式の道と路肩の施工断面](https://www.fs.usda.gov/sites/default/files/fs_media/fs_document/trail-maintenance-notebook.pdf#page=247) | 横断面的な路肩と支持、雨水の抜け、崩れやすい盛土の違いを読む。実寸や勾配値を採用済みの道に上書きしない。 |

## 5. 実機・性能の証拠と不足

- **既存実機**：[09.1-01の試験手順](../progress/09.1-01/futaiwa/trial/reproduce.md)・[画像と経路動画](../progress/09.1-01/futaiwa/trial/evidence/)・[尾根と岸の往復](../progress/09.1-01/futaiwa/trial/evidence/roundtrip.mp4)。当時の採用向け試験で、新しい地形ではない。
- **R4.2**：[固定JAR・実画面・再入場の記録](../progress/09.1-02/futaiwa/trial/revision-4/R4.2-handoff.md)・[実機の視点移動](../progress/09.1-02/futaiwa/trial/revision-4/r42-play/look.png)・[短いプレイ映像](../progress/09.1-02/futaiwa/trial/revision-4/r42-play/play-1.mp4)。Linuxで2.16m歩行・保存後再入場。Windowsは起動前検査までで、全経路の検証ではない。
- **性能**：[足元120 FPSの試験票](../progress/09.1-02/futaiwa/review/revision-4/FPS-120.md)・[照準と飛行の比較試験](../progress/09.1-02/futaiwa/review/revision-3/FLIGHT-TEST.md)。地面を見ると急落したという観察は維持。描画・照準・面数など原因は未確定。p95 ≤ 8.33msは目標で、合格値の実測はない。

| 未回収・不足 | 不足を埋めるときの条件 |
|---|---|
| 01の新全景原本と比較画像 | 双岩沢だけでなく河口・砂浜/岩礁・火山の固定面。同じ目線・座標・照明で無地、材あり、真上、足元、断面をセットにする。局所岩棚だけの画像を流用しない。 |
| 編集原本で裏や接合を確認できる第三者作品 | 参考作品の画像と制作資料はあるが、公開BBMODELを実際に開いて面・裏・UVまで確認できた例は未確認。見つからない立地は、実物資料と自作の比較で補う。 |
| 新しい地形と確定済み支持の一致 | 新原本で全305点、接合部、斜め歩行、岸と道端、C/J接地を再検証。旧案の数値結果を新版の結果に流用しない。 |
| 場所を特定できる実物写真の並置と材付きBlockbench画面 | 一次資料への直リンクは上にある。新しいモデルと同じ論点を切り出した対照図、材が復元された原本の画面がまだ必要。 |
| 実機の足元急落と修正の効果 | 同じ座標・高さ・角度・設定・対象版で正面→足元→正面、停止と歩行・飛行を比較。靴底の浮き、隙間、性能を別々に判定する。 |
