# 設計分冊の目視検版索引

全30冊の物理210頁を、本文130頁と巻末の継承条件80頁に分けて追跡する。各担当が書き出した全頁の描画画像を目視し、文字・表・比較図・余白・ノンブルを点検した。最終版の描画画像と目視済み校正刷りの画素一致も確認した冊がある。表の頁番号は各PDFの先頭を1とする。リンク先で先頭が開いた場合も同じ物理頁へ移動できる。

設計見本・編集画面・ゲームでの観察はそれぞれ出典と判定範囲がある。下表の検版は誌面の確認。見本の採否・計測が必要な場面・再開先は[冊別の固定版と残件](progress.md)、既決部分と旧版の位置付けは[照合表](coverage/baseline.md)を参照する。

## どの頁を見直したか

| 対象 | 照合箇所と処置 |
|---|---|
| D01・2〜5頁 | 同じ道上の目線・無彩色・高所・切断面を照合。道の鋸歯状の材境と長く続く岩面は採用判断が残る候補として扱う。 |
| D02・4頁 | 潮位の一次資料をNOAAの地点別予測表へ更新。4頁を再描画して目視し、他の10頁は先に目視した版と全画素が一致した。 |
| D03・7頁、D07・5頁、D09・5頁 | 枝・袖・戸の原本を開いたBlockbenchの実画面と、設計者が作った比較図の出所を区別した。D03に実画面を追加した。 |
| D11・1〜2頁 | 伝言の到着と、ゆうが15:05に開封して知る時刻を区別した。 |
| D13・1／4頁、D17・1／4頁 | 得点線と球の最後尾、欠損／鋸代の帯を原本・正投影に照らして読み直した。 |
| D19・2／5頁 | 同縮尺の余白断面と、二つの門型を開いた実画面を照合。静止余白と動的な通過条件は別に記録した。 |
| D20・2頁、D22・2頁、D23・2頁 | 材料の二個一組と三製品の結線を修正。乗継不足の注記を到着点から離し、排水量の注記と折線の重なりを直して再描画した。 |

## 機械検査と固定版

PDF固定点は[146d5836](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/146d583621addb6eafb9f6701e1401e7ca5fff85)。固定URLから取得した各PDFの内容をGitの当該ファイルと照合し、96 dpiで全210頁を描画した。版と物理頁数、本文の見出し、ノンブル、埋込リンクと原本、巻末の411要素を個別に検査した。GitHub内の参照先は計375件（同一URLをまとめると375件）。外部出典52 URLは引用先として抽出し、外部の全ページ内容・法的適用・動きの実機妥当性はこのリンク検査の判定範囲に含めていない。[再検査の手順](BUILD.md) ／ [固定URLの検査処理](verify_publication.py) ／ [冊別のハッシュと版](versions.tsv)

## 冊別の物理頁

[D01](#d01) ／ [D02](#d02) ／ [D03](#d03) ／ [D04](#d04) ／ [D05](#d05) ／ [D05-V](#d05-v) ／ [D06](#d06) ／ [D07](#d07) ／ [D08](#d08) ／ [D09](#d09) ／ [D10](#d10) ／ [D11](#d11) ／ [D12](#d12) ／ [D13](#d13) ／ [D14](#d14) ／ [D15](#d15) ／ [D16](#d16) ／ [D17](#d17) ／ [D18](#d18) ／ [D19](#d19) ／ [D20](#d20) ／ [D21](#d21) ／ [D22](#d22) ／ [D23](#d23) ／ [D24](#d24) ／ [D25](#d25) ／ [D26](#d26) ／ [D27](#d27) ／ [D28](#d28) ／ [D29](#d29)

<a id="d01"></a>

## D01　歩く道を保ち、岩棚に土の受け口をつくる

8頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/a172bf3819aafc4e2419da8765661e9035716ebb/docs/experience-design/rebaseline/books/D01/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/coverage/d01.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a172bf3819aafc4e2419da8765661e9035716ebb/docs/experience-design/rebaseline/books/D01/review.pdf#page=1) | 本文・歩く道を保ち、岩棚に土の受け口をつくる | 図版　[new-eye.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/new-eye.jpg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a172bf3819aafc4e2419da8765661e9035716ebb/docs/experience-design/rebaseline/books/D01/review.pdf#page=2) | 本文・道上の目線で同じ場所を比べる | 図版　[a-eye.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/a-eye.jpg) ／ [b-eye.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/b-eye.jpg) ／ [new-eye.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/new-eye.jpg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a172bf3819aafc4e2419da8765661e9035716ebb/docs/experience-design/rebaseline/books/D01/review.pdf#page=3) | 本文・材を消し、棚の下面と斜面の続き方を見る | 図版　[a-clay.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/a-clay.jpg) ／ [b-clay.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/b-clay.jpg) ／ [new-clay.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/new-clay.jpg) |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a172bf3819aafc4e2419da8765661e9035716ebb/docs/experience-design/rebaseline/books/D01/review.pdf#page=4) | 本文・動いた外形を、道・川・林縁へ戻して読む | 図版　[a-high.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/a-high.jpg) ／ [b-high.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/b-high.jpg) ／ [new-high.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/new-high.jpg) ／ [change-eye.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/change-eye.jpg) |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a172bf3819aafc4e2419da8765661e9035716ebb/docs/experience-design/rebaseline/books/D01/review.pdf#page=5) | 本文・切り口に重なりが残っていないか | 図版　[section.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/section.svg) |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a172bf3819aafc4e2419da8765661e9035716ebb/docs/experience-design/rebaseline/books/D01/review.pdf#page=6) | 本文・別の土地では同じ土の置き方を試せるか | 図版　[shore.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/shore.svg) |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a172bf3819aafc4e2419da8765661e9035716ebb/docs/experience-design/rebaseline/books/D01/review.pdf#page=7) | 本文・編集画面と採否の引渡し | 図版　[editor.png](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9fc613b8aaf62dee389bda6e9f9d1630a4f005cf/docs/experience-design/rebaseline/books/D01/editor.png) |
| [8](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a172bf3819aafc4e2419da8765661e9035716ebb/docs/experience-design/rebaseline/books/D01/review.pdf#page=8) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜4／4件。`e-21f58988cf`、`e-275ec75601`、`e-3d1e816c4f`、`e-5a502058d0`。 |

<a id="d02"></a>

## D02　岸に上がれる瞬間と、雨の翌朝

11頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/rebaseline/books/D02/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/rebaseline/coverage/d02.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf#page=1) | 本文・岸に上がれる瞬間と、雨の翌朝 | 図版　[river-after.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-sky-shore/river-after.jpg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf#page=2) | 本文・水面、足裏、支持面を別に読む | 図版　[shore-section.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/rebaseline/books/D02/shore-section.svg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf#page=3) | 本文・片足が出ても、出口を再照会する | 図版　[foot-targets.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-landing/foot-targets.jpg) |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf#page=4) | 本文・三つの岸を、同じ岸の前後で比較する | 図版　[river-before.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-sky-shore/river-before.jpg) ／ [river-after.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-sky-shore/river-after.jpg) ／ [sand-before.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-sky-shore/sand-before.jpg) ／ [sand-after.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-sky-shore/sand-after.jpg) ／ [rock-before.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-sky-shore/rock-before.jpg) ／ [rock-after.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-sky-shore/rock-after.jpg) |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf#page=5) | 本文・朝から翌朝へ、同じ天候が通る | 図版　[weather-clear.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-sky-shore/weather-clear.jpg) ／ [weather-front.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-sky-shore/weather-front.jpg) |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf#page=6) | 本文・雪、薄氷、濡れが残る時間 | 図版　[snow-crops.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-snow/snow-crops.jpg) ／ [post-ice.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3394c80ac32d533275fc9cc5ea4951e5fb37624e/docs/experience-design/owner-reviews/supplement/d02-ice/post-ice.jpg) |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf#page=7) | 本文・雨が止んだ後の水を勘定する | 中断境界と遠方化 ／ 表「検算用入力（m³）・独立した一区間で照合する値」 |
| [8](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf#page=8) | 本文・引き渡す版と判定票 | 設計候補としてレビューする条件 ／ 表「受取先・共有する値と版・合格を観察する場面」 |
| [9](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf#page=9) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／15件。`e-7f50d497e5`、`e-8ce623e119`、`e-975e6faa7f`、`e-bb0b6fcd3a`、`e-e493d31225`。 |
| [10](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf#page=10) | 巻末・引き継ぐ要素の判定条件 | 台帳 6〜10／15件。`e-02c5e99301`、`e-216d0985b5`、`e-366d06c833`、`e-95a6109d1d`、`e-96e89d7748`。 |
| [11](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/146d583621addb6eafb9f6701e1401e7ca5fff85/docs/experience-design/rebaseline/books/D02/review.pdf#page=11) | 巻末・引き継ぐ要素の判定条件 | 台帳 11〜15／15件。`e-3c5ecf67dc`、`e-95fc09273e`、`e-c04cfcc461`、`e-f530f46a3c`、`e-fb8b277984`。 |

<a id="d03"></a>

## D03　植物を同じ株で見に戻る

8頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/b4db1bc6df2a2f64517112a6ecdb505cbc2b4370/docs/experience-design/rebaseline/books/D03/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/76b7c720fe3676d4bec26a922909ad98dc2a8563/docs/experience-design/rebaseline/books/D03/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/76b7c720fe3676d4bec26a922909ad98dc2a8563/docs/experience-design/rebaseline/coverage/d03.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/b4db1bc6df2a2f64517112a6ecdb505cbc2b4370/docs/experience-design/rebaseline/books/D03/review.pdf#page=1) | 本文・植物を同じ株で見に戻る | 図版　[d03-species.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/76b7c720fe3676d4bec26a922909ad98dc2a8563/docs/experience-design/review-sources/tree-revision/d03-species.jpg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/b4db1bc6df2a2f64517112a6ecdb505cbc2b4370/docs/experience-design/rebaseline/books/D03/review.pdf#page=2) | 本文・樹齢の違いを一本の履歴と区別する | 図版　[age.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/76b7c720fe3676d4bec26a922909ad98dc2a8563/docs/experience-design/owner-reviews/supplement/shared-views/age.jpg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/b4db1bc6df2a2f64517112a6ecdb505cbc2b4370/docs/experience-design/rebaseline/books/D03/review.pdf#page=3) | 本文・地盤が渡す場所と植物が使う水 | 水の帳尻を根域ごとに合わせる ／ 表「同じ縮尺で追う範囲・受領・判定の責任」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/b4db1bc6df2a2f64517112a6ecdb505cbc2b4370/docs/experience-design/rebaseline/books/D03/review.pdf#page=4) | 本文・葉が増える時と子株が生まれる時 | 図版　[runner.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/76b7c720fe3676d4bec26a922909ad98dc2a8563/docs/experience-design/rebaseline/books/D03/runner.svg) |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/b4db1bc6df2a2f64517112a6ecdb505cbc2b4370/docs/experience-design/rebaseline/books/D03/review.pdf#page=5) | 本文・受粉と結実を同じ花で照合する | 図版　[fruit.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/76b7c720fe3676d4bec26a922909ad98dc2a8563/docs/experience-design/rebaseline/books/D03/fruit.svg) |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/b4db1bc6df2a2f64517112a6ecdb505cbc2b4370/docs/experience-design/rebaseline/books/D03/review.pdf#page=6) | 本文・採った量と次の季節を引き渡す | 図版　[branch-front.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/76b7c720fe3676d4bec26a922909ad98dc2a8563/docs/experience-design/rebaseline/books/D03/branch-front.svg) |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/b4db1bc6df2a2f64517112a6ecdb505cbc2b4370/docs/experience-design/rebaseline/books/D03/review.pdf#page=7) | 本文・離れても同じ株に戻れるか | 図版　[blockbench.png](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/76b7c720fe3676d4bec26a922909ad98dc2a8563/docs/experience-design/rebaseline/books/D03/blockbench.png) |
| [8](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/b4db1bc6df2a2f64517112a6ecdb505cbc2b4370/docs/experience-design/rebaseline/books/D03/review.pdf#page=8) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜3／3件。`e-10951399c3`、`e-856853eb6a`、`e-f91bd47089`。 |

<a id="d04"></a>

## D04　どの岸に、どの一尾が残るか

5頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5957e7e1bbeebb9d3f8315efc6ced9a36f316678/docs/experience-design/rebaseline/books/D04/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/a262e168c1ec23c8a6afec64cdfcb1e5b8b5478f/docs/experience-design/rebaseline/books/D04/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/a262e168c1ec23c8a6afec64cdfcb1e5b8b5478f/docs/experience-design/rebaseline/coverage/d04.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/5957e7e1bbeebb9d3f8315efc6ced9a36f316678/docs/experience-design/rebaseline/books/D04/review.pdf#page=1) | 本文・どの岸に、どの一尾が残るか | 図版　[passage.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/a262e168c1ec23c8a6afec64cdfcb1e5b8b5478f/docs/experience-design/rebaseline/books/D04/passage.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/5957e7e1bbeebb9d3f8315efc6ced9a36f316678/docs/experience-design/rebaseline/books/D04/review.pdf#page=2) | 本文・水柱と支持を先に照合する | 表「観察対象・進める条件と見える反応・手掛かりが消えたとき」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/5957e7e1bbeebb9d3f8315efc6ced9a36f316678/docs/experience-design/rebaseline/books/D04/review.pdf#page=3) | 本文・水中3尾、箱は空から始める | 群れ・出生・預かり ／ 表「時点・水域／箱・中断と復帰の見え方」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/5957e7e1bbeebb9d3f8315efc6ced9a36f316678/docs/experience-design/rebaseline/books/D04/review.pdf#page=4) | 本文・採否を分ける再訪試験 | 表「独立の判定・通す条件・差し戻す結果」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/5957e7e1bbeebb9d3f8315efc6ced9a36f316678/docs/experience-design/rebaseline/books/D04/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／5件。`e-17e8ea30ba`、`e-6681bf0ffd`、`e-b674bdf45b`、`e-c147afc51b`、`e-cf94826857`。 |

<a id="d05"></a>

## D05　露頭に残る量、工房へ渡る量

4頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/c4b876e7a848b38e6dfe7aacd11b4b3f1827c805/docs/experience-design/rebaseline/books/D05/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/0b4e858443eb81fc9eaf1753a219a9a7a9ffe635/docs/experience-design/rebaseline/books/D05/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/0b4e858443eb81fc9eaf1753a219a9a7a9ffe635/docs/experience-design/rebaseline/coverage/d05.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c4b876e7a848b38e6dfe7aacd11b4b3f1827c805/docs/experience-design/rebaseline/books/D05/review.pdf#page=1) | 本文・露頭に残る量、工房へ渡る量 | 図版　[seam.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/0b4e858443eb81fc9eaf1753a219a9a7a9ffe635/docs/experience-design/rebaseline/books/D05/seam.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c4b876e7a848b38e6dfe7aacd11b4b3f1827c805/docs/experience-design/rebaseline/books/D05/review.pdf#page=2) | 本文・見える層から材を選ぶ | 図版　[d05-layers.png](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/0b4e858443eb81fc9eaf1753a219a9a7a9ffe635/docs/experience-design/owner-reviews/figures/d05-layers.png) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c4b876e7a848b38e6dfe7aacd11b4b3f1827c805/docs/experience-design/rebaseline/books/D05/review.pdf#page=3) | 本文・最後の1片と受け箱を再照会する | 表「操作・中断前後の観察・正本で照合する量」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c4b876e7a848b38e6dfe7aacd11b4b3f1827c805/docs/experience-design/rebaseline/books/D05/review.pdf#page=4) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜2／2件。`e-76cb58804e`、`e-b902247830`。 |

<a id="d05-v"></a>

## D05-V　暗くなった表面から、何を判断できるか

4頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/32343b67a43b85067e3ceaf4ac8b7700b1b74448/docs/experience-design/rebaseline/books/D05-V/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8df6e94b8cc7f409fa29b0c968bd7b5c2c47c64a/docs/experience-design/rebaseline/books/D05-V/book.html)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/32343b67a43b85067e3ceaf4ac8b7700b1b74448/docs/experience-design/rebaseline/books/D05-V/review.pdf#page=1) | 本文・暗くなった表面から、何を判断できるか | 図版　[stages-off.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8df6e94b8cc7f409fa29b0c968bd7b5c2c47c64a/docs/experience-design/owner-reviews/supplement/d05-v/surface-r2/stages-off.jpg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/32343b67a43b85067e3ceaf4ac8b7700b1b74448/docs/experience-design/rebaseline/books/D05-V/review.pdf#page=2) | 本文・西棚から横断線Dを見る | 図版　[cuts.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8df6e94b8cc7f409fa29b0c968bd7b5c2c47c64a/docs/experience-design/rebaseline/books/D05-V/cuts.svg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/32343b67a43b85067e3ceaf4ac8b7700b1b74448/docs/experience-design/rebaseline/books/D05-V/review.pdf#page=3) | 本文・水が来た区間と保存の境 | 図版　[contact-pair.jpg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8df6e94b8cc7f409fa29b0c968bd7b5c2c47c64a/docs/experience-design/owner-reviews/supplement/d05-v/surface-r2/contact-pair.jpg) |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/32343b67a43b85067e3ceaf4ac8b7700b1b74448/docs/experience-design/rebaseline/books/D05-V/review.pdf#page=4) | 本文・実演と照らして採否を記録する | 採用判断の条件 |

<a id="d06"></a>

## D06　同じ住民の顔を、どこまで試せるか

7頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/ebfd8a17741842457ac9cbb7c41b107d5ff73ca9/docs/experience-design/rebaseline/books/D06/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8928953baa7bee2ee8cada5e74d314a11667267a/docs/experience-design/rebaseline/books/D06/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8928953baa7bee2ee8cada5e74d314a11667267a/docs/experience-design/rebaseline/coverage/d06.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/ebfd8a17741842457ac9cbb7c41b107d5ff73ca9/docs/experience-design/rebaseline/books/D06/review.pdf#page=1) | 本文・同じ住民の顔を、どこまで試せるか | 図版　[parts.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8928953baa7bee2ee8cada5e74d314a11667267a/docs/experience-design/rebaseline/books/D06/parts.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/ebfd8a17741842457ac9cbb7c41b107d5ff73ca9/docs/experience-design/rebaseline/books/D06/review.pdf#page=2) | 本文・他の部位を保ったまま、試して戻す | 見え方と寸法 ／ 表「入力・本人・他人が読むもの・確定側で照合」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/ebfd8a17741842457ac9cbb7c41b107d5ff73ca9/docs/experience-design/rebaseline/books/D06/review.pdf#page=3) | 本文・一つの人物IDに、どの原本を結ぶか | 現行原本を受け取ったら |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/ebfd8a17741842457ac9cbb7c41b107d5ff73ca9/docs/experience-design/rebaseline/books/D06/review.pdf#page=4) | 本文・受理前後で同じ人に戻れるか | 引渡しと次の一手 ／ 表「判定する部位・入力・合格とする観察」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/ebfd8a17741842457ac9cbb7c41b107d5ff73ca9/docs/experience-design/rebaseline/books/D06/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／16件。`e-1a3cd6e990`、`e-623291b641`、`e-bc982aed8f`、`e-ce867f1660`、`e-e24d0b92b2`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/ebfd8a17741842457ac9cbb7c41b107d5ff73ca9/docs/experience-design/rebaseline/books/D06/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 6〜10／16件。`e-26fde382b4`、`e-45a21def46`、`e-4be0f2ca90`、`e-b30913fc40`、`e-bf49083987`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/ebfd8a17741842457ac9cbb7c41b107d5ff73ca9/docs/experience-design/rebaseline/books/D06/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 11〜16／16件。`NEW-P03`、`NEW-P05`、`e-1d9b249e59`、`e-53e68fbd8e`、`e-83936ee0eb`、`e-abaca88402`。 |

<a id="d07"></a>

## D07　腕を曲げるとき、袖はどこを追うか

11頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5f5c5bce988132179af72e367b6d0b2bd24f199b/docs/experience-design/rebaseline/books/D07/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5f5c5bce988132179af72e367b6d0b2bd24f199b/docs/experience-design/rebaseline/coverage/d07.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf#page=1) | 本文・腕を曲げるとき、袖はどこを追うか | 図版　[sleeve.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5f5c5bce988132179af72e367b6d0b2bd24f199b/docs/experience-design/rebaseline/books/D07/sleeve.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf#page=2) | 本文・試験治具を曲げ、ずれを数える | 服と髪に適用するとき ／ 表「角度と時刻・腕軸と袖軸が同じA・ずらしたBの袖口中心と正しい位置の差」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf#page=3) | 本文・腰・足・荷の支持を確定する瞬間 | 表「操作・確認前・接触成立後／失敗時の戻り」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf#page=4) | 本文・上着と素体を同じ版で受け渡す | 部位単位の合格条件 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf#page=5) | 本文・編集画面で、実際の袖のずれを見る | 図版　[editor-at-1s.png](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5f5c5bce988132179af72e367b6d0b2bd24f199b/docs/experience-design/rebaseline/books/D07/editor-at-1s.png) |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／33件。`e-01b82eeca2`、`e-200ed22b69`、`e-35b86ad1c6`、`e-3e5d576694`、`e-82139ef0fe`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 6〜11／33件。`e-156bcfbd4c`、`e-3230fb68c3`、`e-796c98ba5f`、`e-7a88269530`、`e-d0b73f4e55`、`e-e607dcac9f`。 |
| [8](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf#page=8) | 巻末・引き継ぐ要素の判定条件 | 台帳 12〜16／33件。`e-077e4a9d68`、`e-5bfac3abeb`、`e-835a08b67c`、`e-85a2205492`、`e-b144ea04d6`。 |
| [9](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf#page=9) | 巻末・引き継ぐ要素の判定条件 | 台帳 17〜22／33件。`e-280a38babe`、`e-3b4614b6e4`、`e-ba6c465112`、`e-bb8d96e13e`、`e-d4681055d6`、`e-fd1bfbe7d8`。 |
| [10](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf#page=10) | 巻末・引き継ぐ要素の判定条件 | 台帳 23〜27／33件。`e-1693751c40`、`e-190f14ac69`、`e-6e88b0d4fc`、`e-b272373db2`、`e-b9ddff1700`。 |
| [11](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/94a5c1ada8ea665b1a1ce2e3d991107d0dc8f0fb/docs/experience-design/rebaseline/books/D07/review.pdf#page=11) | 巻末・引き継ぐ要素の判定条件 | 台帳 28〜33／33件。`NEW-P04`、`NEW-P06`、`NEW-R03`、`e-3ff413e258`、`e-4655d11738`、`e-72de0779d9`。 |

<a id="d08"></a>

## D08　戻った瞬間のクリックは誰が使うか

8頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/a605d0a203cbb5c5885973ef1649398101eda010/docs/experience-design/rebaseline/books/D08/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/c3ef7a34f2d8f433bf64f1bbd9fe0ecf70ea6570/docs/experience-design/rebaseline/books/D08/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/c3ef7a34f2d8f433bf64f1bbd9fe0ecf70ea6570/docs/experience-design/rebaseline/coverage/d08.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a605d0a203cbb5c5885973ef1649398101eda010/docs/experience-design/rebaseline/books/D08/review.pdf#page=1) | 本文・戻った瞬間のクリックは誰が使うか | 図版　[mode.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/c3ef7a34f2d8f433bf64f1bbd9fe0ecf70ea6570/docs/experience-design/rebaseline/books/D08/mode.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a605d0a203cbb5c5885973ef1649398101eda010/docs/experience-design/rebaseline/books/D08/review.pdf#page=2) | 本文・切替は、対象・照準・手を組にして返す | 同じ番号で照合する区間 ／ 表「場面・入力を持つ先・操作・中断・再開で照合する状態」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a605d0a203cbb5c5885973ef1649398101eda010/docs/experience-design/rebaseline/books/D08/review.pdf#page=3) | 本文・「届いた」と「置けた」を、無音でも読む | 表「時点・音と字幕を読む条件・無音・LOW・キー再割当」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a605d0a203cbb5c5885973ef1649398101eda010/docs/experience-design/rebaseline/books/D08/review.pdf#page=4) | 本文・最後の箱を二人が同時に狙う | 次の一手 ／ 表「判定する部位・入力・合格とする観察」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a605d0a203cbb5c5885973ef1649398101eda010/docs/experience-design/rebaseline/books/D08/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／23件。`e-31e18d0aa5`、`e-5db2f8d59f`、`e-6d10c5feea`、`e-9dbda017ce`、`e-e838e8c8c2`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a605d0a203cbb5c5885973ef1649398101eda010/docs/experience-design/rebaseline/books/D08/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 6〜11／23件。`e-35fe3be1fc`、`e-872caa564e`、`e-8f5cc61628`、`e-9e732bb80a`、`e-a3597bdbf2`、`e-b83e326ff6`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a605d0a203cbb5c5885973ef1649398101eda010/docs/experience-design/rebaseline/books/D08/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 12〜17／23件。`e-4253d102ba`、`e-567026f00c`、`e-92ba0d13c9`、`e-98c1d91b8f`、`e-b3b957dedf`、`e-cd83b6e9db`。 |
| [8](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a605d0a203cbb5c5885973ef1649398101eda010/docs/experience-design/rebaseline/books/D08/review.pdf#page=8) | 巻末・引き継ぐ要素の判定条件 | 台帳 18〜23／23件。`NEW-R01`、`NEW-R02`、`NEW-R16`、`NEW-R17`、`NEW-R18`、`e-86c7e332fd`。 |

<a id="d09"></a>

## D09　家に入れた人の後ろで、荷が止まる

7頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/f68954dae833038b263d3712d51f2844ba954864/docs/experience-design/rebaseline/books/D09/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/1a4887b9dc539cb83084e729ffe445048b388ba3/docs/experience-design/rebaseline/books/D09/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/1a4887b9dc539cb83084e729ffe445048b388ba3/docs/experience-design/rebaseline/coverage/d09.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f68954dae833038b263d3712d51f2844ba954864/docs/experience-design/rebaseline/books/D09/review.pdf#page=1) | 本文・家に入れた人の後ろで、荷が止まる | 図版　[threshold.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/1a4887b9dc539cb83084e729ffe445048b388ba3/docs/experience-design/rebaseline/books/D09/threshold.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f68954dae833038b263d3712d51f2844ba954864/docs/experience-design/rebaseline/books/D09/review.pdf#page=2) | 本文・戸の面から戸当たりまでを測る | 表「通るもの・必要な断面（左右余裕各0.05 m）・残る幅」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f68954dae833038b263d3712d51f2844ba954864/docs/experience-design/rebaseline/books/D09/review.pdf#page=3) | 本文・街路・入口・室内を往復する | 図版　[routes.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/1a4887b9dc539cb83084e729ffe445048b388ba3/docs/experience-design/rebaseline/books/D09/routes.svg) |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f68954dae833038b263d3712d51f2844ba954864/docs/experience-design/rebaseline/books/D09/review.pdf#page=4) | 本文・鍵の失効後に、どちら側へ戻るか | 表「判定する部位・入力・合格とする観察」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f68954dae833038b263d3712d51f2844ba954864/docs/experience-design/rebaseline/books/D09/review.pdf#page=5) | 本文・編集画面で、開いた戸の厚みを測る | 図版　[editor-at-1s.png](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/1a4887b9dc539cb83084e729ffe445048b388ba3/docs/experience-design/rebaseline/books/D09/editor-at-1s.png) |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f68954dae833038b263d3712d51f2844ba954864/docs/experience-design/rebaseline/books/D09/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜4／9件。`e-1701af4ec8`、`e-731a446b73`、`e-8503dfb139`、`e-8ec441dd8a`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f68954dae833038b263d3712d51f2844ba954864/docs/experience-design/rebaseline/books/D09/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 5〜9／9件。`e-25a8c7b258`、`e-2cc93c2ccb`、`e-37190637b7`、`e-44bae608ab`、`e-90a4e13229`。 |

<a id="d10"></a>

## D10　家を出て、同じ時計で学校へ着く

8頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fa834799cc11aeb3de11832e2a001a70311b9acc/docs/experience-design/rebaseline/books/D10/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/968ad8127bb17615fd64ebbdc41f292ab224896a/docs/experience-design/rebaseline/books/D10/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/968ad8127bb17615fd64ebbdc41f292ab224896a/docs/experience-design/rebaseline/coverage/d10.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/fa834799cc11aeb3de11832e2a001a70311b9acc/docs/experience-design/rebaseline/books/D10/review.pdf#page=1) | 本文・家を出て、同じ時計で学校へ着く | 図版　[morning.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/968ad8127bb17615fd64ebbdc41f292ab224896a/docs/experience-design/rebaseline/books/D10/morning.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/fa834799cc11aeb3de11832e2a001a70311b9acc/docs/experience-design/rebaseline/books/D10/review.pdf#page=2) | 本文・本人を選ぶと、どの鍵と予定を引き受けるか | 予約の境目 ／ 表「候補カードの例・本人が利用できる物・場所・始めたあとで選べる一日」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/fa834799cc11aeb3de11832e2a001a70311b9acc/docs/experience-design/rebaseline/books/D10/review.pdf#page=3) | 本文・夕方に干した上着は、翌朝どこにあるか | 朝の結果と接続する ／ 表「同じ18:00の状態・本人・家族・現物がすること・翌回の照合」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/fa834799cc11aeb3de11832e2a001a70311b9acc/docs/experience-design/rebaseline/books/D10/review.pdf#page=4) | 本文・時計と家事81を保存して読み直す | 合格条件と次の一手 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/fa834799cc11aeb3de11832e2a001a70311b9acc/docs/experience-design/rebaseline/books/D10/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／23件。`e-46fe45524e`、`e-4b8a716d45`、`e-76c96d637a`、`e-9ca2ae3328`、`e-e516996d59`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/fa834799cc11aeb3de11832e2a001a70311b9acc/docs/experience-design/rebaseline/books/D10/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 6〜11／23件。`e-161004c7b6`、`e-587b1f7aee`、`e-911de8269c`、`e-982a9bfe8c`、`e-985bc9dbb3`、`e-e6e2c8b597`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/fa834799cc11aeb3de11832e2a001a70311b9acc/docs/experience-design/rebaseline/books/D10/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 12〜17／23件。`e-0e788b612f`、`e-12834f7cde`、`e-299d7b4fc9`、`e-34194fabea`、`e-379e680e6d`、`e-5a0791e123`。 |
| [8](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/fa834799cc11aeb3de11832e2a001a70311b9acc/docs/experience-design/rebaseline/books/D10/review.pdf#page=8) | 巻末・引き継ぐ要素の判定条件 | 台帳 18〜23／23件。`NEW-P01`、`NEW-P02`、`NEW-R15`、`NEW-W01`、`NEW-W13`、`e-d197a862c9`。 |

<a id="d11"></a>

## D11　届いた伝言で、誰の行き先が変わるか

10頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/a8f61b5e2eb53a3ce4b99a6b08a1ab382b89c49a/docs/experience-design/rebaseline/books/D11/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/abb666af35cef551effabf08a92819c7b4445f57/docs/experience-design/rebaseline/books/D11/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/abb666af35cef551effabf08a92819c7b4445f57/docs/experience-design/rebaseline/coverage/d11.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a8f61b5e2eb53a3ce4b99a6b08a1ab382b89c49a/docs/experience-design/rebaseline/books/D11/review.pdf#page=1) | 本文・届いた伝言で、誰の行き先が変わるか | 図版　[knowledge.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/abb666af35cef551effabf08a92819c7b4445f57/docs/experience-design/rebaseline/books/D11/knowledge.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a8f61b5e2eb53a3ce4b99a6b08a1ab382b89c49a/docs/experience-design/rebaseline/books/D11/review.pdf#page=2) | 本文・「届いた」「分かった」「行く」を分ける | 文字・電話・対面の聞き返し ／ 表「正本・この入力で増えるもの・別の正本へ渡すもの」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a8f61b5e2eb53a3ce4b99a6b08a1ab382b89c49a/docs/experience-design/rebaseline/books/D11/review.pdf#page=3) | 本文・閉じた校庭から、自分で次を選ぶ | 表「変える条件・さきが知る根拠・行動・再評価を起こす出来事」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a8f61b5e2eb53a3ce4b99a6b08a1ab382b89c49a/docs/experience-design/rebaseline/books/D11/review.pdf#page=4) | 本文・16時から再開しても、約束は一組 | 合格条件と次の一手 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a8f61b5e2eb53a3ce4b99a6b08a1ab382b89c49a/docs/experience-design/rebaseline/books/D11/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／34件。`e-48951de6bd`、`e-63b10e3713`、`e-7c99202cb2`、`e-e97fc1567e`、`e-ee56d33364`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a8f61b5e2eb53a3ce4b99a6b08a1ab382b89c49a/docs/experience-design/rebaseline/books/D11/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 6〜11／34件。`e-37ace8d0a8`、`e-5cb27c6463`、`e-7c87d5ed72`、`e-b2c15b8daf`、`e-f79baed82f`、`e-f8b5b736b8`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a8f61b5e2eb53a3ce4b99a6b08a1ab382b89c49a/docs/experience-design/rebaseline/books/D11/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 12〜17／34件。`e-05edd5825c`、`e-0be0b2c74a`、`e-0fc0a9aaf1`、`e-4ce68d99a4`、`e-7fa917379a`、`e-e5a72489b2`。 |
| [8](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a8f61b5e2eb53a3ce4b99a6b08a1ab382b89c49a/docs/experience-design/rebaseline/books/D11/review.pdf#page=8) | 巻末・引き継ぐ要素の判定条件 | 台帳 18〜22／34件。`e-4436fd9f3d`、`e-4b1477b812`、`e-65fc56ef73`、`e-dca0bfcc30`、`e-eff4881a09`。 |
| [9](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a8f61b5e2eb53a3ce4b99a6b08a1ab382b89c49a/docs/experience-design/rebaseline/books/D11/review.pdf#page=9) | 巻末・引き継ぐ要素の判定条件 | 台帳 23〜28／34件。`NEW-P07`、`e-005f93fd22`、`e-433104e17a`、`e-4e586c6fbf`、`e-5e1eaf0286`、`e-fb3a46392b`。 |
| [10](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/a8f61b5e2eb53a3ce4b99a6b08a1ab382b89c49a/docs/experience-design/rebaseline/books/D11/review.pdf#page=10) | 巻末・引き継ぐ要素の判定条件 | 台帳 29〜34／34件。`NEW-P08`、`NEW-P09`、`NEW-P10`、`NEW-P11`、`NEW-P12`、`NEW-P24`。 |

<a id="d12"></a>

## D12　学校に遅れても、学びの続きを選べる

6頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5b18449b700c4eff296cdd4e2966219284919b82/docs/experience-design/rebaseline/books/D12/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9a0f8e09f495f1d8cc87c69e6c86f35fab35eb3b/docs/experience-design/rebaseline/books/D12/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9a0f8e09f495f1d8cc87c69e6c86f35fab35eb3b/docs/experience-design/rebaseline/coverage/d12.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/5b18449b700c4eff296cdd4e2966219284919b82/docs/experience-design/rebaseline/books/D12/review.pdf#page=1) | 本文・学校に遅れても、学びの続きを選べる | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9a0f8e09f495f1d8cc87c69e6c86f35fab35eb3b/docs/experience-design/rebaseline/books/D12/comparison.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/5b18449b700c4eff296cdd4e2966219284919b82/docs/experience-design/rebaseline/books/D12/review.pdf#page=2) | 本文・基準端を入れ替えた課題 | 根拠と見本の出所 ／ 表「場面・条件・プレイヤー・NPCに返る結果」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/5b18449b700c4eff296cdd4e2966219284919b82/docs/experience-design/rebaseline/books/D12/review.pdf#page=3) | 本文・担当が替わったあとを判定する | 表「観察する試行・採用判断に必要な記録」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/5b18449b700c4eff296cdd4e2966219284919b82/docs/experience-design/rebaseline/books/D12/review.pdf#page=4) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜4／14件。`e-782e17d304`、`e-9ea537dbc2`、`e-b992f0435e`、`e-e43b5c147d`。 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/5b18449b700c4eff296cdd4e2966219284919b82/docs/experience-design/rebaseline/books/D12/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 5〜9／14件。`e-0f18225b47`、`e-561129749a`、`e-62ec0ab86e`、`e-631b1b49c8`、`e-e0c306d68b`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/5b18449b700c4eff296cdd4e2966219284919b82/docs/experience-design/rebaseline/books/D12/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 10〜14／14件。`NEW-P13`、`NEW-P14`、`NEW-P15`、`NEW-P16`、`NEW-P17`。 |

<a id="d13"></a>

## D13　球が境界を越えた瞬間を共有する

8頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/d214daf7d0170d6e2c40b1c181023d3b730b9a89/docs/experience-design/rebaseline/books/D13/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/87747455b9595383fd43edd783d13d4b597de215/docs/experience-design/rebaseline/books/D13/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/87747455b9595383fd43edd783d13d4b597de215/docs/experience-design/rebaseline/coverage/d13.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/d214daf7d0170d6e2c40b1c181023d3b730b9a89/docs/experience-design/rebaseline/books/D13/review.pdf#page=1) | 本文・球が境界を越えた瞬間を共有する | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/87747455b9595383fd43edd783d13d4b597de215/docs/experience-design/rebaseline/books/D13/comparison.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/d214daf7d0170d6e2c40b1c181023d3b730b9a89/docs/experience-design/rebaseline/books/D13/review.pdf#page=2) | 本文・得点・再開の境界 | 根拠と見本の出所 ／ 表「場面・条件・プレイヤー・NPCに返る結果」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/d214daf7d0170d6e2c40b1c181023d3b730b9a89/docs/experience-design/rebaseline/books/D13/review.pdf#page=3) | 本文・担当が替わったあとを判定する | 表「観察する試行・採用判断に必要な記録」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/d214daf7d0170d6e2c40b1c181023d3b730b9a89/docs/experience-design/rebaseline/books/D13/review.pdf#page=4) | 本文・試験球を原本と等速で追う | 図版　[model-view.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/87747455b9595383fd43edd783d13d4b597de215/docs/experience-design/rebaseline/books/D13/model-view.svg) |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/d214daf7d0170d6e2c40b1c181023d3b730b9a89/docs/experience-design/rebaseline/books/D13/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜4／19件。`e-58e4fd8daa`、`e-9d43fb6ff1`、`e-cf17d02f1a`、`e-d8d0dc6042`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/d214daf7d0170d6e2c40b1c181023d3b730b9a89/docs/experience-design/rebaseline/books/D13/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 5〜9／19件。`e-097ac15763`、`e-43750020e2`、`e-b08b6b35d0`、`e-d0f3fff024`、`e-ed0dc0dcd4`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/d214daf7d0170d6e2c40b1c181023d3b730b9a89/docs/experience-design/rebaseline/books/D13/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 10〜14／19件。`e-7e7f74a3fe`、`e-9f742fe8e6`、`e-b00c1ccffd`、`e-d8f5d5d286`、`e-dc1b3b03a2`。 |
| [8](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/d214daf7d0170d6e2c40b1c181023d3b730b9a89/docs/experience-design/rebaseline/books/D13/review.pdf#page=8) | 巻末・引き継ぐ要素の判定条件 | 台帳 15〜19／19件。`NEW-P18`、`NEW-P19`、`NEW-P20`、`NEW-P21`、`e-4e84a64b77`。 |

<a id="d14"></a>

## D14　作品の版と、公演の一回を引き継ぐ

6頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/02821afee113154c9805efac2cd042e96a301a2e/docs/experience-design/rebaseline/books/D14/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/c9012442d50d2ab6c4d18b5fafc68b54a8d700f7/docs/experience-design/rebaseline/books/D14/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/c9012442d50d2ab6c4d18b5fafc68b54a8d700f7/docs/experience-design/rebaseline/coverage/d14.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/02821afee113154c9805efac2cd042e96a301a2e/docs/experience-design/rebaseline/books/D14/review.pdf#page=1) | 本文・作品の版と、公演の一回を引き継ぐ | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/c9012442d50d2ab6c4d18b5fafc68b54a8d700f7/docs/experience-design/rebaseline/books/D14/comparison.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/02821afee113154c9805efac2cd042e96a301a2e/docs/experience-design/rebaseline/books/D14/review.pdf#page=2) | 本文・発音と配布を別々に止める | 根拠と見本の出所 ／ 表「場面・条件・プレイヤー・NPCに返る結果」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/02821afee113154c9805efac2cd042e96a301a2e/docs/experience-design/rebaseline/books/D14/review.pdf#page=3) | 本文・担当が替わったあとを判定する | 表「観察する試行・採用判断に必要な記録」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/02821afee113154c9805efac2cd042e96a301a2e/docs/experience-design/rebaseline/books/D14/review.pdf#page=4) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／15件。`e-107f97cf97`、`e-23f946262a`、`e-ab1f903667`、`e-bc0f06ad3a`、`e-de2a506275`。 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/02821afee113154c9805efac2cd042e96a301a2e/docs/experience-design/rebaseline/books/D14/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 6〜10／15件。`NEW-P22`、`NEW-P23`、`e-3b5882d646`、`e-79b80edc03`、`e-921200d3ff`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/02821afee113154c9805efac2cd042e96a301a2e/docs/experience-design/rebaseline/books/D14/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 11〜15／15件。`NEW-P25`、`NEW-X01`、`NEW-X02`、`NEW-X03`、`NEW-X04`。 |

<a id="d15"></a>

## D15　採った量を、次の担当が数え直せる

4頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/852c6b76833ec5b766626cb1f9fe8ccd9c1a10ce/docs/experience-design/rebaseline/books/D15/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/bc7cb450f277d55f79bf9b899ececc9feff0eb1d/docs/experience-design/rebaseline/books/D15/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/bc7cb450f277d55f79bf9b899ececc9feff0eb1d/docs/experience-design/rebaseline/coverage/d15.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/852c6b76833ec5b766626cb1f9fe8ccd9c1a10ce/docs/experience-design/rebaseline/books/D15/review.pdf#page=1) | 本文・採った量を、次の担当が数え直せる | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/bc7cb450f277d55f79bf9b899ececc9feff0eb1d/docs/experience-design/rebaseline/books/D15/comparison.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/852c6b76833ec5b766626cb1f9fe8ccd9c1a10ce/docs/experience-design/rebaseline/books/D15/review.pdf#page=2) | 本文・作業の完了と生物の変化 | 根拠と見本の出所 ／ 表「場面・条件・プレイヤー・NPCに返る結果」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/852c6b76833ec5b766626cb1f9fe8ccd9c1a10ce/docs/experience-design/rebaseline/books/D15/review.pdf#page=3) | 本文・担当が替わったあとを判定する | 表「観察する試行・採用判断に必要な記録」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/852c6b76833ec5b766626cb1f9fe8ccd9c1a10ce/docs/experience-design/rebaseline/books/D15/review.pdf#page=4) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜4／4件。`NEW-W14`、`NEW-W15`、`e-0c35e60c30`、`e-bded2f78df`。 |

<a id="d16"></a>

## D16　一杯をすくい、翌日も同じ弁当を開く

6頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6b74e67a2ec038f52d4df2f3f9e1fd1afb7e1187/docs/experience-design/rebaseline/books/D16/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/73a8ad2f32fe13335e1bb22f5cec15887c46159b/docs/experience-design/rebaseline/books/D16/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/73a8ad2f32fe13335e1bb22f5cec15887c46159b/docs/experience-design/rebaseline/coverage/d16.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/6b74e67a2ec038f52d4df2f3f9e1fd1afb7e1187/docs/experience-design/rebaseline/books/D16/review.pdf#page=1) | 本文・一杯をすくい、翌日も同じ弁当を開く | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/73a8ad2f32fe13335e1bb22f5cec15887c46159b/docs/experience-design/rebaseline/books/D16/comparison.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/6b74e67a2ec038f52d4df2f3f9e1fd1afb7e1187/docs/experience-design/rebaseline/books/D16/review.pdf#page=2) | 本文・料理名・中身・容器を別管理 | 根拠と見本の出所 ／ 表「場面・条件・プレイヤー・NPCに返る結果」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/6b74e67a2ec038f52d4df2f3f9e1fd1afb7e1187/docs/experience-design/rebaseline/books/D16/review.pdf#page=3) | 本文・担当が替わったあとを判定する | 表「観察する試行・採用判断に必要な記録」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/6b74e67a2ec038f52d4df2f3f9e1fd1afb7e1187/docs/experience-design/rebaseline/books/D16/review.pdf#page=4) | 本文・鍋・お玉・皿を置いたまま照合する | 図版　[model-view.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/73a8ad2f32fe13335e1bb22f5cec15887c46159b/docs/experience-design/rebaseline/books/D16/model-view.svg) |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/6b74e67a2ec038f52d4df2f3f9e1fd1afb7e1187/docs/experience-design/rebaseline/books/D16/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜4／9件。`e-351a4e11c8`、`e-86410bddd1`、`e-d269371438`、`e-e5ad55ca86`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/6b74e67a2ec038f52d4df2f3f9e1fd1afb7e1187/docs/experience-design/rebaseline/books/D16/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 5〜9／9件。`NEW-W02`、`e-1eed6c1508`、`e-2fab1764b7`、`e-3d0e77e46a`、`e-891b4faefe`。 |

<a id="d17"></a>

## D17　同じ総延長でも、取れる一枚が違う

7頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/c53d571a527b34895de530c4545395449a044869/docs/experience-design/rebaseline/books/D17/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5ed474724b73599a1fa08a7a96777171becf0967/docs/experience-design/rebaseline/books/D17/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5ed474724b73599a1fa08a7a96777171becf0967/docs/experience-design/rebaseline/coverage/d17.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c53d571a527b34895de530c4545395449a044869/docs/experience-design/rebaseline/books/D17/review.pdf#page=1) | 本文・同じ総延長でも、取れる一枚が違う | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5ed474724b73599a1fa08a7a96777171becf0967/docs/experience-design/rebaseline/books/D17/comparison.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c53d571a527b34895de530c4545395449a044869/docs/experience-design/rebaseline/books/D17/review.pdf#page=2) | 本文・有効な長さと物量を検算する | 根拠と見本の出所 ／ 表「場面・条件・プレイヤー・NPCに返る結果」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c53d571a527b34895de530c4545395449a044869/docs/experience-design/rebaseline/books/D17/review.pdf#page=3) | 本文・担当が替わったあとを判定する | 表「観察する試行・採用判断に必要な記録」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c53d571a527b34895de530c4545395449a044869/docs/experience-design/rebaseline/books/D17/review.pdf#page=4) | 本文・長材の端と欠損域を原本で照合する | 図版　[model-view.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5ed474724b73599a1fa08a7a96777171becf0967/docs/experience-design/rebaseline/books/D17/model-view.svg) |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c53d571a527b34895de530c4545395449a044869/docs/experience-design/rebaseline/books/D17/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／16件。`e-1146fcb28e`、`e-30c803eb18`、`e-34bda0b483`、`e-7f1e32fc6d`、`e-d0fb7623a0`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c53d571a527b34895de530c4545395449a044869/docs/experience-design/rebaseline/books/D17/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 6〜10／16件。`e-398bc15ce8`、`e-70bd90b0d1`、`e-7d09a1a25e`、`e-d3fbb2d554`、`e-fdc2b96e27`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c53d571a527b34895de530c4545395449a044869/docs/experience-design/rebaseline/books/D17/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 11〜16／16件。`NEW-W07`、`NEW-W08`、`NEW-X09`、`e-050ae9cac4`、`e-dccd48d15a`、`e-e8f835464c`。 |

<a id="d18"></a>

## D18　住んだまま、入口と家具を直す

10頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/44458c9ec9d5d7ba449974c38a10cee3cf665100/docs/experience-design/rebaseline/books/D18/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/0d0eb81c5f226513a40f16f28710bd1d02492062/docs/experience-design/rebaseline/books/D18/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/0d0eb81c5f226513a40f16f28710bd1d02492062/docs/experience-design/rebaseline/coverage/d18.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/44458c9ec9d5d7ba449974c38a10cee3cf665100/docs/experience-design/rebaseline/books/D18/review.pdf#page=1) | 本文・住んだまま、入口と家具を直す | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/0d0eb81c5f226513a40f16f28710bd1d02492062/docs/experience-design/rebaseline/books/D18/comparison.svg) |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/44458c9ec9d5d7ba449974c38a10cee3cf665100/docs/experience-design/rebaseline/books/D18/review.pdf#page=2) | 本文・仮置きを、実際の使用へ渡す | 根拠と見本の出所 ／ 表「場面・条件・プレイヤー・NPCに返る結果」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/44458c9ec9d5d7ba449974c38a10cee3cf665100/docs/experience-design/rebaseline/books/D18/review.pdf#page=3) | 本文・担当が替わったあとを判定する | 表「観察する試行・採用判断に必要な記録」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/44458c9ec9d5d7ba449974c38a10cee3cf665100/docs/experience-design/rebaseline/books/D18/review.pdf#page=4) | 本文・開いた戸の面から幅を測る | 図版　[model-view.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/0d0eb81c5f226513a40f16f28710bd1d02492062/docs/experience-design/rebaseline/books/D18/model-view.svg) |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/44458c9ec9d5d7ba449974c38a10cee3cf665100/docs/experience-design/rebaseline/books/D18/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜6／36件。`e-0ed50bc84f`、`e-379bba5b5f`、`e-47f8d29c95`、`e-52d30ecd89`、`e-ae4b7854a8`、`e-b8fd6c39d4`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/44458c9ec9d5d7ba449974c38a10cee3cf665100/docs/experience-design/rebaseline/books/D18/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 7〜12／36件。`e-37f608001a`、`e-a98854425f`、`e-ad192073fc`、`e-b336778b11`、`e-d743563d67`、`e-f467a5f6c2`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/44458c9ec9d5d7ba449974c38a10cee3cf665100/docs/experience-design/rebaseline/books/D18/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 13〜18／36件。`e-6d19ac2077`、`e-789ebecdb4`、`e-a0ffe71d67`、`e-a30d8f6da6`、`e-b4ac3dd1b2`、`e-e8828f65e8`。 |
| [8](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/44458c9ec9d5d7ba449974c38a10cee3cf665100/docs/experience-design/rebaseline/books/D18/review.pdf#page=8) | 巻末・引き継ぐ要素の判定条件 | 台帳 19〜24／36件。`e-2794855434`、`e-2853730c1c`、`e-3f84dbc911`、`e-4a1ed14db3`、`e-daacd3bbe6`、`e-e6f8f71464`。 |
| [9](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/44458c9ec9d5d7ba449974c38a10cee3cf665100/docs/experience-design/rebaseline/books/D18/review.pdf#page=9) | 巻末・引き継ぐ要素の判定条件 | 台帳 25〜30／36件。`e-37eb8a3899`、`e-596c6610fe`、`e-5a39ee44af`、`e-6ea7be17fc`、`e-72f0efa580`、`e-fd3293961b`。 |
| [10](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/44458c9ec9d5d7ba449974c38a10cee3cf665100/docs/experience-design/rebaseline/books/D18/review.pdf#page=10) | 巻末・引き継ぐ要素の判定条件 | 台帳 31〜36／36件。`NEW-W09`、`NEW-W10`、`NEW-W11`、`NEW-W19`、`NEW-W21`、`e-782ae66183`。 |

<a id="d19"></a>

## D19　車を工房に入れて、歩いて帰る

8頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/bf3f58fa5622f8566aa85f092f70cc5306730419/docs/experience-design/rebaseline/books/D19/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8ae086f8b5c4a789b940918f892895d53516dc6d/docs/experience-design/rebaseline/books/D19/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8ae086f8b5c4a789b940918f892895d53516dc6d/docs/experience-design/rebaseline/coverage/d19.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/bf3f58fa5622f8566aa85f092f70cc5306730419/docs/experience-design/rebaseline/books/D19/review.pdf#page=1) | 本文・車を工房に入れて、歩いて帰る | この版で判断すること ／ 採用前に残る判断 ／ 表「見る頁・比較する箇所」 |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/bf3f58fa5622f8566aa85f092f70cc5306730419/docs/experience-design/rebaseline/books/D19/review.pdf#page=2) | 本文・車体を右へずらすと、どちらが当たるか | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8ae086f8b5c4a789b940918f892895d53516dc6d/docs/experience-design/rebaseline/books/D19/comparison.svg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/bf3f58fa5622f8566aa85f092f70cc5306730419/docs/experience-design/rebaseline/books/D19/review.pdf#page=3) | 本文・席、荷、交換部品を別々に確定する | 表「場面・使用者・成立した瞬間・通知・中断後の再入場」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/bf3f58fa5622f8566aa85f092f70cc5306730419/docs/experience-design/rebaseline/books/D19/review.pdf#page=4) | 本文・出典と、採用判断に必要な試走 | 受入票 ／ 次の一手 ／ 表「揃える条件・観察点・差戻し条件」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/bf3f58fa5622f8566aa85f092f70cc5306730419/docs/experience-design/rebaseline/books/D19/review.pdf#page=5) | 本文・寸法見本をBlockbenchで開く | 図版　[clearance.png](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8ae086f8b5c4a789b940918f892895d53516dc6d/docs/experience-design/rebaseline/books/D19/clearance.png) |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/bf3f58fa5622f8566aa85f092f70cc5306730419/docs/experience-design/rebaseline/books/D19/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／17件。`e-a496469296`、`e-bf969b171d`、`e-ddec97c4a3`、`e-ddf38d633f`、`e-e72977aa01`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/bf3f58fa5622f8566aa85f092f70cc5306730419/docs/experience-design/rebaseline/books/D19/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 6〜11／17件。`e-0eaf89dd3c`、`e-147c688ca9`、`e-3165b2f93b`、`e-6fc592c2be`、`e-ac65390c0d`、`e-c5da5e9d46`。 |
| [8](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/bf3f58fa5622f8566aa85f092f70cc5306730419/docs/experience-design/rebaseline/books/D19/review.pdf#page=8) | 巻末・引き継ぐ要素の判定条件 | 台帳 12〜17／17件。`NEW-W03`、`NEW-X06`、`e-07928b2c13`、`e-4e351d2234`、`e-6eb2766a29`、`e-fc210e4cd9`。 |

<a id="d20"></a>

## D20　一工程を引き受け、店を任せる

8頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/050c4710f6312f5daf11b0eb8e131b603d913e04/docs/experience-design/rebaseline/books/D20/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5e4f22ef3d91908ee3ee8110748e9091968a177a/docs/experience-design/rebaseline/books/D20/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5e4f22ef3d91908ee3ee8110748e9091968a177a/docs/experience-design/rebaseline/coverage/d20.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/050c4710f6312f5daf11b0eb8e131b603d913e04/docs/experience-design/rebaseline/books/D20/review.pdf#page=1) | 本文・一工程を引き受け、店を任せる | この版で判断すること ／ 採用前に残る判断 ／ 表「見る頁・比較する箇所」 |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/050c4710f6312f5daf11b0eb8e131b603d913e04/docs/experience-design/rebaseline/books/D20/review.pdf#page=2) | 本文・三つ作っても、良品は二つ | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/5e4f22ef3d91908ee3ee8110748e9091968a177a/docs/experience-design/rebaseline/books/D20/comparison.svg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/050c4710f6312f5daf11b0eb8e131b603d913e04/docs/experience-design/rebaseline/books/D20/review.pdf#page=3) | 本文・欠員・撤回・退職のあとを引き継ぐ | 表「操作・成立点・保留理由・再参加で戻る記録」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/050c4710f6312f5daf11b0eb8e131b603d913e04/docs/experience-design/rebaseline/books/D20/review.pdf#page=4) | 本文・店主と見習いが別々に読める受入票 | 受入票 ／ 次の一手 ／ 表「揃える条件・観察点・差戻し条件」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/050c4710f6312f5daf11b0eb8e131b603d913e04/docs/experience-design/rebaseline/books/D20/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／23件。`e-54a87ddfcb`、`e-6dc24c2e2e`、`e-7d06a2c539`、`e-80046a44a2`、`e-9993e0f267`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/050c4710f6312f5daf11b0eb8e131b603d913e04/docs/experience-design/rebaseline/books/D20/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 6〜11／23件。`e-1ded3683d4`、`e-38d46423d6`、`e-50b7dbd9d1`、`e-5fe372b5d7`、`e-7ad04d7312`、`e-82a11b9ef0`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/050c4710f6312f5daf11b0eb8e131b603d913e04/docs/experience-design/rebaseline/books/D20/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 12〜17／23件。`NEW-R04`、`e-063694c107`、`e-223c2a71bd`、`e-491bf457cc`、`e-88e8281f20`、`e-bf73d594e9`。 |
| [8](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/050c4710f6312f5daf11b0eb8e131b603d913e04/docs/experience-design/rebaseline/books/D20/review.pdf#page=8) | 巻末・引き継ぐ要素の判定条件 | 台帳 18〜23／23件。`NEW-R05`、`NEW-R06`、`NEW-R07`、`NEW-R08`、`NEW-R09`、`NEW-R10`。 |

<a id="d21"></a>

## D21　最後の一着を買い、同じ品を返す

7頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/c0b5f365e4d37e116da91c24d812afc04ed067d9/docs/experience-design/rebaseline/books/D21/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fa437a7b7f47a652d95137d889ec5ad100280009/docs/experience-design/rebaseline/books/D21/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fa437a7b7f47a652d95137d889ec5ad100280009/docs/experience-design/rebaseline/coverage/d21.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c0b5f365e4d37e116da91c24d812afc04ed067d9/docs/experience-design/rebaseline/books/D21/review.pdf#page=1) | 本文・最後の一着を買い、同じ品を返す | この版で判断すること ／ 採用前に残る判断 ／ 表「見る頁・比較する箇所」 |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c0b5f365e4d37e116da91c24d812afc04ed067d9/docs/experience-design/rebaseline/books/D21/review.pdf#page=2) | 本文・同じ照会で財布は二度動かない | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fa437a7b7f47a652d95137d889ec5ad100280009/docs/experience-design/rebaseline/books/D21/comparison.svg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c0b5f365e4d37e116da91c24d812afc04ed067d9/docs/experience-design/rebaseline/books/D21/review.pdf#page=3) | 本文・予約、補充、家計の支出を分ける | 表「入口・画面と管理元・失敗／復帰」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c0b5f365e4d37e116da91c24d812afc04ed067d9/docs/experience-design/rebaseline/books/D21/review.pdf#page=4) | 本文・会計が再開できる条件 | 受入票 ／ 次の一手 ／ 表「揃える条件・観察点・差戻し条件」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c0b5f365e4d37e116da91c24d812afc04ed067d9/docs/experience-design/rebaseline/books/D21/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜4／13件。`e-11abb2b42f`、`e-3f30711dc3`、`e-b63d16af30`、`e-b814c1ff73`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c0b5f365e4d37e116da91c24d812afc04ed067d9/docs/experience-design/rebaseline/books/D21/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 5〜8／13件。`e-6a476b8df4`、`e-6f1436f134`、`e-d0b4ff8d45`、`e-e67c87436b`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c0b5f365e4d37e116da91c24d812afc04ed067d9/docs/experience-design/rebaseline/books/D21/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 9〜13／13件。`e-446e04ffbe`、`e-57279820f7`、`e-6264c9f604`、`e-69cd97abd3`、`e-e87115c6f7`。 |

<a id="d22"></a>

## D22　先に帰った人と、後の便の荷物

7頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/f621e2202627fdab2d603e873d224258eebdca18/docs/experience-design/rebaseline/books/D22/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/b2f6bf391d880f9618ecabd048349b65e5d49f75/docs/experience-design/rebaseline/books/D22/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/b2f6bf391d880f9618ecabd048349b65e5d49f75/docs/experience-design/rebaseline/coverage/d22.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f621e2202627fdab2d603e873d224258eebdca18/docs/experience-design/rebaseline/books/D22/review.pdf#page=1) | 本文・先に帰った人と、後の便の荷物 | この版で判断すること ／ 採用前に残る判断 ／ 表「見る頁・比較する箇所」 |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f621e2202627fdab2d603e873d224258eebdca18/docs/experience-design/rebaseline/books/D22/review.pdf#page=2) | 本文・実着と乗換歩行から乗れる便を読む | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/b2f6bf391d880f9618ecabd048349b65e5d49f75/docs/experience-design/rebaseline/books/D22/comparison.svg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f621e2202627fdab2d603e873d224258eebdca18/docs/experience-design/rebaseline/books/D22/review.pdf#page=3) | 本文・車両・旅客・荷票のそれぞれに戻り先がある | 表「事象・何が成立するか・異常時の次の選択」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f621e2202627fdab2d603e873d224258eebdca18/docs/experience-design/rebaseline/books/D22/review.pdf#page=4) | 本文・振替・遅れ荷・住所変更の受入 | 受入票 ／ 次の一手 ／ 表「揃える条件・観察点・差戻し条件」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f621e2202627fdab2d603e873d224258eebdca18/docs/experience-design/rebaseline/books/D22/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜4／13件。`e-481c58c6a7`、`e-52184f8146`、`e-b65f22a5fb`、`e-fb58cf1681`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f621e2202627fdab2d603e873d224258eebdca18/docs/experience-design/rebaseline/books/D22/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 5〜8／13件。`NEW-W04`、`e-42b5811b73`、`e-83acda5ef0`、`e-b0108cea3c`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f621e2202627fdab2d603e873d224258eebdca18/docs/experience-design/rebaseline/books/D22/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 9〜13／13件。`NEW-W05`、`NEW-W06`、`NEW-W20`、`NEW-X05`、`NEW-X07`。 |

<a id="d23"></a>

## D23　雨が上がったあと、水を使える場所

7頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/c9caa1b9e53c234efd5639b01c4f91d383317825/docs/experience-design/rebaseline/books/D23/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/0cf3adb90a46469edaad1c91a6a47eeb8c18503c/docs/experience-design/rebaseline/books/D23/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/0cf3adb90a46469edaad1c91a6a47eeb8c18503c/docs/experience-design/rebaseline/coverage/d23.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c9caa1b9e53c234efd5639b01c4f91d383317825/docs/experience-design/rebaseline/books/D23/review.pdf#page=1) | 本文・雨が上がったあと、水を使える場所 | この版で判断すること ／ 採用前に残る判断 ／ 表「見る頁・比較する箇所」 |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c9caa1b9e53c234efd5639b01c4f91d383317825/docs/experience-design/rebaseline/books/D23/review.pdf#page=2) | 本文・止雨、供用、残水ゼロの三時点 | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/0cf3adb90a46469edaad1c91a6a47eeb8c18503c/docs/experience-design/rebaseline/books/D23/comparison.svg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c9caa1b9e53c234efd5639b01c4f91d383317825/docs/experience-design/rebaseline/books/D23/review.pdf#page=3) | 本文・家庭側の水と設備側の仕事を照合する | 表「系統・単位・成立条件・中断後に住民ができること」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c9caa1b9e53c234efd5639b01c4f91d383317825/docs/experience-design/rebaseline/books/D23/review.pdf#page=4) | 本文・受渡を二重に数えない検査 | 受入票 ／ 次の一手 ／ 表「揃える条件・観察点・差戻し条件」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c9caa1b9e53c234efd5639b01c4f91d383317825/docs/experience-design/rebaseline/books/D23/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜4／14件。`e-0c2dee0d31`、`e-18f9959bc3`、`e-a86876d35e`、`e-e02835ff0a`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c9caa1b9e53c234efd5639b01c4f91d383317825/docs/experience-design/rebaseline/books/D23/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 5〜9／14件。`e-6623b96bd2`、`e-73b1d80233`、`e-940733ecbc`、`e-eb49f7c3b4`、`e-f8841e5531`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/c9caa1b9e53c234efd5639b01c4f91d383317825/docs/experience-design/rebaseline/books/D23/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 10〜14／14件。`NEW-W12`、`NEW-W16`、`e-a60ea296e2`、`e-b3c23b3c7a`、`e-d74ed1058a`。 |

<a id="d24"></a>

## D24　相談をやめても、自分で帰れる

7頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/01908be404f7b669baff96c70474989280966906/docs/experience-design/rebaseline/books/D24/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/50a508f58b62c1195fcaa723091cba9d02e7eaa9/docs/experience-design/rebaseline/books/D24/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/50a508f58b62c1195fcaa723091cba9d02e7eaa9/docs/experience-design/rebaseline/coverage/d24.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/01908be404f7b669baff96c70474989280966906/docs/experience-design/rebaseline/books/D24/review.pdf#page=1) | 本文・相談をやめても、自分で帰れる | この版で判断すること ／ 採用前に残る判断 ／ 表「見る頁・比較する箇所」 |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/01908be404f7b669baff96c70474989280966906/docs/experience-design/rebaseline/books/D24/review.pdf#page=2) | 本文・手を離すことと、持ち物を返すこと | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/50a508f58b62c1195fcaa723091cba9d02e7eaa9/docs/experience-design/rebaseline/books/D24/comparison.svg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/01908be404f7b669baff96c70474989280966906/docs/experience-design/rebaseline/books/D24/review.pdf#page=3) | 本文・日常へ戻るまでの五つの窓口 | 表「場所・本人／職員が選ぶ行動・失敗と復帰」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/01908be404f7b669baff96c70474989280966906/docs/experience-design/rebaseline/books/D24/review.pdf#page=4) | 本文・本人が見られる範囲で判定する | 受入票 ／ 次の一手 ／ 表「揃える条件・観察点・差戻し条件」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/01908be404f7b669baff96c70474989280966906/docs/experience-design/rebaseline/books/D24/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜5／17件。`e-5bada9deda`、`e-94f31a61cb`、`e-ab82d1ee52`、`e-ceed14025f`、`e-f9daf44d47`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/01908be404f7b669baff96c70474989280966906/docs/experience-design/rebaseline/books/D24/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 6〜11／17件。`e-1f14d2da62`、`e-6595c9a7be`、`e-789ff27dc8`、`e-9d1f264738`、`e-a239576237`、`e-be0aef3e15`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/01908be404f7b669baff96c70474989280966906/docs/experience-design/rebaseline/books/D24/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 12〜17／17件。`NEW-R11`、`NEW-R12`、`NEW-R13`、`NEW-R14`、`NEW-W17`、`e-c5354ad73e`。 |

<a id="d25"></a>

## D25　地区の成り立ちと、帰れる生活圏

5頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/665ece65cd5a0e46182e9b9a3f7a554d30bbcda3/docs/experience-design/rebaseline/books/D25/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/7feafd9090a1fb3e17f5cc451a994b50679ac9dc/docs/experience-design/rebaseline/books/D25/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/7feafd9090a1fb3e17f5cc451a994b50679ac9dc/docs/experience-design/rebaseline/coverage/d25.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/665ece65cd5a0e46182e9b9a3f7a554d30bbcda3/docs/experience-design/rebaseline/books/D25/review.pdf#page=1) | 本文・地区の成り立ちと、帰れる生活圏 | 今回決めること ／ 前版との差と見る頁 |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/665ece65cd5a0e46182e9b9a3f7a554d30bbcda3/docs/experience-design/rebaseline/books/D25/review.pdf#page=2) | 本文・50 m格子で入口間の距離を読む | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/7feafd9090a1fb3e17f5cc451a994b50679ac9dc/docs/experience-design/rebaseline/books/D25/comparison.svg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/665ece65cd5a0e46182e9b9a3f7a554d30bbcda3/docs/experience-design/rebaseline/books/D25/review.pdf#page=3) | 本文・運航版と、その人が知った時刻 | 表「朝→帰り・現場で選ぶ行動・通知と再参加」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/665ece65cd5a0e46182e9b9a3f7a554d30bbcda3/docs/experience-design/rebaseline/books/D25/review.pdf#page=4) | 本文・敷地を引き渡す条件 | 原本と判定票 ／ 表「観察・通過条件と差戻し先」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/665ece65cd5a0e46182e9b9a3f7a554d30bbcda3/docs/experience-design/rebaseline/books/D25/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜6／6件。`NEW-W18`、`e-56c2eb10d8`、`e-57778d936b`、`e-7e907f1f0b`、`e-85e7dbc84c`、`e-a820e78395`。 |

<a id="d26"></a>

## D26　季節が変わっても、同じ場所へ戻る

6頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/8708f2f94473ba55b748a404a39bb04bc22d5cb1/docs/experience-design/rebaseline/books/D26/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9375d37b4796e73e96fcaf016f3839120eea12fc/docs/experience-design/rebaseline/books/D26/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9375d37b4796e73e96fcaf016f3839120eea12fc/docs/experience-design/rebaseline/coverage/d26.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/8708f2f94473ba55b748a404a39bb04bc22d5cb1/docs/experience-design/rebaseline/books/D26/review.pdf#page=1) | 本文・季節が変わっても、同じ場所へ戻る | 判断する差分 |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/8708f2f94473ba55b748a404a39bb04bc22d5cb1/docs/experience-design/rebaseline/books/D26/review.pdf#page=2) | 本文・落葉の行き先を区画ごとに合わせる | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/9375d37b4796e73e96fcaf016f3839120eea12fc/docs/experience-design/rebaseline/books/D26/comparison.svg) |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/8708f2f94473ba55b748a404a39bb04bc22d5cb1/docs/experience-design/rebaseline/books/D26/review.pdf#page=3) | 本文・人・物件・権利は別々に継ぐ | 表「出来事・確定前・発効と引渡し」 |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/8708f2f94473ba55b748a404a39bb04bc22d5cb1/docs/experience-design/rebaseline/books/D26/review.pdf#page=4) | 本文・停止を挟んだ二つの引継ぎ | 地表・住所・承継の比較入力 ／ 表「試行・再開時の照合」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/8708f2f94473ba55b748a404a39bb04bc22d5cb1/docs/experience-design/rebaseline/books/D26/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜4／9件。`e-09e7da5f88`、`e-1efa3da639`、`e-2cae91dd1c`、`e-8e5de6cfb8`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/8708f2f94473ba55b748a404a39bb04bc22d5cb1/docs/experience-design/rebaseline/books/D26/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 5〜9／9件。`NEW-R21`、`NEW-X08`、`NEW-X10`、`e-4424e02db8`、`e-ee2591b6bf`。 |

<a id="d27"></a>

## D27　再参加して、最後の一品を照会する

7頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/13adda63fdcf7f967d54003099fc58f9ea295626/docs/experience-design/rebaseline/books/D27/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fe752b6233b43743a836895a38da332cb21d4fa0/docs/experience-design/rebaseline/books/D27/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fe752b6233b43743a836895a38da332cb21d4fa0/docs/experience-design/rebaseline/coverage/d27.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/13adda63fdcf7f967d54003099fc58f9ea295626/docs/experience-design/rebaseline/books/D27/review.pdf#page=1) | 本文・再参加して、最後の一品を照会する | D29から借りるもの ／ 前版との差と見る頁 |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/13adda63fdcf7f967d54003099fc58f9ea295626/docs/experience-design/rebaseline/books/D27/review.pdf#page=2) | 本文・応答と確定を別々に切る | 表「停止を入れる場所・復帰時に見えること・台帳の期待」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/13adda63fdcf7f967d54003099fc58f9ea295626/docs/experience-design/rebaseline/books/D27/review.pdf#page=3) | 本文・集中と分散を同じ操作で比べる | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fe752b6233b43743a836895a38da332cb21d4fa0/docs/experience-design/rebaseline/books/D27/comparison.svg) |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/13adda63fdcf7f967d54003099fc58f9ea295626/docs/experience-design/rebaseline/books/D27/review.pdf#page=4) | 本文・負荷が上がった時、何を守るか | 計測と再開の原本 ／ 表「観測窓・比較例と合格条件」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/13adda63fdcf7f967d54003099fc58f9ea295626/docs/experience-design/rebaseline/books/D27/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜4／13件。`e-4199e51433`、`e-de06aad7a3`、`e-f00d662c20`、`e-f8149a9bf5`。 |
| [6](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/13adda63fdcf7f967d54003099fc58f9ea295626/docs/experience-design/rebaseline/books/D27/review.pdf#page=6) | 巻末・引き継ぐ要素の判定条件 | 台帳 5〜8／13件。`e-1fb5242ea8`、`e-6ef10408f1`、`e-aa172a1b57`、`e-d3abf84c57`。 |
| [7](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/13adda63fdcf7f967d54003099fc58f9ea295626/docs/experience-design/rebaseline/books/D27/review.pdf#page=7) | 巻末・引き継ぐ要素の判定条件 | 台帳 9〜13／13件。`NEW-R19`、`e-06d02d3467`、`e-1cec3e173b`、`e-21ee78588e`、`e-e445ff2c87`。 |

<a id="d28"></a>

## D28　同じ候補で単体導入と旧世界を読む

5頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/f03289c119343460dccc15d330ed207ab2525c0f/docs/experience-design/rebaseline/books/D28/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/1272bcd8286a5e93e8983e515579cc60c525ec7c/docs/experience-design/rebaseline/books/D28/book.html) ／ [主担当の要素台帳](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/1272bcd8286a5e93e8983e515579cc60c525ec7c/docs/experience-design/rebaseline/coverage/d28.md)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f03289c119343460dccc15d330ed207ab2525c0f/docs/experience-design/rebaseline/books/D28/review.pdf#page=1) | 本文・同じ候補で単体導入と旧世界を読む | 今回の差分 |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f03289c119343460dccc15d330ed207ab2525c0f/docs/experience-design/rebaseline/books/D28/review.pdf#page=2) | 本文・初回の入場から、翌日まで | 表「確認点・試すこと・通過の観察」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f03289c119343460dccc15d330ed207ab2525c0f/docs/experience-design/rebaseline/books/D28/review.pdf#page=3) | 本文・旧世界の保護と中断再開 | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/1272bcd8286a5e93e8983e515579cc60c525ec7c/docs/experience-design/rebaseline/books/D28/comparison.svg) |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f03289c119343460dccc15d330ed207ab2525c0f/docs/experience-design/rebaseline/books/D28/review.pdf#page=4) | 本文・どの構成で配布を判断できるか | 移行の六つの照合欄 ／ 表「配布票・判定内容」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/f03289c119343460dccc15d330ed207ab2525c0f/docs/experience-design/rebaseline/books/D28/review.pdf#page=5) | 巻末・引き継ぐ要素の判定条件 | 台帳 1〜6／6件。`NEW-R20`、`e-47e2c8cea9`、`e-4cb816489c`、`e-8868ef1715`、`e-91cd25d0c6`、`e-c315e6983c`。 |

<a id="d29"></a>

## D29　共通の引渡し票を、二人で読み直す

5頁。[固定PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6b936c2c0a227bcc74592f6f871bfa72af6c6ab7/docs/experience-design/rebaseline/books/D29/review.pdf) ／ [本文と図版の配置](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/a1086736b16c7c050f02793369114fbf687aefbd/docs/experience-design/rebaseline/books/D29/book.html)

| 物理頁 | 区分・見出し | 主な図版・台帳・照合箇所 |
|---|---|---|
| [1](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/6b936c2c0a227bcc74592f6f871bfa72af6c6ab7/docs/experience-design/rebaseline/books/D29/review.pdf#page=1) | 本文・共通の引渡し票を、二人で読み直す | 新設する範囲 ／ 見る頁 |
| [2](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/6b936c2c0a227bcc74592f6f871bfa72af6c6ab7/docs/experience-design/rebaseline/books/D29/review.pdf#page=2) | 本文・受付と確定を一行からたどる | 表「欄・記入例と意味」 |
| [3](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/6b936c2c0a227bcc74592f6f871bfa72af6c6ab7/docs/experience-design/rebaseline/books/D29/review.pdf#page=3) | 本文・「置いた」「受け取った」「買った」を分ける | 図版　[comparison.svg](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/a1086736b16c7c050f02793369114fbf687aefbd/docs/experience-design/rebaseline/books/D29/comparison.svg) |
| [4](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/6b936c2c0a227bcc74592f6f871bfa72af6c6ab7/docs/experience-design/rebaseline/books/D29/review.pdf#page=4) | 本文・戻った人が選べる四つの経路 | 表「境目・操作と本人の表示・同一件として残ること」 |
| [5](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/6b936c2c0a227bcc74592f6f871bfa72af6c6ab7/docs/experience-design/rebaseline/books/D29/review.pdf#page=5) | 本文・各担当へ何を渡すか | 編集票と分割の根拠 ／ 表「接続・採用前に同じ紙で確かめる差」 |
