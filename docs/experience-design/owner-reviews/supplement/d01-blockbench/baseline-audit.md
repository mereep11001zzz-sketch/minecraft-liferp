# D01 再設計前の採用条件・原本監査

調査日: 2026-12-09。対象固定版: `5d3103baaa094a637f686c24cce4b63d352b2d77`。
これは親エージェント向けの中間監査。新設計・採用確定・実装は行っていない。

## 1. 現行指示の優先関係

ユーザーは49頁と47頁を不採用の比較履歴に指定した。47頁案の見える地形、9植生原本、新配置、支持変更案を「採用済み」と解釈して引き継がない。既存 `phase-01.md` と `owner-reviews/d01.md` の47頁入口は新設計へ変更が必要。旧文書と生成元は固定版で保持する。

採用済みは、道筋・歩行支持、草花Cの原形/材/寸法/個体ID/母群/元配置、T076-121の根元修正版R、1 block=1m・16px/m。若マツ `T043-010-crown.bbmodel` は比較基準であり全植生の採用を意味しない。

原本Footの古いMDには「レビュー待ち」が残るが、最新 `design-roadmap.md` の採用表と今回ユーザー指示が修正版の採用を確定している。元Jという比較列を採用品と取り違えない。

## 2. 不変入力と具体的なschema

| 入力 | ファイル | 確認値 / 取り扱い |
|---|---|---|
| 接地正本 | `docs/progress/09.1-01/futaiwa/terrain/basin.npz` | SHA-256 `de911c27d835f0a31386b010935ce33e405f361a477fe5d0506f36317341c90a` |
| 採用道 | 同ディレクトリ `route.csv` | SHA-256 `86a198f788246ce91f4dd7565c3b523a5bcfbe7a8ee875e9d1e404bb371ad49e` |
| J採用局所 | `docs/progress/09.1-02/futaiwa/foot/wood/model/foot.npy` | SHA-256 `a8b2e585795a11cfa2a8ca0093ae26d035a40741632b1f3708b2914bd3ed783b`、1398頂点行=466三角面 |
| J比較木 | `.../foot/inputs/J-tree.npy` | SHA-256 `86255677cdb509ef8f8886af2dc1dc009dbb79d66cd127bc5314a4c93230f4fa`、(7956,15) |
| J採用木全体 | `.../foot/replay/foot.py` が生成する `body.npy` | 期待SHA-256 `ecb4ef096156a9db129bc67122eb78ea61558ac8a30cd13e8de7aa9195e0d2e9` |
| C生成元 | `docs/progress/09.1-02/futaiwa/meadow/plants/` | habitat8.py / generate8.py / plants8.py / rebuild8.py / source-inputs-delta.npz |
| C三標本 | `docs/experience-design/owner-reviews/supplement/d01-landscape/flora/C-samples.npz` | 元頂点に基づく草949、草4249、花367と11材RGBA。全Cの代わりにはしない |
| 若マツ比較基準 | `docs/experience-design/owner-reviews/supplement/d01/T043-010-crown.bbmodel` | SHA-256 `54b43f12cd92257281689f0cc6d8620d0db3e2ee28885835efb9954e5eb9f7e0` |

### 地形

世界X東・Y上・Z南。m。BBMODELは16単位/m。旧47頁の地形原点は世界[0,60,0]mだが植生モデルの原点は個別で、根拠なく共用しない。

`basin.npz`:
- `corners` (128,112,4) float32、順序NW/NE/SW/SE、対角線NW→SE。露出した側面があるため `ground` 連続頂点の代用は禁止。
- `ground` (129,113)、`water` (129,113)。
- `material` (128,112): 1草土 / 2踏まれた土 / 3露出土 / 4砂礫 / 5層状岩 / 6湿細粒土 / 7薄い草土。
- `water_kind` (128,112): 0乾燥 / 1浅い棚 / 2瀬 / 3岩の分流 / 4通常流路。
- moisture / sun / slope / path_distance / accumulation / flow_to / catchment は同じ[z,x]場。
- 支持高は世界軸に沿う0.60m四方と重なる三角面の最高Y。点サンプリングだけで「支持一致」としない。

`route.csv`はs,x,z,y,support_y。305標本、長さ75.694m。洗い場の立点(67.35,64.791,86.50)m、実水際X68.00/Y64.594、足前縁から水際まで約0.35m。採用乾燥経路・作業立点・支持の原本は読み取り専用。

### J

`foot.npy`はfloat32(1398,15)。0:3世界XYZ、3:6法線、6:8UV、8材ID=9。bboxは[75.605690,77.082634,120.389259]〜[77.236473,78.662857,122.275833]m。

`foot/wood/model/interval.json`の `top` は上部へ接続する4頂点:
1. [76.06455993652344,78.57516479492188,121.04241180419922]
2. [76.95686340332031,78.55745697021484,121.04241180419922]
3. [76.95732116699219,78.57733917236328,121.93465423583984]
4. [76.06501770019531,78.59504699707031,121.93465423583984]

全木部配列[135588,135828)の240行をfoot.npyの1398行へ置換。単木J-tree.npyなら先頭240行を置換する。既存tree-revision/T076-121.bbmodelのroots-trunk要素は506面（J466+上部40）で、J本体を抽出するなら採用foot.npyを優先。

以前のJ接地検査は境界最浅4.28cm地中、根先最浅約2.50cm地中。ただし新版周囲地形との接合は別途照合する。T029-077の意図した露根下の約2.74cm空間は埋めない。

### C

原採用Cは草5737株/花519株。47頁の草5105/花395、草632/花124非表示は未採用配置候補。新地形へ移動する場合、元位置・新位置・理由を別表に残す。三標本の接地一致から全株の保持を主張しない。

再生成は `tools/futaiwa/prepare_meadow.py` またはmeadow/README記載手順。入力f0/f1/f4はsource-inputs-delta.npz、f2 basin.npz・f3 route.csvをハッシュ確認して合成。生成頂点はfloat32 15列。三角形ごとの所有株IDは*-owners.npy、位置・母群はplants.npzのgrass/flowers配列で追う。

期待ファイルハッシュ:
- grass.npy: `087573d0e15b44a9dc7deeef33dd0315cd7f413509b737d0ea2acf641870c739`
- flowers.npy: `475c30178d459e89f1f4df86a5f0bcc988fbc53f79668330a35d57816b4a5405`
- grass-owners.npy: `07da53d470db5aaa3c5205f7d38badd912d2e38713fbc503d7d4c47a3a6bfacf`
- flowers-owners.npy: `416b202a79781b2fd7f01e1bdc63f27bcd17674425d417967a4f272572575688`
- 材205〜215 RGBAの配列SHA-256: `c7c347cb15c214540caecb422c68d80312835c06a4e5efb1ea4ba092ab64550d`

C-samples.npzの配列: rgba(11,64,64,4)、grass949(104,3,15)、grass4249(40,3,15)、flowers367(81,3,15)、各-row(18)/(16)。

## 3. 47頁の作り方にある具体的な問題

これはスクリプト監査からの推論で、画像採否の代わりにはしない。

| 観察 | コード上の根拠 | 今回の対策 |
|---|---|---|
| 斜面が大きい滑面に見える | landforms.pyでPchipInterpolator/RBFInterpolator/thin_plate_splineとsmoothを重ね、最後に1mセル三角形へ変換 | 地形骨格を形状部位として編集し、露頭の上端/足元/割れ・土溜まりを別の境界とする。滑面の三角数増だけを解決にしない |
| 岩が張り出して見えにくい | 高さ場中心なので各XZに1高。岩棚下の後退や横向き割れを実形で表す能力が弱い | 岩塊・地盤・土溜まりを別立体に分け、下端/側面/裏を確認する |
| 材境が線で切れる | landforms.surfaceの各np.whereは1セルの単一材。coastはx<59で砂/岩、河口は高さ61.4/62.1で材が切替、火山は傾斜.68でbasalt/ash | 硬い露岩端/土の保持域/草が侵入する帯/踏圧帯を独立ルール。境界だけ模様ぼかしにしない |
| 材が貼り付けに見える候補 | 各三角面で法線から独立した接線/従法線を求め投影UV。画素密度は合っても隣面で方向/位相が変わる可能性 | 同じ地質面は共有したUV方向、明確な折れでのみ切替。16px/mだけで合格にせず連続模様・3×3反復・斜視も比較 |
| 土/草/石のバニラ比較が弱い | export_blockbenchはsurfaces→ecology_floor→form_palette→floor7を使うが正式なprepare_forest_materialsのバニラ適用経路を使わない。sand/ash/basaltは同材への色乗算 | 原バニラを隣に置き、用途別に不足を決める。色替えだけで異素材を表さない |
| 無地/材の陰影が形を変えて見せる | render.terrain_mesh(flat=False)は周辺法線20°以内を共有して平滑化（コメントは40°で不一致） | 新比較は同じ幾何法線/同じカメラ/同じ光を固定。無地は材だけ外し、陰影モードを変えない |
| Blockbenchで開いた証拠がない | blockbench-check.jsonのblockbench_ui_opened=false。既存READMEも操作画面読込未確認 | 新原本を実際にBlockbenchで開き、UI/要素名/モデル表示を証跡にする |
| 足場保証が局所 | 47頁は採用道のみ差0、道外の最大差は-11.765〜+32.188m | 旧支持を維持し、見える形と支持候補を別レイヤーで示す。変更案採用前に歩けると書かない |

新案は「全部1mキューブに丸める」にも戻さない。採用支持高を丸めることは固定条件違反。新造形にはBlockbench上で意味のある部品境界・編集単位・UV方向を与え、形状語彙を比較する。

## 4. 材の再現経路

`docs/progress/09.1-02/futaiwa/materials/README.md`にはMinecraft由来元画像・生成色画像・JARをコミットしない運用がある。自作マスクと生成器、原画像SHAを保存。今回の新自作材と原本が必要なら、既存運用を尊重しつつ外部参照を明記する。

`prepare_forest_materials.py`:
- 対象Minecraft Java 26.1.2 client JAR
- 固定公式URL: https://piston-data.mojang.com/v1/objects/4e618f09a0c649dde3fdf829df443ce0b8831e65/client.jar
- SHA-1: `4e618f09a0c649dde3fdf829df443ce0b8831e65`
- `reference-hashes.json`のstone/dirt/coarse_dirt/dirt_path_top/grass_block_top/gravel/podzol_top、birch/oak/spruce leaves、oak/spruce logs等13元画像を確認。
- source ZIP/JARは必要エントリだけ読む。全展開不要。

## 5. 最低限に追加する論点

1. 岩棚の下/裏、空洞と割れ目の奥行き。上からの絵だけでは見えない穴。
2. 地形部品の接続端と測域外。尾根の終端・地平線に切れ目、同じ岩の反復がないか。
3. 岩と土の上下関係。土に岩模様を刷るのでなく、硬い塊の凹部へ土が保持される形。
4. 草土の薄い縁、裸土と礫、踏圧0/1/反復/回復。単なる色替えにせず疎密・倒れ・露土との対応。
5. 枝の葉取付点、葉の裏表、斜視と真横の消失、交差面の深度競合。近景だけ濃くして遠景が平板にならないこと。
6. 根の接合は閉じるが、意図した露根の空間は残す。根を土で覆い隠すことを合格にしない。
7. 倒木の支持点と枝の切断端。林床の落葉の接地・浮いた端・苔の適地。
8. 樹冠厚みと樹種/樹齢/風衝の違い。寸法や色だけを変えた同形コピーの発見。
9. 目高1.62m・FOV70の通常視点、足元視点、引きで同じ原本を確認。接写の美しさだけに依存しない。
10. 水際の再冠水、乾いた立点、上れない岸の迂回先。D02水面は変更せず陸側差分だけ引き渡す。
11. 16px/mの実面上の長さ、UV位相、回転面、バニラとの色/粒度。テクスチャ幅64/256pxだけで密度を判断しない。
12. 重い葉群の面数・透過重なり。性能は後日実機の120FPS条件で測り、設計レンダのfpsを転用しない。

## 6. 担当境界と引渡し

D01: 可視地形・旧支持参照と新支持提案・乾いた岸の立点・植生原本/初期配置/接地/踏圧外見。
D02: 水量/水位/水深/流れ/波/天候/入水上陸/濡れ雪。今回再設計しない。
D03: 種/母群/生育/繁殖/再生、成長段階。D01新静止形から時間変数を確定しない。
D05: 地質資源/採れる量/残量。見た目の岩を採掘量に転用しない。
D05-V: 溶岩体/外皮/内部熱/固化面の版。D01は元からある火口/岩棚/退路のみ。
D09: 道路閉鎖。D25: 地域史・生活。

既存handoff.mdにはD02 2–6/98–105頁、D03 3/4/10頁、D05-V 10–16頁、D05 3頁、D25 5頁への背景差替えが列挙されている。新案では既存図そのものを勝手に改訂せず、原本版・地点・接続面・カメラと再撮影条件を引き渡す。

## 7. 保存状態と採用状態

現在checkoutにあるd01.pdfは12,378,945 bytesの49頁履歴。47頁のd01-landscape.pdf/landscape-lateral.mp4は固定版の入口MDにリンクがあるが実ファイルは見つからない。47頁book.json/book.pyとモデル/図原本が履歴証拠。今回、未保存47頁PDFの生成を優先する必要はない。

Blockbench原本が存在すること、開けること、見本が意図を満たすこと、本人が採用すること、実ゲームで動くことは別の状態として判定する。以前の実機証拠はR4.2の初回描画・視点操作・2.16m歩行・保存位置復帰まで。新原本の実装/歩行/LOD/風/120FPS/保存再開は未検証。

## 読んだ一次ファイル

AGENTS.md / docs/experience-design/{README.md,audit.md,acceptance.md,design-roadmap.md,implementation-roadmap.md,phase-01.md,whole-frame-review.md} / owner-reviews/d01.md / d01-landscape/{baseline.json,handoff.md,terrain/README.md,terrain/landforms.py,terrain/export_blockbench.py,render/render.py,render/restore_inputs.py,flora/C-source-registration.json,flora/J-contact-provenance.json,flora/plant_contact.py} / docs/progress/09.1-01/futaiwa/terrain/measurements.md / docs/progress/09.1-02/futaiwa/{foot,meadow,materials}の上記ファイル。

