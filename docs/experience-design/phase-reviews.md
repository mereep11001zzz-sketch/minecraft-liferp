# フェーズごとの詳細設計と比較PDF

## 新01-01｜人体の成人比較 P01-01-R1

[30頁比較PDF](design-person/01-01/review.pdf) ／ [編集原本・比較図・読む順](design-person/01-01/README.md) ／ [出典照合](design-person/01-01/source-audit.md) ／ [刊行記録](design-person/01-01/publication-audit.md)。全15案・四面・斜め・通常距離・寸法・無地／テクスチャ・共用椅子／取っ手を収録し、全頁を表示検版済み。**新規提案・採用未判定・Blockbench未確認。** 新01全体の完成ではなく、01-01の成人比較のみ。年齢差、原本同定、関節可動域、自然な動作、実機は未確認。

## 旧地形と既存冊子の履歴

> **2026-12-10 旧設計01（現行14・地形）：P01-R2・64頁比較PDFは検版済み・GitHub保存と再取得照合済み。** [64頁PDFの固定版](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/275ee748df0e246d8cbbdfe3327de1bdecd5387b/docs/experience-design/design-01/review.pdf) ／ [保存・再取得の記録](design-01/publication-audit.md) [原本・比較PDF・回収記録](design-01/README.md) ／ [全31設計・5実装の影響](design-01/phase-impact.md)。保存済みR1/R2、UV比較16画像・4断面、素材20原本・画像を継承。形・道・支持・C/Jは維持。採用未判定・実機未実施。後続26設計行・実装5セットの更新待ちは全体の完成に数えない。

> **現行の順番とPDFの扱い**：[フェーズ順](phase-sequence.md) ／ [更新・検版ルール](phase-publication.md)。下の資料は既存の採否をたどるための入口で、新構成全体の最新PDF一覧ではない。

[再編後の分冊・検版と残件](rebaseline/README.md) ／ [旧担当からの移管](rebaseline/plan/README.md)

**全体再編を開始する入口**：[全フェーズ再編の作業指示](phase-rebaseline-goal.md) ／ [着手時点の設計・実装対応](phase-rebaseline-audit.md)。現行の採用・未確認の区別は維持する。以下の既存冊子は再編後の新設計PDFではない。

**全フェーズの判定単位は、背景を含む画面全体。** [画面全体の共通レビュー基準](whole-frame-review.md) ／ [今回の通覧結果と他冊の差し替え](owner-reviews/whole-frame-results.md)。各冊の判定票に残す部位別の観察は、一画面の可否を決める根拠として使う。

旧設計01（現行14・地形）は、保存済みR1/R2を使う[64頁比較冊子の固定版](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/275ee748df0e246d8cbbdfe3327de1bdecd5387b/docs/experience-design/design-01/review.pdf)を保存し、再取得後の頁数・SHA-256一致を確認済み。旧49頁・47頁案は不採用の比較履歴。採用済みの道筋・支持面・草花C・根元Jを引き継ぐ。

| 現行の比較候補 | 資料と原本 | 状態 |
|---|---|---|
| 旧設計01（現行14）地形・地表・歩行 / P01-R2 | [64頁比較PDF・固定版](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/275ee748df0e246d8cbbdfe3327de1bdecd5387b/docs/experience-design/design-01/review.pdf) ／ [編集HTML](design-01/review.html) ／ [頁索引](design-01/page-map.json) ／ [R1/R2原本](design-01/README.md#原本) | 前回の全64頁目視検版記録を継承し、PDFを変更せず保存。固定版から再取得して64頁・SHA-256一致を確認済み。[刊行記録](design-01/publication-audit.md) ／ [後続への影響](design-01/phase-impact.md)。設計採用・実機合格は未判定。 |

以下の旧D01担当資料は[旧判定票](owner-reviews/d01.md)と[旧A/Bの全景比較計画](owner-reviews/supplement/d01-blockbench/integrated-scene.md)をたどる履歴。A・Bの部分候補や旧計画の未確認を、上の現行R2資料の所在と混同しない。

| 担当 | 旧担当資料の判定票 | 関連頁・動画 |
|---|---|---|
| D01 地形・植生 | [旧担当資料の判定票](owner-reviews/d01.md) | [保存済み原本](owner-reviews/supplement/d01-blockbench/) ／ [旧全景比較計画](owner-reviews/supplement/d01-blockbench/integrated-scene.md) ／ [49頁版の履歴](owner-reviews/history/d01-a3666fb.pdf) |
| D02 岸・空・水 | [三つの岸と日周](owner-reviews/d02.md#shore-sky) | [6頁 溶岩への給水](owner-reviews/d02.pdf#page=6) ／ [98–105頁](owner-reviews/d02.pdf#page=98) ／ [朝→翌朝](owner-reviews/supplement/d02-sky-shore/coast-day.mp4) ／ [晴天／嵐前](owner-reviews/supplement/d02-sky-shore/coast-front.mp4) |
| D05-V 溶岩 | [3状態・断面・固定地盤](owner-reviews/d05-v.md#surface-r2) | [10–15頁](owner-reviews/d05-v.pdf#page=10) ／ [16頁 火口の支持面を変える別提案](owner-reviews/d05-v.pdf#page=16) ／ [3状態と退路](owner-reviews/supplement/d05-v/surface-r2/lava-states.mp4) |
| 関連図 | [D03 植生](owner-reviews/d03.md) ／ [D05 地質](owner-reviews/d05.md) ／ [D25 地域差](owner-reviews/d25.md) | [D03 3・4・10頁](owner-reviews/d03.pdf#page=3) ／ [D05 3頁、4頁は旧地図](owner-reviews/d05.pdf#page=3) ／ [D25 5頁](owner-reviews/d25.pdf#page=5) |

過去の分冊を固定保存した版は、[D01・旧49頁](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/d2f8f4d652f8d956a5b52073305ae46f631dfa1e)、[D02・105頁](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/5ede35fa11ccc6c487155354a60a03b9b71a92bf)、[D05-V・16頁](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/05e035b9b2eef033c3adda5803823691639119f4)。

三岸、海岸の空と地面、火口と退路は全景に残る課題を[画面別に記録](owner-reviews/whole-frame-results.md)。D05-Vの16頁は個別審議の支持面案。

[統合版91頁の固定履歴](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fcee6951a4ad35d7d0cf866b9ca261633cb41f63/docs/experience-design/phase-02-comparison.pdf) ／ [全91頁と旧判定49項目の移管照合](owner-reviews/coverage.md) ／ [気象・水辺の棚卸し](owner-reviews/d02-inventory.md)

[設計28フェーズ](design-roadmap.md) ／ [実装29フェーズと着手条件](implementation-roadmap.md) ／ [旧IDの対応](old-id-map.md) ／ [開始版 c5462a5](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/c5462a5c455f1a1c4975bf447e396ab374f75813) ／ [D02拡張前のレビュー資料の固定版 cf69a65](https://github.com/mereep11001zzz-sketch/minecraft-liferp/tree/cf69a65d7ecc7b411bbecf3c5b9ac9616399f1e5/docs/experience-design)

| 設計フェーズ | 設計書・比較資料・原本 | どこを判断するか | 収録初版 |
|---|---|---|---|
| D01　地形・地表・植生配置と歩行 | [旧担当資料の判定票](owner-reviews/d01.md) ／ [原本一覧](owner-reviews/supplement/d01-blockbench/) | [旧A/Bの全景比較計画](owner-reviews/supplement/d01-blockbench/integrated-scene.md)。旧計画時点の履歴。現行R2の原本・図・PDFは[設計01](design-01/README.md)へ。 | [保存記録](owner-reviews/supplement/d01-blockbench/work-log.md) ／ [地形Bの保存点](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/7be606c26d4647926c00ab2416d2a46b8acd8bb0) |
| D02　水辺・天候 | [設計書](phase-02.md) ／ [比較PDF](owner-reviews/d02.pdf) ／ [判定票](owner-reviews/d02.md) ／ [風雪に使う木](review-sources/tree-revision/) ／ [海岸の一波](phase-02-wave-source.zip) ／ [気象・水辺](phase-02-nature-source.zip) ／ [断面・比較図](owner-reviews/sources/) | 修正木の風雪、砂／岩の一波、気象の残留と水辺の往復。溶岩との境界は水量と接触点を判定。 | [4bc23b5](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/4bc23b58849f5d193ad6e9cb9dfa58b3701d137d) |
| D03　植物・生育 | [設計書](phase-03.md) ／ [比較PDF](owner-reviews/d03.pdf) ／ [判定票](owner-reviews/d03.md) ／ [樹種・成長の4個体](review-sources/tree-revision/) ／ [比較元の個体](phase-02-tree-source.zip) | マツとハンノキの分岐、同種3個体の成長段階。経年の連続再現は未確認。 | [3044818](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/3044818d6938cd81dd0ace1f9dc013070bdd64c4) |
| D04　動物・生態 | [設計書](phase-04.md) ／ [PDF・7頁](phase-04-comparison.pdf) | 獣の警戒、鳥・魚の行き先、訪花、親子、漁獲を個体の所在で比較。 | [543e322](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/543e3227bc5ad8ee2e8b31f573b7b3fa9544aec4) |
| D05　地質資源・発見・採掘 | [設計書](phase-05.md) ／ [比較PDF](owner-reviews/d05.pdf) ／ [判定票](owner-reviews/d05.md) ／ [地層断面](owner-reviews/sources/owner_figures.py) ／ [固化面](phase-02-volcanic-access-source.zip) | 緻密な露岩・気泡のある岩片・灰層を比べ、採取前後の残量とロットを判定。 | [ce7e060](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/ce7e0603cf518299f40cc3bc9e0dee0d86702761) |
| ↳ D05-V　溶岩の流動と接触 | [設計書](phase-05-volcanic.md) ／ [比較PDF](owner-reviews/d05-v.pdf) ／ [判定票](owner-reviews/d05-v.md) ／ [火山・接触断面](phase-02-volcanic-access-source.zip) | D05の既存の枝。流動・冷却・固化・熱・水接触から固定面を渡す条件を判定。実装側はI07-V。 | D05内 |
| D06　人物生成・キャラメイク | [設計書](phase-06.md) ／ [PDF・5頁](phase-06-comparison.pdf) | **外見は下書き。** 生成・個別編集・確定／取消は比較可。既決人物と採用元画像・素体版の対応待ち。 | [23a1743](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/23a17434c96891d6b3238140d8b7b311cafee3a0) |
| D07　身体の動き・服・持ち物 | [設計書](phase-07.md) ／ [PDF・5頁](phase-07-comparison.pdf) | **着装・全身動作は下書き。** 手・座面・荷の支持は比較可。一人と上着の原本・二体格での実物適合待ち。 | [d6324fe](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/d6324fe67fed4b9f72f4001ebd77354cd9b9a017) |
| D08　操作・モード復帰・知覚フィードバック | [設計書](phase-08.md) ／ [PDF・6頁](phase-08-comparison.pdf) ／ [比較動画](phase-08-motion.mp4) | 木箱に触れて置く／触れる前に中断。押し残し、無音・字幕、照準と視点の復帰。 | [d39f6f3](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/d39f6f3d5785581805dceb754d45d19920d4c543) |
| D09　街区・住居・施設利用 | [設計書](phase-09.md) ／ [比較PDF](owner-reviews/d09.pdf) ／ [判定票](owner-reviews/d09.md) ／ [入口図](owner-reviews/sources/owner_figures.py) ／ [共通街路](phase-02-volcanic-access-source.zip) | 入口から通れる幅と高い別口へ続く歩行経路を判定。 | [96f1ef0](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/96f1ef0c05b15ef99f6168534f63026b50497781) |
| D10　生活時間・家庭・開始背景 | [設計書](phase-10.md) ／ [PDF・5頁](phase-10-comparison.pdf) | 小学生・高校生・大人の開始候補、朝の余裕と遅刻、休息・不在と同じ家の上着。 | [52211ed](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/52211edcae92766e480d1c7850ba176c9f303203) |
| D11　NPCの生活・会話・関係 | [設計書](phase-11.md) ／ [PDF・4頁](phase-11-comparison.pdf) | 校庭の閉鎖を誰が何時に知ったかで行き先が分かれる。変更の聞き返しと承諾を比較。 | [5578cb3](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/5578cb3aa45718a19b8605ab47dbffb3dbb48b83) |
| D12　学校・学び・技能 | [設計書](phase-12.md) ／ [PDF・5頁](phase-12-comparison.pdf) | 途中参加・満席、300 mmの板を測る課題、代講・提出と放課後。 | [e9da85b](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/e9da85bb03c6c5e6529beda24e1d465515d5c2e4) |
| D13　スポーツ・競技 | [設計書](phase-13.md) ／ [PDF・5頁](phase-13-comparison.pdf) | 球の境界と次の担当は比較可。**種目別の全身・用具の等速接触、騎乗装具は下書き。** | [f80bc71](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/f80bc7116f30cfb9015c5abc03bfaeabe886851e) |
| D14　文化・作品・公演 | [設計書](phase-14.md) ／ [PDF・5頁](phase-14-comparison.pdf) ／ [比較動画](phase-14-motion.mp4) | 貸した版画と改版、鍵盤担当だけが離脱する二小節、手札・復電・記事の訂正。 | [7220885](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/7220885054c61b1e16916a1be9fa57760d2dbe09) |
| D15　栽培・飼育・採取の人の作業 | [設計書](phase-15.md) ／ [PDF・4頁](phase-15-comparison.pdf) | 株・個体に誰が手を入れ、次にどの現物を受け取れるか。 | [ac4f0b8](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/ac4f0b85ed3255af83372e998b7565d6c0a7feb5) |
| D16　食材保管・料理 | [設計書](phase-16.md) ／ [PDF・5頁](phase-16-comparison.pdf) | 同じ材料による二工程と取り分。停電した庫内の温度と弁当が変わる順序。 | [d83b89d](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/d83b89da540e7f1d644c6e0e79a73dba5a5f97f4) |
| D17　素材・加工・試作 | [設計書](phase-17.md) ／ [PDF・6頁](phase-17-comparison.pdf) | 1,800 mmの一本と600 mmの三本。壁・棚・端材、別工房での試作を比較。 | [00ca77b](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/00ca77ba027f13b963d04a3a2b30402168307f99) |
| D18　図面・組立・仕立て・改修 | [設計書](phase-18.md) ／ [PDF・5頁](phase-18-comparison.pdf) | 開口と台車、椅子・長椅子、型紙と回収材。**異体格での着姿は下書き。** | [8283bde](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/8283bdeeb6404a2ad7e54b1ffbcb46a3211cecf6) |
| D19　車両・道路交通・整備 | [設計書](phase-19.md) ／ [比較PDF](owner-reviews/d19.pdf) ／ [判定票](owner-reviews/d19.md) ／ [車輪と路面](owner-reviews/sources/owner_figures.py) ／ [共通街路](phase-02-volcanic-access-source.zip) | 左右輪の水深・支持、濡れ・着氷・通行再開を車両条件で判定。 | [5b03628](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/5b036280ca8373fa77cddcdf45aada3c88edc84b) |
| D20　仕事・事業・委任 | [設計書](phase-20.md) ／ [PDF・5頁](phase-20-comparison.pdf) | 部分検収、委任額の境界、旧型保証・共同創業と退職後の引継ぎ。 | [018d67a](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/018d67a29f6a5c6b9005febf7ea8901f887070df) |
| D21　売買・在庫・家計と金融 | [設計書](phase-21.md) ／ [PDF・5頁](phase-21-comparison.pdf) | 最後の一着の試着・取り置き・購入・返品と、家計を分けた事業の返済。 | [0210115](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/021011576367e920f02d3163e3a630bc1063a409) |
| D22　公共交通・物流・地域間移動 | [設計書](phase-22.md) ／ [PDF・5頁](phase-22-comparison.pdf) | 同一車体の折返し、旅客・手荷物と転送。旧工房の静止荷姿を参照。実荷での入庫は未検証。 | [a2c1262](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/a2c12629fac43aaab64071dbf46d843c3a377b59) |
| D23　給排水・電力・通信と復旧 | [設計書](phase-23.md) ／ [比較PDF](owner-reviews/d23.pdf) ／ [判定票](owner-reviews/d23.md) ／ [排水収支](owner-reviews/sources/owner_figures.py) ／ [共通街路](phase-02-volcanic-access-source.zip) | 流入口・下流出口・貯留を追い、閉塞から除去・排水・供用再開までを判定。 | [0a0eb82](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/0a0eb82c3a29d3aa23fb9740fcf093d52138221b) |
| D24　医療・行政・組織・治安と支援 | [設計書](phase-24.md) ／ [PDF・5頁](phase-24-comparison.pdf) | 相談の同意・撤回、傘の返還と供用を比較。**介助の接触・撤回の等速所作は下書き。** | [04c8869](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/04c8869985138af44411adf2dd13b16cec733de7) |
| D25　地域の成り立ち・地区差 | [設計書](phase-25.md) ／ [比較PDF](owner-reviews/d25.pdf) ／ [判定票](owner-reviews/d25.md) ／ [地区・迂回路](phase-02-volcanic-access-source.zip) ／ [地域気象](phase-02-nature-source.zip) | 運航と本人が知った時刻を変え、同じ生徒の登校と帰宅を4条件で判定。 | [9620a36](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/9620a3661a28ea6326835f144aa1c83f98f2f829) |
| D26　季節・経年・転居・世代継承 | [設計書](phase-26.md) ／ [PDF・5頁](phase-26-comparison.pdf) | 剪定・掃除・転居・引退後の所在。**同じ本番モデルを季節前後で撮った見本は下書き。** | [0d214cb](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/0d214cbb30262d3dd94bc4274b16bdb97b8b22fe) |
| D27　マルチプレイ・永続化・規模 | [設計書](phase-27.md) ／ [PDF・4頁](phase-27-comparison.pdf) | 100人の集中／分散は同じ操作列、会話組数・競合・越境は別試験。人数・性能は未計測。 | [a3c8ee4](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/a3c8ee43456b173da1141e50d000fc8c1726416d) |
| D28　LifeRP単体の完成・配布 | [設計書](phase-28.md) ／ [PDF・6頁](phase-28-comparison.pdf) | 旧R4.2の証拠、製品候補の必須・条件枝と更新・切戻しを比較。新候補JARと配布実績は未取得。 | [cf5bbcb](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/cf5bbcb206b1e4c6b139813792dcc7e72e8225c1) |

## 確認を残した箇所

以下は旧担当冊ごとの残件。旧設計01（現行14・地形）の刊行状態は上のR2行、今回引き継ぐ後続26設計行・実装5セットの未反映は[全31+5影響表](design-01/phase-impact.md)を参照する。旧冊の内容をR2地盤へ更新済みとは扱わない。

- D01の見た目は通常目線、側面、見上げと斜面3視点を収録。現行ゲームの足元の帯、歩行中のちらつき、全経路と実機負荷は未確認。
- D02の地域別の季節頻度・現地値、D05-Vの熱と荷重、道路と設備復旧後の通行、D25の実際の待ち時間はそれぞれ担当の判定票へ戻す。

- **原本・見本待ち。** D06・D07は同一人物IDと採用元画像・素体・上着版の対応を照合し、同条件の立像と動作を揃える。D13・D18・D19・D24〜D26は表の該当する動き・外観だけが下書き。D08・D14の動画は音付きの設計見本。ゲームの音・入力遅延・人物の動作は実機で判定する。
- **実機に残すもの。** D19・D22の工房での実荷CARGO-P01の固定、旋回、入庫、荷下ろし、D27の多数参加・同時会話、D28の同一製品候補での導入・移行・切戻しは未検証。数値は『仮値・要計測』、新規案は『採用待ち』。実装・試験・配布の結果は候補版の証拠と合わせて追記する。
