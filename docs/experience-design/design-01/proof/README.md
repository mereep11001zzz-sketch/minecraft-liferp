# 設計01・64頁比較PDFの検版と保存記録

[PDF固定版](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/275ee748df0e246d8cbbdfe3327de1bdecd5387b/docs/experience-design/design-01/review.pdf) ／ [刊行監査](../publication-audit.md) ／ [保存後の再取得・同一性](publication-verification.json)。

## 保存対象

- 版：P01-R2-20261210。64頁、33,225,954 bytes。
- 本体の固定コミット：`275ee748df0e246d8cbbdfe3327de1bdecd5387b`。
- SHA-256：`906c0d57a3df29cc9a9e4e18a7dad0387a0272ff6ffd8be53147577ef1d594d2`。
- Git blob SHA：`89321553373e720637b61cf5a0447d1656fc956d`。

## 前回の目視検版をそのまま継承

| 記録 | 目視範囲 | 対象本体 |
|---|---|---|
| [qa-01-22.json](qa-01-22.json) | 1〜22頁 | 上記SHA-256のPDF |
| [qa-23-44.json](qa-23-44.json) | 23〜44頁 | 上記SHA-256のPDF |
| [qa-45-64.json](qa-45-64.json) | 45〜64頁 | 上記SHA-256のPDF |
| [render-manifest.json](render-manifest.json) | 144 dpi・全64頁の描画ハッシュ台帳 | 同じ本体からの前回描画 |

3本のQA記録は全64頁を重複・欠番なく網羅し、刊行上の不具合記録は0件。検版記録・描画台帳のバイトは回収元から変更していない。画像そのものは作り直していない。

[前回の機械検査](../pdf-layout-check.json)の `visual_review`・`remote_reopen` の `pending` 表記は当時の履歴として残す。後の目視結果は上記QA、今回の保存後照合は [publication-verification.json](publication-verification.json) に記録する。

## 今回の保存確認

固定URLからPDFと付属8ファイルを再取得し、9ファイルすべてが回収元と全バイト一致。再取得したPDFを開き直して64頁を確認した。同一バイトの本体なので、今回の再生成・全頁再目視は行っていない。

一時的な転送処理はPDFのGit blobだけを復元し、本体をブランチへ配置したコミットでワークフローを削除した。モデル・図版・設計・設計採否・実機の状態は変更していない。
