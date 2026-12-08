# 編集と再生成

[表示用PDF](../Futaiwa-09.1-02-A-review.pdf) ／ [設計寸法と選択の対象](../DESIGN.md) ／ [比較元画像](../images) ／ [数値](../metrics.json)。

- [thickness.py](thickness.py) はAの木部配列にある葉の四辺形を既存枝先へまとめ、枝ごとの群れを回転・挿入する。Aの原本および追加葉バッファに変更は加えない。
- [finish.py](finish.py) は改訂2の世界座標16画素/mマスクを、株元・道肩・露岩・湿り・立地ごとに絞る。地面には書き込まない。
- [figures.py](figures.py) はカメラ・光・地形・植生を揃えて31枚を描画する。入力の採用7配列をSHA-256で照合する。Aの3枚・地表の現行相当3枚を改訂2のPNGとRGB比較し、一致しない場合は停止する。[既存カメラと5本の寸法](../../source/scene.json)・[地表カメラ](../../revision-2/source/settings.json)・[既存の被覆計算](../../revision-2/source/leaf_coverage.py)
- [book.py](book.py) は版内の新規画像と旧版で保存済みの診断画像・倒木・実機写真から13頁のPDFを再構成する。最後の表から該当頁に移動できる。

リポジトリの固定コミットで、[既存の復元手順](../../source/README.md)に従って採用7配列と草花の株データを用意する。Python 3.12、NumPy 2.3.5、SciPy 1.17.0、Pillow 13.0.0、Numba 0.63.1、llvmlite 0.46.0。草花の全再生成は既存記録と同じLinux環境を使う。検算済みの配列から比較だけを描き直せる。

```sh
review=docs/progress/09.1-02/futaiwa/review/revision-3
python "$review/source/figures.py" --repo . --geometry build/review-09102/geometry --plants build/review-09102/plants/plants.npz --out "$review/images"
python -m pip install reportlab==4.4.9
python "$review/source/book.py"
```

PDFの保存版はBIZ UDゴシックの使用文字を埋め込み済み。再生成時にWindowsの既定の書体ファイルがない場合は、日本語対応TrueTypeのパスを `--regular` と `--bold` に渡す。原本・設計用の仮材・画像の入力・図版は同じリポジトリにある。ゲーム由来の元テクスチャや個人用原本ZIPは使わない。
