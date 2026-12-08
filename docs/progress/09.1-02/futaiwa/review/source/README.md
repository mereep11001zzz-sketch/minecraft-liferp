# 比較見本の編集と再生成

入力はこのリポジトリの採用形状・地形・樹木記録。表示用の完成画像は[比較ページ](../README.md)で開ける。原本はメートル単位のパラメトリック3Dで、画像への加筆は不要。

|編集対象|ファイルと関数|
|---|---|
|個体、樹種別の幅・厚み、カメラ、光|[scene.json](scene.json)。viewsのeyeはX/Y/Z。地上2地点のYはnullで、地表高＋1.62 mから決める。targetは絶対座標。|
|葉塊、葉先、主軸・枝、根|[model.py](model.py) の Model.crown、revised_trees。既存の株位置・木の座標と枝先アンカーに形を組む。|
|倒木の共有断面、草・花、キノコ、落葉、地表|[details.py](details.py) の log_sections、blades、flora、coupon。局所標本の比較なのでワールド座標を発行しない。|
|若木・成木・大木の立面|[profiles.py](profiles.py)。既存個体の幹形状と提案樹冠を同縮尺で表示。追加小枝バッファ、背景林と林床はこの立面から省略。|
|投影と色|[render.py](render.py) と [raster.py](raster.py)。固定カメラ、深度判定、近接面クリップ、固定方向光、自作の画素模様。全景のAは採用済み木部・葉・林床・草花の7配列を使用。B/Cでは木部と追加葉配列の葉系6材を取り替える。|
|比較元|[固定地形](../../../../09.1-01/futaiwa/terrain)、[7配列の検算値](../../foot/photos/R/camera.json)、[樹木・アンカー入力 f4](../../meadow/plants/source-inputs-delta.npz)、[F7親形状の復元](../../joins-base/github-geometry/restore_f7.py)。|

## 空の出力先から描く

固定コミットのリポジトリを取得し、ルートで次を実行する。Linux x86-64／Python 3.12。草花生成の浮動小数点差を避けるため、既存試遊版と同じLinuxで採用配列を作る。配列が一致しない場合は生成を止める。既に検算済みの7配列がある環境では最後のコマンドから再描画できる。画像用にMinecraftやJavaを起動する工程はない。

```sh
python -m pip install numpy==2.3.5 scipy==1.17.0 pillow==13.0.0 numba==0.63.1 llvmlite==0.46.0
site=docs/progress/09.1-02/futaiwa
job=build/review-09102
python "$site/joins-base/github-geometry/restore_f7.py" --out "$job/parents"
python tools/futaiwa/prepare_meadow.py --out "$job/plants"
python "$site/joins-base/assemble_adopted.py" "$job/parents/F7_SCENE" "$job/parents/BASE_RUN" "$job/plants" "$job/geometry"
python "$site/review/source/render.py" --repo . --geometry "$job/geometry" --out "$job/images"
```

parentsとgeometryには未使用の出力先を指定する。完成はground、up、valley、log、floor、profiles、profiles-clayの7枚。PNGにラベルまで描画する。保存版はPython 3.12.10、上記パッケージ、照合済みの7配列から生成した。標本の向き・株の順序・光は固定。モデル変更後は同じ設定で描き直し、どの列と個体を変更したかを採用票に残す。

**公開範囲**　新規見本の原本・3D寸法・表示画像は全てこのフォルダとリポジトリ内の既公開入力で揃う。ゲーム由来の画像を使わず、仮材はコードから生成する。過去の個人用ZIP・未公開の全景制作資料・ゲーム由来の元画像は従前の公開範囲の外にあり、原物の再配布・完全なゲーム材の再現は未解決の範囲として残す。今回の見本の閲覧・再生成には使わない。
