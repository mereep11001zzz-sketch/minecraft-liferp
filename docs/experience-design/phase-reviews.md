# フェーズごとの詳細設計と比較PDF

**D02の今回の判断**　[39頁の比較PDF・見る順](phase-02-comparison.pdf)から、[滝](phase-02-comparison.pdf#page=21)・[下流](phase-02-comparison.pdf#page=24)・[河口](phase-02-comparison.pdf#page=27)・[砂浜](phase-02-comparison.pdf#page=31)・[岩岸](phase-02-comparison.pdf#page=34)の順に、景観と水を別々に比べる。[等速28秒](phase-02-water-motion.mp4) ／ [木3本の同縮尺比較](phase-02-comparison.pdf#page=37) ／ [採用票](phase-02-comparison.pdf#page=38)。すべて採用待ち。

**既存の双岩沢と天候**　 [同じ岸を平水と増水で比べる（2頁）](phase-02-comparison.pdf#page=2) → [断面と足を置く位置（3頁）](phase-02-comparison.pdf#page=3) → [雨の後・雪解けと採用項目（4–7頁）](phase-02-comparison.pdf#page=4)。棚の見え方、接触環の有無、雨・雪の境界を個別に選べる。

**前版の上流から海までの水位比較**は[流域の接続（8頁）](phase-02-comparison.pdf#page=8)から。各場所の通常目線と断面は[滝（9–10頁）](phase-02-comparison.pdf#page=9)、[下流（11–12頁）](phase-02-comparison.pdf#page=11)、[河口（13–14頁）](phase-02-comparison.pdf#page=13)、[砂浜（15–16頁）](phase-02-comparison.pdf#page=15)、[岩岸（17–18頁）](phase-02-comparison.pdf#page=17)。[等速見本（19頁）](phase-02-comparison.pdf#page=19)を見て、[採用票（20頁）](phase-02-comparison.pdf#page=20)で表示・退路を部位ごとに選ぶ。

[前版の20頁・固定版 fadf1fa](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fadf1fa386bdf63e7c1cde2f2cee075cb2a448d8/docs/experience-design/phase-02-comparison.pdf) ／ [同じ版の設計書](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fadf1fa386bdf63e7c1cde2f2cee075cb2a448d8/docs/experience-design/phase-02.md)

D01は既存版を継承した。D02〜D28は設計書27本と比較PDF27本（計171頁）。表のリンクから各組を開く。比較見本は新規案の採用判断用。実ゲーム画像の出所・過去に試した範囲・実機での合格条件は各組に記載した。

[設計28フェーズ](design-roadmap.md) ／ [実装29フェーズと着手条件](implementation-roadmap.md) ／ [旧IDの対応](old-id-map.md) ／ [開始版 c5462a5](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/c5462a5c455f1a1c4975bf447e396ab374f75813) ／ [D02拡張前のレビュー資料の固定版 cf69a65](https://github.com/mereep11001zzz-sketch/minecraft-liferp/tree/cf69a65d7ecc7b411bbecf3c5b9ac9616399f1e5/docs/experience-design)

| 設計フェーズ | 設計書と比較PDF | 判断できること・残る下書き | 収録初版 |
|---|---|---|---|
| D01　地形・地表・植生配置と歩行 | [設計書](phase-01.md) ／ [PDF・12頁](phase-01-comparison.pdf) | 既存の比較。草花C・根元Jは採用済み、岩場などは部位別に採用待ち。 | [c5462a5](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/c5462a5c455f1a1c4975bf447e396ab374f75813) |
| D02　水辺・天候 | [設計書](phase-02.md) ／ [PDF・39頁](phase-02-comparison.pdf) ／ [景観を固定した水の比較動画](phase-02-water-motion.mp4) ／ 前版の等速動画 [滝](phase-02-falls.mp4)・[河口](phase-02-estuary.mp4)・[海岸](phase-02-coast.mp4) | 双岩沢の平水・増水、入水・上陸と雨雪。独立区画では滝の主流、下流の砂州、河口の四水位、砂浜・岩岸の濡れ帯と帰路を選ぶ。未採用の岩が出口幅を変える区間だけ保留。 | [4bc23b5](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/4bc23b58849f5d193ad6e9cb9dfa58b3701d137d) |
| D03　植物・生育 | [設計書](phase-03.md) ／ [PDF・6頁](phase-03-comparison.pdf) | 草花Cの母群と8株の原形、地下の発根・花から幼果・採取後の再訪。 | [3044818](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/3044818d6938cd81dd0ace1f9dc013070bdd64c4) |
| D04　動物・生態 | [設計書](phase-04.md) ／ [PDF・7頁](phase-04-comparison.pdf) | 獣の警戒、鳥・魚の行き先、訪花、親子、漁獲を個体の所在で比較。 | [543e322](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/543e3227bc5ad8ee2e8b31f573b7b3fa9544aec4) |
| D05　地質資源・発見・採掘 | [設計書](phase-05.md) ／ [PDF・6頁](phase-05-comparison.pdf) | 露頭の手掛かり・採跡の断面・二人で最後の一片を採った時の残量。 | [ce7e060](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/ce7e0603cf518299f40cc3bc9e0dee0d86702761) |
| D06　人物生成・キャラメイク | [設計書](phase-06.md) ／ [PDF・5頁](phase-06-comparison.pdf) | **外見は下書き。** 生成・個別編集・確定／取消は比較可。既決人物と採用元画像・素体版の対応待ち。 | [23a1743](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/23a17434c96891d6b3238140d8b7b311cafee3a0) |
| D07　身体の動き・服・持ち物 | [設計書](phase-07.md) ／ [PDF・5頁](phase-07-comparison.pdf) | **着装・全身動作は下書き。** 手・座面・荷の支持は比較可。一人と上着の原本・二体格での実物適合待ち。 | [d6324fe](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/d6324fe67fed4b9f72f4001ebd77354cd9b9a017) |
| D08　操作・モード復帰・知覚フィードバック | [設計書](phase-08.md) ／ [PDF・6頁](phase-08-comparison.pdf) ／ [比較動画](phase-08-motion.mp4) | 木箱に触れて置く／触れる前に中断。押し残し、無音・字幕、照準と視点の復帰。 | [d39f6f3](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/d39f6f3d5785581805dceb754d45d19920d4c543) |
| D09　街区・住居・施設利用 | [設計書](phase-09.md) ／ [PDF・5頁](phase-09-comparison.pdf) | 街路から二棟の使用点へ。戸と荷の干渉、入居・退去と鍵の変化。 | [96f1ef0](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/96f1ef0c05b15ef99f6168534f63026b50497781) |
| D10　生活時間・家庭・開始背景 | [設計書](phase-10.md) ／ [PDF・5頁](phase-10-comparison.pdf) | 小学生・高校生・大人の開始候補、朝の余裕と遅刻、休息・不在と同じ家の上着。 | [52211ed](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/52211edcae92766e480d1c7850ba176c9f303203) |
| D11　NPCの生活・会話・関係 | [設計書](phase-11.md) ／ [PDF・4頁](phase-11-comparison.pdf) | 校庭の閉鎖を誰が何時に知ったかで行き先が分かれる。変更の聞き返しと承諾を比較。 | [5578cb3](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/5578cb3aa45718a19b8605ab47dbffb3dbb48b83) |
| D12　学校・学び・技能 | [設計書](phase-12.md) ／ [PDF・5頁](phase-12-comparison.pdf) | 途中参加・満席、300 mmの板を測る課題、代講・提出と放課後。 | [e9da85b](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/e9da85bb03c6c5e6529beda24e1d465515d5c2e4) |
| D13　スポーツ・競技 | [設計書](phase-13.md) ／ [PDF・5頁](phase-13-comparison.pdf) | 球の境界と次の担当は比較可。**種目別の全身・用具の等速接触、騎乗装具は下書き。** | [f80bc71](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/f80bc7116f30cfb9015c5abc03bfaeabe886851e) |
| D14　文化・作品・公演 | [設計書](phase-14.md) ／ [PDF・5頁](phase-14-comparison.pdf) ／ [比較動画](phase-14-motion.mp4) | 貸した版画と改版、鍵盤担当だけが離脱する二小節、手札・復電・記事の訂正。 | [7220885](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/7220885054c61b1e16916a1be9fa57760d2dbe09) |
| D15　栽培・飼育・採取の人の作業 | [設計書](phase-15.md) ／ [PDF・4頁](phase-15-comparison.pdf) | 株・個体に誰が手を入れ、次にどの現物を受け取れるか。 | [ac4f0b8](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/ac4f0b85ed3255af83372e998b7565d6c0a7feb5) |
| D16　食材保管・料理 | [設計書](phase-16.md) ／ [PDF・5頁](phase-16-comparison.pdf) | 同じ材料による二工程と取り分。停電した庫内の温度と弁当が変わる順序。 | [d83b89d](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/d83b89da540e7f1d644c6e0e79a73dba5a5f97f4) |
| D17　素材・加工・試作 | [設計書](phase-17.md) ／ [PDF・6頁](phase-17-comparison.pdf) | 1,800 mmの一本と600 mmの三本。壁・棚・端材、別工房での試作を比較。 | [00ca77b](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/00ca77ba027f13b963d04a3a2b30402168307f99) |
| D18　図面・組立・仕立て・改修 | [設計書](phase-18.md) ／ [PDF・5頁](phase-18-comparison.pdf) | 開口と台車、椅子・長椅子、型紙と回収材。**異体格での着姿は下書き。** | [8283bde](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/8283bdeeb6404a2ad7e54b1ffbcb46a3211cecf6) |
| D19　車両・道路交通・整備 | [設計書](phase-19.md) ／ [PDF・4頁](phase-19-comparison.pdf) | 旧工房R79-C1と入口・内部の静止断面。**自転車・車の等速試走と積載時の操舵は下書き。** | [5b03628](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/5b036280ca8373fa77cddcdf45aada3c88edc84b) |
| D20　仕事・事業・委任 | [設計書](phase-20.md) ／ [PDF・5頁](phase-20-comparison.pdf) | 部分検収、委任額の境界、旧型保証・共同創業と退職後の引継ぎ。 | [018d67a](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/018d67a29f6a5c6b9005febf7ea8901f887070df) |
| D21　売買・在庫・家計と金融 | [設計書](phase-21.md) ／ [PDF・5頁](phase-21-comparison.pdf) | 最後の一着の試着・取り置き・購入・返品と、家計を分けた事業の返済。 | [0210115](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/021011576367e920f02d3163e3a630bc1063a409) |
| D22　公共交通・物流・地域間移動 | [設計書](phase-22.md) ／ [PDF・5頁](phase-22-comparison.pdf) | 同一車体の折返し、旅客・手荷物と転送。旧工房の静止荷姿を参照。実荷での入庫は未検証。 | [a2c1262](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/a2c12629fac43aaab64071dbf46d843c3a377b59) |
| D23　給排水・電力・通信と復旧 | [設計書](phase-23.md) ／ [PDF・4頁](phase-23-comparison.pdf) | 配管と共同水場の二地区、容器と排水の量、隔離・復電・食材・連絡の時間差。 | [0a0eb82](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/0a0eb82c3a29d3aa23fb9740fcf093d52138221b) |
| D24　医療・行政・組織・治安と支援 | [設計書](phase-24.md) ／ [PDF・5頁](phase-24-comparison.pdf) | 相談の同意・撤回、傘の返還と供用を比較。**介助の接触・撤回の等速所作は下書き。** | [04c8869](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/04c8869985138af44411adf2dd13b16cec733de7) |
| D25　地域の成り立ち・地区差 | [設計書](phase-25.md) ／ [PDF・5頁](phase-25-comparison.pdf) | 学校まで250 m／550 m、橋閉鎖後の迂回。**街路を歩く人の目線での比較は下書き。** | [9620a36](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/9620a3661a28ea6326835f144aa1c83f98f2f829) |
| D26　季節・経年・転居・世代継承 | [設計書](phase-26.md) ／ [PDF・5頁](phase-26-comparison.pdf) | 剪定・掃除・転居・引退後の所在。**同じ本番モデルを季節前後で撮った見本は下書き。** | [0d214cb](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/0d214cbb30262d3dd94bc4274b16bdb97b8b22fe) |
| D27　マルチプレイ・永続化・規模 | [設計書](phase-27.md) ／ [PDF・4頁](phase-27-comparison.pdf) | 100人の集中／分散は同じ操作列、会話組数・競合・越境は別試験。人数・性能は未計測。 | [a3c8ee4](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/a3c8ee43456b173da1141e50d000fc8c1726416d) |
| D28　LifeRP単体の完成・配布 | [設計書](phase-28.md) ／ [PDF・6頁](phase-28-comparison.pdf) | 旧R4.2の証拠、製品候補の必須・条件枝と更新・切戻しを比較。新候補JARと配布実績は未取得。 | [cf5bbcb](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/cf5bbcb206b1e4c6b139813792dcc7e72e8225c1) |

## 中断後に再開するところ

- **固定コミット。** 上の固定版はD02拡張前の全ペアと当時の動画を収録。拡張したD02と等速動画3本は、この一覧と同じコミット内のD02行から開く。『収録初版』はそのフェーズが初めて揃ったコミット。D01の地形・道・草花C・根元Jは既存の採用記録に従い、岩場・葉量等は部位別の判断を引き継ぐ。[D01の採用と未決](design-roadmap.md#resume)
- **次の設計。** D02の棚、入水境界、雨雪の見え方、滝の主流と飛沫、河口の低岸、砂浜・岩岸の帰路について、対象頁・部位・採用／部分採用／差戻し／保留・理由・判定者・日付・固定SHAを記録。選んだ表示を同じ立点に戻して確認する。未採用の岩場が出口幅を左右する区間は保留のまま、採用済みの岸で進める。
- **原本・見本待ち。** D06・D07は同一人物IDと採用元画像・素体・上着版の対応を照合し、同条件の立像と動作を揃える。D13・D18・D19・D24〜D26は表の該当する動き・外観だけが下書き。D08・D14の動画は音付きの設計見本。ゲームの音・入力遅延・人物の動作は実機で判定する。
- **実機に残すもの。** D19・D22の工房での実荷CARGO-P01の固定、旋回、入庫、荷下ろし、D27の多数参加・同時会話、D28の同一製品候補での導入・移行・切戻しは未検証。数値は『仮値・要計測』、新規案は『採用待ち』。実装・試験・配布の結果は候補版の証拠と合わせて追記する。
