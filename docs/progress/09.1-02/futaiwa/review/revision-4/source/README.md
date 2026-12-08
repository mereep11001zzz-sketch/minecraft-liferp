# 比較図・PDFの編集原本

[制作仕様](../DESIGN.md) ／ [寸法の未丸め値とカメラ](../metrics.json) ／ [画像48枚](../images) ／ [PDF](../Futaiwa-09.1-02-trunk-120.pdf)。

[figures.py](figures.py) が採用済みの7配列のSHA-256を照合し、個体記録から四隅を取り出して木部だけを再設計する。[widths.json](widths.json) の順は主幹の幅、根の幅、根の張り、主枝の幅。5本の延長は[既存の5個体の寸法](../../source/scene.json)、[旧主軸の作図](../../source/model.py)、接続と接地の計算は[採用時の編集原本](../../../joins-base/joins/repair.py)を使う。入力の個体レコードは[採用差分](../../../meadow/plants/source-inputs-delta.npz)の f4、地形は[双岩沢の地面](../../../../../09.1-01/futaiwa/terrain/basin.npz)。

リポジトリの固定コミットを完全に取得し、[復元手順](../../source/README.md)に従って geometry ディレクトリに採用7配列を作る。木部の比較画像は Python 3.12、NumPy・Numba・Pillow 等を使う。[版と環境](../../revision-3/source/README.md)。接続部の40枚は「個体ID・正面/斜め・全体/寄り・修正前/後」の全組合せ、幹径3本×前後で6枚、林縁で2枚。図は公開済み原本と自作の仮材から生成する。

```sh
r=docs/progress/09.1-02/futaiwa/review/revision-4
python "$r/source/figures.py" --repo . --geometry build/review-09102/geometry
python -m pip install reportlab==4.4.9 pypdf Pillow
python "$r/source/book.py"
```

[book.py](book.py) は保存済みの13頁版に追補先の下端案内を付け、今回の作図と採用票を結合する。PDFだけ組み直すときは画像・metrics.jsonと13頁版を取得して最後のコマンドを実行する。ビルド時にBIZ UDゴシックの通常・太字を使い、PDFに使用文字を埋め込む。他の日本語TrueTypeを使う場合は --regular と --bold で指定する。ゲームや試遊ワールドの起動は不要。
