# P01-01-R1｜編集原本一式

このZIPは、新01-01「素体と体格差」成人15案の編集・再現用原本。すべて新規提案・採用未判定・Blockbench未確認。

`P01-01-R1/` を展開すると、数値原本、モデル、テクスチャ、比較PNG、撮影条件、接点、設計・出典、30頁の編集HTMLと生成プログラムが同じ相対パスで揃う。`review.pdf` 本体と最終の刊行・再取得記録はGitHubの同じ資料ディレクトリに別保存する。

1. 比較は `review.html` を開く。埋め込まれた図は `figures/` を参照する。
2. `.bbmodel` は `models/` の無地版とテクスチャ版。アプリ内の読込・表示・再保存は未確認なので、原本を複製して確認する。
3. 数値は `candidates.json`、形状は `models/{ID}.json`、接点は `contact-metrics.json`。新規案IDと既存人物の人物IDを混同しない。
4. モデル・PNGの再現手順は `tools/MODEL_README.md`。組版は `tools/build_review.py`、PDFは `tools/print_review.py`、PDF内部の照合は `tools/verify_review.py`。
5. ファイル一覧・SHA-256は `source-bundle-manifest.json`。保存済み原本の閲覧だけなら再生成不要。

日本語フォントはNoto Sans CJK。依存版は `tools/requirements-model.txt` と `tools/requirements-pdf.txt`。環境に合わせてフォントパスを指定する。

採用元画像・編集素体・人物ID・版の対応は未確認。旧R79は `references/r79/` の比較限定原本。全ゲーム共通身長・可動域・把持・自然な座位・年齢差・実機の採用を、この原本一式から確定しない。
