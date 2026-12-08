# 編集原本・再生成

[修正案と条件](../DESIGN.md)／[PDF](../Futaiwa-09.1-02-review.pdf)／[元画像](../images)。PNG・PDFはGitHubから直接開ける。

|対象|編集するファイル|
|---|---|
|枝に沿う3D断面・段違いの葉先|[leaves.py](leaves.py)。親枝の方向に沿って根元・先端の輪郭を作る。旧Bの生成は[既存model.py](../../source/model.py)、5本の固定寸法は[既存scene.json](../../source/scene.json)。|
|地形三地点・視点・修正半径|[settings.json](settings.json)。旧視点の3景は既存scene.jsonを共有。|
|境界の表面と陰影対照|[surface.py](surface.py)。16画素/mの地表空間で作り、保護域と範囲外で元の材IDとの一致を検査。|
|同条件の描画・幾何の被覆量|[figures.py](figures.py)、[leaf_coverage.py](leaf_coverage.py)。Cの株元座標を地表色に使い、草花を含む採用植生7配列のSHAを照合。|
|PDF順序・ページごとの条件／採用欄|[book.py](book.py)。比較元PNGと前回の倒木・林床標本を使う。|

リポジトリのルートで、[前回のGitHub復元手順](../../source/README.md)に沿ってPython 3.12、NumPy 2.3.5、SciPy 1.17.0、Pillow 13.0.0、Numba 0.63.1とllvmlite 0.46.0を用意し、採用済み7配列を `build/review-09102/geometry`、Cの株メタデータを `build/review-09102/plants/plants.npz` に復元する。草花生成は既存記録と同じLinux環境を使う。検算済み配列があれば図の生成から再開できる。

```sh
review=docs/progress/09.1-02/futaiwa/review/revision-2
python "$review/source/figures.py" --repo . --geometry build/review-09102/geometry --plants build/review-09102/plants/plants.npz --out "$review/images"
python -m pip install reportlab==4.4.9
python "$review/source/book.py"
```

PDFの既定書体はWindowsのBIZ UDゴシック。ほかの環境では日本語を含むTrueTypeフォントの実ファイルを `--regular`、`--bold` に渡す。保存版には使用文字を埋め込んである。書体やパッケージを変えた再生成ではPDFのバイト列が変わりうる。Minecraft由来の画像、MOD、外部の原本ZIPや一時リンクは今回の比較の入力に使わない。
