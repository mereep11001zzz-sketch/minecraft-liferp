# 設計01 地形・地表・歩行

版 **P01-R2-20261210**。比較冊子の刊行再開点は [`9b9851a`](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/9b9851a1d64f3a247dfcacd42060a130520883f5)。R1→R2のUV修正はその保存点までに完了した比較候補であり、元のR1基準点は [`0dd5b28`](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/0dd5b28df4de311a0827138527cef2e1ef78d4bd)。

**設計候補・64頁比較冊子を検版中。採用未判定、MOD未実装、Minecraft実機未実施。** 回収した42頁仮PDFと、さらに進んだ64頁組版を引き継ぐ。原本・画像を再作成せず、UV前後・全景・足元・根元・背景・断面を同じR2候補の資料へそろえる。

## 現在の入口

| 内容 | 参照 |
|---|---|
| 比較資料 | [比較PDF](review.pdf) ／ [編集HTML](review.html) ／ [頁索引](page-map.json) |
| UV修正の方法・限界 | [UV技術記録](uv-repair.md) ／ [位相と密度の測定](uv-continuity-check.json) |
| R1→R2の形・材の保全 | [今回の差分検証](revision-validation.json) ／ [原本索引](model-manifest.json) |
| 4立地の同条件比較 | [画像・カメラ・断面・SHA](uv-render-manifest.json) |
| 設計・採否 | [地形仕様](terrain-spec.md) ／ [素材循環](material-cycle.md) ／ [受入条件](acceptance.md) ／ [判定票](review-decisions.md) |
| 参考の反映と出版 | [出典対応](reference-application.md) ／ [全31+5影響表](phase-impact.md) ／ [出版監査](publication-audit.md) |
| 再開点 | [回収記録](recovery-checkpoint.md) |

## 今回維持したもの

道筋は `docs/progress/09.1-01/futaiwa/terrain/route.csv`、支持は同じフォルダの `basin.npz` の `corners`。全305地点、水平歩行長75.6942827 m、0.60 m四方の支持を引き継ぐ。乾いた作業立点は X67.35/Z86.50、支持高64.790625 m。1ブロック＝1 m、衝突水平1/32 m・鉛直1/256 mを変更しない。

保存済みR1/R2の4立地の原本と、UV修正前後16画像・4断面をそのまま使用する。草花C・根元Jの採用原本と配置、素材4種×5状態の20原本・元画像・量の仕様も変更しない。

16画素/mは基準を維持する。低曲率面の位相をつなぐ処理と、実面上の厳密な画素比率の合格は別。5°と0.05pxは保存済み検査の対象選択・検出しきい値で、採用許容値ではない。曲面で残る密度差と対象角度外の切れ目をUV記録に明示し、Style Guide適合済み・採用済みとはしない。

## 原本

| 立地 | UV修正前・保存R1 | UV修正候補R2 |
|---|---|---|
| 双岩沢 | [R1](models/futaiwa-r1.bbmodel) | [R2](models/futaiwa-r2.bbmodel) |
| 河口 | [R1](models/estuary-r1.bbmodel) | [R2](models/estuary-r2.bbmodel) |
| 砂浜・岩礁 | [R1](models/coast-r1.bbmodel) | [R2](models/coast-r2.bbmodel) |
| 火山固定地盤 | [R1](models/volcano-r1.bbmodel) | [R2](models/volcano-r2.bbmodel) |

## 再開時の扱い

保存済みの原本を再生成しない。R2の再現は `tools/repair_uv_continuity.py`、比較画像は `tools/render_uv_review.py`、組版は `tools/build_review.py`、保全検査は `tools/verify_revision.py`。形を作る旧 `build_models.py` と素材を作る `build_cycle.py` はこの修正のために実行しない。

今回のUV差分で差し替えるPDFは01。以前の全景・素材循環再設計による後続26設計行と実装5行の更新待ちは別に継承し、全フェーズ最新版一式とは表示しない。Codex起動・MOD実装・設計02への着手・採用確定は行わない。
