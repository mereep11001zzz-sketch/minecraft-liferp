# LifeRP：設計と実装の進行順

> **2026-12-10 設計01：P01-R2・64頁比較PDFは検版済み・GitHub保存と再取得照合済み。** [64頁PDFの固定版](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/275ee748df0e246d8cbbdfe3327de1bdecd5387b/docs/experience-design/design-01/review.pdf) ／ [保存・再取得の記録](design-01/publication-audit.md) [原本・比較PDF・回収記録](design-01/README.md) ／ [全31設計・5実装の影響](design-01/phase-impact.md)。保存済みR1/R2、UV比較16画像・4断面、素材20原本・画像を継承。形・道・支持・C/Jは維持。採用未判定・実機未実施。後続26設計行・実装5セットの更新待ちは全体の完成に数えない。

> **最新版の扱い**：[全フェーズの仕様・PDF・進捗を揃えるルール](phase-publication.md)。どの変更も全フェーズへの影響を確認し、影響先の版が揃うまで全体更新は完了としない。

**このページを進行順の正本とする。設計の最初は01「地形・地表・歩行」。** 順番の番号は既存D/I識別子ではない。既存文書、旧番号、採用・差戻しの記録は保持する。この変更は構成と順序の更新で、個別仕様・造形・実装の採用を意味しない。

[全411要素の台帳](inventory.md) ／ [旧ID対応](old-id-map.md) ／ [既存の採用・レビュー記録](phase-reviews.md) ／ [この構成が引き継ぐ版 `cee0252`](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/cee025246b3b6852bbdfa17b2570a11c55298dc7)

<a id="design-order"></a>
## 設計フェーズ：要素ごとに01から順番に設計する

| 順番 | フェーズ | このフェーズで決める範囲 | 旧資料の入口 |
|---|---|---|---|
| 01 | 地形・地表・歩行 | 尾根、谷、斜面、岩場、土・草・石の境界、道と足場。 | [設計01の資料索引](phase-01-source-index.md)・[D01](design-roadmap.md#d01) |
| 02 | 水域・水辺 | 川、滝、河口、海、水位・流れ・波・泡・飛沫、水たまり、入水・上陸。 | [D02](design-roadmap.md#d02) |
| 03 | 植物・生育 | 樹木、草、花、果樹、作物、水生植物の種類と、発芽・成長・結実・再生。 | [D03](design-roadmap.md#d03) |
| 04 | 動物・生態 | 獣、鳥、魚、虫の種類、姿・動き・生息・行動・繁殖。 | [D04](design-roadmap.md#d04) |
| 05 | 地質・資源 | 石、粘土、砂礫、鉱石の種類・分布、発見・採掘・残量。 | [D05](design-roadmap.md#d05) |
| 06 | 火山・溶岩 | 火山固有の地形、流動・冷却・固化、水と触れた後の変化。 | [D05-V](design-roadmap.md#d05-v) |
| 07 | 空・気候・天候 | 太陽・月・星・雲の動き、地域の天候、風・雨・雪・嵐と積雪・融解。 | [D02](design-roadmap.md#d02) |
| 08 | 植生・林床 | 立地ごとの群落と密度、幹・枝・平面葉、草花、苔・キノコ・落ち葉・倒木・根の見え方と接地。 | [D01](design-roadmap.md#d01)・[D03](design-roadmap.md#d03) |
| 09 | 人物生成・キャラメイク | 年齢・体格・顔・髪・肌、生成・試着・取消。 | [D06](design-roadmap.md#d06) |
| 10 | 身体・服・持ち物 | 姿勢、表情、動作、服の重なり、手・足・物の接点。 | [D07](design-roadmap.md#d07) |
| 11 | 操作・UI・手応え | 照準、入力、表示・音、モード切り替えと復帰。 | [D08](design-roadmap.md#d08) |
| 12 | 街区・住居・施設 | 道路、入口、建物の配置、用途、通行と使い方。 | [D09](design-roadmap.md#d09) |
| 13 | 生活時間・家庭 | 世界時計、生活の始め方、世帯、日課、休息。 | [D10](design-roadmap.md#d10) |
| 14 | NPC・会話・関係 | 目的や気分による行動、発言の受け取り方、対面・電話・メッセージ。 | [D11](design-roadmap.md#d11) |
| 15 | 学校・学習・技能 | 通学、授業、実技、途中参加と習得。 | [D12](design-roadmap.md#d12) |
| 16 | スポーツ・競技 | 種目、用具、ルール、参加・交代・観戦。 | [D13](design-roadmap.md#d13) |
| 17 | 文化・創作・公演 | 作品づくり、展示・演奏、報道・配信。 | [D14](design-roadmap.md#d14) |
| 18 | 栽培・飼育・採取 | 植える、世話をする、採る、任せる、作業結果を引き継ぐ。 | [D15](design-roadmap.md#d15) |
| 19 | 食材保管・料理 | 鮮度、道具、調理、取り分け、保存。 | [D16](design-roadmap.md#d16) |
| 20 | 素材・加工・試作 | 素材の種類・寸法・規格、加工と端材、試作の判定。 | [D17](design-roadmap.md#d17) |
| 21 | 製作・建築・修復 | 家具・服・建物の設計と施工、破損、回収、修理。 | [D18](design-roadmap.md#d18) |
| 22 | 車両・道路交通・整備 | 車種、操作、路面、積載、補給、点検。 | [D19](design-roadmap.md#d19) |
| 23 | 売買・在庫・金融 | 商品、仕入れ、会計、返品、家計・事業のお金。 | [D21](design-roadmap.md#d21) |
| 24 | 仕事・事業・委任 | 就職、創業、分担、発注・検収、任せる範囲。 | [D20](design-roadmap.md#d20) |
| 25 | 公共交通・物流 | バス・鉄道・船・航空、乗継、欠便、配送。 | [D22](design-roadmap.md#d22) |
| 26 | 地域設備 | 給排水・電力・通信、点検と停止・復旧。 | [D23](design-roadmap.md#d23) |
| 27 | 公共サービス | 医療・行政・治安・支援、申請と利用。 | [D24](design-roadmap.md#d24) |
| 28 | 地域の成り立ち | 地形・資源・産業から生まれる街の違いと生活圏。 | [D25](design-roadmap.md#d25) |
| 29 | 季節・経年・継承 | 時間による変化、転居、世代交代、引き継ぐもの。 | [D26](design-roadmap.md#d26) |
| 30 | 多人数・永続化 | 同時操作、共有世界、切断・再参加、負荷と保存。 | [D27](design-roadmap.md#d27) |
| 31 | 配布・更新 | 導入、互換、旧セーブ移行、LifeRP単体で遊べる条件。 | [D28](design-roadmap.md#d28) |

- 01は地盤の形と支持面、02は液体の水・水際、07は空・天候および積雪等の気象条件。01と02は必要な陸水の境界を共有する。06は火山固有の成り立ちと溶岩を担当し、既存の支持面の変更は01へ返す。
- 03は植物の種類と生育、08は野外での造形・配置・接地。草花C・根元Jの採用状態は引き継ぐ。植生だけを先行したり、幹・葉などを別フェーズへ細分化したりしない。
- 共通基準はフェーズに数えない。1ブロック＝1 m、16画素/m、Blockbench Minecraft Style Guide、全景比較の条件は各フェーズに適用する。旧D29の識別・版・時刻・結果の取り決めも共通参照として保持し、必要なフェーズで具体化・検証する。独立した事前工程にはしない。
- 台帳の元IDと既決事項を担当行に対応付け、採用済み・比較候補・未確認を区別する。見た目の判断には、出典の該当写真・図・作品、何を反映したか、同条件の比較画像、編集できる原本を揃える。比較が必要な箇所を模式図だけで合格にしない。画面全体の判定基準は [全景レビュー](whole-frame-review.md) を使う。

<a id="implementation-order"></a>
## 実装フェーズ：設計をつなぎ、遊べる体験でまとめる

| 順番 | フェーズ | できるようにすること | 既存の受入テストID |
|---|---|---|---|
| 01 | 外出して帰る | 人物を作り、自宅から道・水辺・施設を往復する。 | [I01](implementation-roadmap.md#i01) → [I02](implementation-roadmap.md#i02) → [I03](implementation-roadmap.md#i03) → [I08](implementation-roadmap.md#i08) → [I04](implementation-roadmap.md#i04) → [I09](implementation-roadmap.md#i09) |
| 02 | 街で過ごす | 住民と話す、通学する、競技や創作に参加する、買い物する。 | [I10](implementation-roadmap.md#i10) → [I11](implementation-roadmap.md#i11) → [I12](implementation-roadmap.md#i12) → [I13](implementation-roadmap.md#i13) → [I20](implementation-roadmap.md#i20) |
| 03 | 採って作る | 自然を観察し、採取・栽培・飼育・採掘から料理・製作・修理までつなぐ。 | [I05](implementation-roadmap.md#i05) → [I06](implementation-roadmap.md#i06) → [I07](implementation-roadmap.md#i07) → [I07-V](implementation-roadmap.md#i07-v) → [I14](implementation-roadmap.md#i14) → [I15](implementation-roadmap.md#i15) → [I16](implementation-roadmap.md#i16) → [I17](implementation-roadmap.md#i17) → [I18](implementation-roadmap.md#i18) |
| 04 | 働き、地区を行き来する | 仕事を任せ、車や公共交通で移動し、配送・設備・公共サービスを使う。 | [I19](implementation-roadmap.md#i19) → [I21](implementation-roadmap.md#i21) → [I22](implementation-roadmap.md#i22) → [I23](implementation-roadmap.md#i23) → [I24](implementation-roadmap.md#i24) → [I25](implementation-roadmap.md#i25) → [I26](implementation-roadmap.md#i26) |
| 05 | 同じ世界に住み続ける | 季節・転居・多人数・再参加を通し、配布と更新を確認する。 | [I27](implementation-roadmap.md#i27) → [I28](implementation-roadmap.md#i28) → [I29](implementation-roadmap.md#i29) |

**実装への移行条件**：その体験に必要な設計範囲が採用済みで、仕様・原本・比較見本・実機の合否条件を固定コミットから開けること。実装の一覧は設計の進行順と別で、個別の採用前に実装を始めない。ビルドだけでは完了にせず、実際のプレイで判定し、レビュー用のスクリーンショットまたは短いプレイ録画を確認できる状態にする。
