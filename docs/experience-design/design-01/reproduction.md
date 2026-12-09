# 設計01の保存原本と比較資料を開き直す

**P01-R2-20261210**。MODコードやゲーム生成器ではなく、保存済み原本のUV差分と比較資料を扱う。

## 保存原本を直接開く

`models/*-r1.bbmodel` は回収原本、4立地の `models/*-r2.bbmodel` はUV修正候補。汎用モデル形式でPNGを埋め込み、世界座標はモデルの `world_origin_m` を足して復元する。1 m＝Blockbench16単位を維持。16画素/mは基準とし、R2の実面密度差は `uv-continuity-check.json` で明示する。厳密な比率条件は未合格、採用は未判定。

前回のBlockbench Web読込はWebGL contextエラーで停止した。今回はJSON読戻し・オフライン描画を確認し、エディタ画面やMinecraft実機の確認とは分ける。

## 保存したR2比較を再出力する場合

Python、NumPy、SciPy、Pillow、Matplotlib、C++コンパイラ、WeasyPrint、PyMuPDF、Noto Sans CJK JPを使う。既定の中間領域は `build/design01-work`。

1. 先に保存済みPDF・画像・原本を開く。書き出しが失われた場合だけ再出力する。
2. Cの描画キャッシュがない場合だけ `tools/prepare_inputs.py` を実行。保存Cの入力とSHAを照合し、採用原本は上書きしない。
3. 保存済みR2を入力に `tools/render_uv_review.py --mode all` を実行。同じカメラ・光でR1/R2比較と現候補の背景を出力する。
4. `tools/verify_revision.py` でUV以外の全フィールド、R1・素材20原本・元画像・採用入力の不変を確認する。
5. 原本・図・仕様を先にコミットし、その40桁SHAを `P01_SOURCE_COMMIT` に指定して `tools/build_review.py` を実行する。
6. `tools/publish_review.py` でHTMLをPDFにし、`page-map.json` の全物理頁を描画して読む。GitHub保存後に再取得し、SHAと画像を開き直す。

R2自体を検証用に再現する場合のみ `tools/repair_uv_continuity.py` を使う。入力は保存R1、出力は別名R2。処理はUVのみ。元の `tools/build_models.py`、`build_cycle.py` は今回の作業では実行しない。既存の地形や素材見本を作り直す手順ではない。

## 検査結果の版を混同しない

- `model-validation.json` はSHAが一致する保存R1の原本・支持305点・素材20状態の検査記録。
- `revision-validation.json` はR1の非UVフィールドとR2が完全一致する差分証拠。R1の支持測定をR2で新たに実行したとは記載しない。
- `uv-continuity-check.json` は今回の位相・密度・曲率範囲と残件。
- `uv-render-manifest.json` は図ごとの実入力、カメラ、光、画像SHA、断面位置。
- `pdf-layout-check.json` は組版の機械検査。視覚による全頁検版とGitHubからの再取得は別に記録する。

`P01_SOURCE_COMMIT` は省略できない。PDFの原本リンクは先行する固定保存点に向け、まだ存在しない自己参照コミットを作らない。最終の冊子と原本の固定リンクは `recovery-checkpoint.md` からたどる。
