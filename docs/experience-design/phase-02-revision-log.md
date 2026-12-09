# D02　自然環境レビューの作業記録

| 区切り | この版で保存したもの | 残る作業 |
|---|---|---|
| [出発点の58頁](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/6298272f89af424fab6d0c2b53854989e5c62873) → [開始時点の先頭](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/261078ac48cac1d68c04c1523305345663b68d67) | 差は1コミット。編集用ZIP・引き継ぎの追加、レビュー一覧の追記。58頁PDFのblobは共通 | 旧図の目的を付けて新しい比較とつなぐ |
| [担当と受入 · 935d3eb](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/935d3ebba5b6e130bddfb725a609f0e59014d4e7) | D01・D03・D05・D09・D19・D23・D25、設計表・実装表にD05-V／I07-Vを追加。既存の採用範囲と独立した判定単位を記録 | 木の編集原本の修正、波・火山・気象・水域の図、レビュー反映表、固定版照合 |
| 木・波・自然環境の正本と編集元 | 原本比較・入力と同条件の採用条件、分野別の採用票、図に使った編集原本を記録 | 91頁の比較PDFを保存し、固定版から全頁・画像・リンクを再照合 |

## 2026年12月9日　91頁版の保存・固定版の照合

[比較PDFの実ファイル](https://raw.githubusercontent.com/mereep11001zzz-sketch/minecraft-liferp/fcee6951a4ad35d7d0cf866b9ca261633cb41f63/docs/experience-design/phase-02-comparison.pdf) ／ [同じ版の部位別判定票](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fcee6951a4ad35d7d0cf866b9ca261633cb41f63/docs/experience-design/phase-02-review.md)

開始時の設計ブランチは `4c00d1e`。実ファイルは58頁だった。前回の書き出し原本を回収し、`fcee695` で設計ブランチに保存した。固定コミットから取得し直したPDFは91頁・12,530,491バイト。SHA-256 `920a9a4c14f9badacebb7d7f562947b6f2d133ab04b13f607fe098c50c792a4f` は編集原本の記録と一致した。

| 確認対象 | 比較図 | 判定票 |
|---|---|---|
| 木の原本と実配置 | 59–63頁 | 87頁 |
| 海の一波と岸 | 64–71頁 | 88頁 |
| 天候／水辺 | 天候72–76頁・水辺77–81頁 | 89頁 |
| 火口と溶岩層 | 82–84頁 | 90頁 |
| 道・排水・地域の暮らし | 85–86頁 | 91頁 |

- 全91頁を描画して目視した。画像は全338配置。追加比較の28頁・90配置は描画結果を元図と照合し、画像抜けや別図への置換は見つからなかった。
- PDF内リンク185件の行き先と外部リンク11件を確認した。55頁から分野別の判定票5枚へ移動でき、59–86頁は各図と判定票の間を往復できる。別紙の判定票から現行PDFへ向かう99件の頁指定も照合した。
- 木・波・自然環境・火山の編集用ZIPは、固定コミットの4ファイルと前回の編集元が一致した。新規案の状態は全件「採用待ち」。

## 2026年12月9日　木と斜面の差戻し・判定票の移管

出発点は91頁の保存と検証を記録した [0fdad9e](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/0fdad9e9506437215c50fa129f11feecb2974863)。統合PDFは当時の内容で比較履歴に残した。

| 区切り | 保存したもの |
|---|---|
| [代表原本の初回保存](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/6ee517b4c4acd6bb20e8f40b184c35f86062e34c) | 双岩沢の樹木4個体と斜面・岸の編集原本。材・UVとモデルをBlockbenchで再読込。 |
| [R3の地表材を反映](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/6b8d309b177f8af6ce47fb0d2d6cf0bca937839a)・[同位置の比較](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/8cf554d2245a0f7a6ca38c997370f57bc3d7effd) | 元の支持面上の2地点、形・UV・陰影の切り分け、海と各担当が共有する図。 |
| [樹皮の最終修正](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/3cae1e03706b1ba89cee9f440e6d0b229a532386)・[保存原本から再撮影](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/2af375db05dabf65dca190271656cf6a9b3ef17e) | 幹のUV方向、1–2画素の割れ。A原図、3視点、接点、根元J、樹種と段階、風雪を含む10図。 |
| [担当別レビュー](phase-reviews.md) | 9冊187頁と担当票41行。旧版の全91頁と旧票49行は[対応表](owner-reviews/coverage.md)から追跡できる。D05-VはD05内の枝。 |

採用済みの基準は、双岩沢の地形・道・支持面、草花C・根元J、1ブロック＝1 m。新規造形と地表材は代表見本を修正済み、担当別資料は分冊済み。部位別の採否は本人の判断待ち。実装・実機試験は別工程。

### 会話上限後の回収

開始時の設計ブランチは `2af375d`。関連PRに後続差分はなかった。前回書き出した9組のPDF・判定票を照合し、未登録分を回収した。D02の86頁では現行図と日本語の文字・しおり・内部リンクを保持し、歴史比較のうち紙面上の解像度が高いJPEGのみ125 dpiを目安に収録し直した。旧図の原寸は固定91頁版で開ける。3.45秒の暗帯と地面の積雪、柱元の着氷、上陸の接地点、溶岩と岩棚の縁、地形の横移動は、この区切りでは比較保留。

## 2026年12月9日　担当別分冊の再開点

`3fe2a48` のブランチ実体と関連PRを照合。D01・D03・D05・D05-V・D09・D19・D23・D25のPDFと判定票は保存済み。D02専用PDF・判定票、旧91頁の図別移管表、担当別索引の更新は未保存。前回作業のD02原稿・比較図と編集用データを回収した。次に `owner-reviews/d02.pdf` と `owner-reviews/d02.md` を照合して保存し、その後 `owner-reviews/coverage.md`、`phase-reviews.md` の順で保存する。D01・D02・D05-Vの追加比較は担当ごとに記録する。実機の動きと採用判断は保留。

- D02担当冊の回収版（86頁）、判定票、見本の割付原本を保存。追補の比較は別段階。次は91頁の移管表。
- 旧91頁の移管表を保存。旧票49項目と図338配置を照合。本文335配置は各分冊の掲載位置、表紙3点は省略理由と本文への参照を記録。次は担当別索引。
- 9担当の設計・比較PDF・判定票・編集原本への索引を保存。旧統合版は固定コミットの履歴に移し、D02の提出入口を専用冊に更新。次はD01、D02、D05-Vの追加比較。
