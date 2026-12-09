# 設計01 回収チェックポイント

> 現在地：検版済み64頁PDFの保存・再取得照合まで完了。[PDF固定版](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/275ee748df0e246d8cbbdfe3327de1bdecd5387b/docs/experience-design/design-01/review.pdf) ／ [刊行監査](publication-audit.md)。以下の元チェックポイントと「次の作業」は当時の履歴として保持する。

版 **P01-R2-20261210**。今回の出発点：[`0dd5b28df4de311a0827138527cef2e1ef78d4bd`](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/0dd5b28df4de311a0827138527cef2e1ef78d4bd)。開始時にGitHub比較を実行し、後続0コミット・同一HEADを確認した。

## この一区切りで保存したもの

- 保存済み4立地のR1はそのまま保持。UVのみを変えた4立地の `models/*-r2.bbmodel` を追加。
- 4立地×全景/足元×前後の16画像と、同じ実面を切断した4断面。対応するカメラ・光・原本/画像SHAは [uv-render-manifest.json](uv-render-manifest.json)。
- [UV修正と測定](uv-continuity-check.json)、[非UVフィールドの独立照合](revision-validation.json)。地形・材・世界原点・面順は完全一致。元のR1、素材20原本・画像、採用入力を保持。
- 42頁仮PDFと組版原本は前の作業環境から回収できた。仮PDFを完成版とはしない。

## UVの結果と残件

低曲率の測定対象は隣接面の二面角5°以下の同材共有辺。位相差0.05 pxを超える辺の検出数を前後で比べる。画素密度は実面の主方向を別測定する。

| 立地 | 5°以下の位相不連続 | 実面密度 px/m | 16px/mからの最大偏差 |
|---|---:|---:|---:|
| futaiwa | 24,744 → 0 | 15.51885–16.40726 | 3.00718% |
| estuary | 14,688 → 0 | 15.88605–16.16855 | 1.05345% |
| coast | 27,953 → 0 | 15.92024–16.07683 | 0.49851% |
| volcano | 16,550 → 0 | 15.92598–16.06596 | 0.46265% |

**厳密16px/mの比率条件は未合格、採用は未判定。** 曲面を連続化した結果の密度差を新しい許容値として採用しない。5°より大きな折れの位相差、全景の自然さ、Blockbenchエディタ確認、実機の歩行・ちらつき・性能は別の残件。R1も保持して比較できる。

## 次の作業

1. 現候補として載せる全景・足元・根元・背景画像をR2から出し直し、旧比較画像には履歴ラベルを付ける。
2. 回収した組版を使い、写真/作品→設計部位→原本→判定条件、4立地のUV前後、全31+5の影響を同じPDFへそろえる。
3. PDF全頁を描画して図抜け・文字サイズ・頁対応を確認。GitHubへ保存後に再取得し、SHAと実ページを開き直す。
4. 最終PDFと原本の固定リンク、検版範囲、次の残件をこの記録へ追記する。

素材4種×5状態の20原本・元画像・量の仕様は再生成しない。Codex起動・MOD実装・設計02への着手・採用確定は行わない。

## 回収R1の保持

| 原本 | SHA-256 |
|---|---|
| futaiwa-r1.bbmodel | 96c515f2bd6edcb85c00002f6895a6dc0946ee2466df2c34f42112fa6075bbb3 |
| estuary-r1.bbmodel | 2b2567f93209df8f5ea63b53d12c0c9ef64401b1d11b99208c308f2f8a1924cb |
| coast-r1.bbmodel | 8b4278e2b48a7ad055b45d9b43e12998e81fdd93add176fbde381fbfc2a535de |
| volcano-r1.bbmodel | a08e008b8e2f29d0595f5412f3308d120fab55364737a63dcd44a6b90223472a |

## 2026-12-10 JST：PDF保存の完了

`e44b651` から再開し、前の作業環境に残っていた検版済み本体と検版記録を回収した。[固定版 `275ee74`](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/275ee748df0e246d8cbbdfe3327de1bdecd5387b/docs/experience-design/design-01/review.pdf)として保存し、GitHubから再取得して64頁・SHA-256 `906c0d57a3df29cc9a9e4e18a7dad0387a0272ff6ffd8be53147577ef1d594d2`・33,225,954 bytesの一致を確認した。

[前回の全64頁検版](proof/README.md)と[今回の再取得結果](proof/publication-verification.json)を分けて保存。PDF・HTML・頁索引・機械検査・既存検証スクリプト・目視記録3本・描画台帳の9ファイルは回収元と同一。モデル・図版・設計・採否は変更していない。この回の依頼は保存で完了し、Codex・MOD実装・設計02へ進まない。
