# 海岸の空と三つの岸　D02の編集原本

[105頁の担当冊](../../d02.pdf#page=98) ／ [判定票](../../d02.md#shore-sky) ／ [全フェーズの画面確認](../../../whole-frame-review.md)

## 見る順番

| 岸・空 | 直接開く見本 | 条件と読みどころ |
|---|---|---|
| 双岩沢の洗い場 | [岸材の比較元](river-before.jpg)・[修正案](river-after.jpg) | 目（71, 64.97, 86.8）m、注視（62.5, 65.70, 90.4）m、垂直57°。同じ地表頂点、水位、光、樹木、草花C。岸材だけを切り替えた。Z=86.5 mの水路断面は[元ワールド](../../../../../progress/09.1-01/futaiwa/terrain/water-sections.csv)。 |
| 砂浜 | [岸材・樹冠の比較元](sand-before.jpg)・[修正案](sand-after.jpg)・[水面目線](sand-exit.jpg) | 斜めの立点（8, 1, 2.5）mから方向（−0.57, 0.035, 1）、垂直56°。通常波5.60秒。土地、同じ根位置の樹冠と岸材をD01から参照。 |
| 岩礁 | [岸材・樹冠の比較元](rock-before.jpg)・[修正案](rock-after.jpg)・[水面目線](rock-exit.jpg) | 岸を横切る斜めの視線は砂浜と同じ。海からの上陸口では両岸とも（10, 0.44, 7.4）m、方向（−1, 0.035, 0.49）、垂直58°。 |
| 火山の側枝 | [D05-Vと共通の一枚](../d05-v/surface-r2/contact-pair.jpg) | E2、側枝 V-SIDE-01。左右で給水のみ切替。溶岩の全段階は[D05-V 14頁](../../d05-v.pdf#page=14)の図と同じ入力。 |
| 日周 | [朝から翌朝の連続映像](coast-day.mp4) | 704×336の観測画面と字幕帯。12 fps、193コマ。0・4・7.75・11.92・16秒。世界の一日は任意の長さに設定可能。 |
| 天候 | [晴天と嵐前の同時映像](coast-front.mp4) ／ [曇天静止画](weather-cloud.jpg) | 12 fps、73コマ。位相0.230固定。両列で同時に雲が流れ、雲影の通過と海面の反射が見える。 |

### 空の入力と投影

1ブロック＝1 m、地面・樹皮・葉は16画素/m。海岸のXは東、Yは高さ、Zは南。空の広角観測は砂浜（3.75, 1.79, 1.9）m、方位−105°から＋105°、仰角＋45°から−29°。湾曲する画面は同地点からの等角投影。中央が南、右端寄りが東で、海岸の形・水位は同じ。冊子4–5頁は保存版の透視カメラと同じ姿勢、垂直50°で撮影した。

時計の無次元位相を p とする。太陽の単位方向は（cos 2πp, 0.56 sin 2πp, √(1−0.56²) sin 2πp）。p=0で東から昇り、0.25で南中（高度34.1°）、0.5で西に沈む。これはこの土地の試験軌道。季節・緯度別の確定値は別レビュー。映像の1日16秒は提示用の早送り。同じ世界時刻から太陽・星を再計算する。日長設定と再開時刻は太陽や星の個別保存値に分割しない。

星の点は固定カタログ。全点に同じ回転をかけて距離を保ち、太陽高度から薄明の係数を、同じ位置の雲から透過率を求める。夜の可視度は両者の積。冊子102頁で追うA・Bの角距離は2.70°。天体位相と雲の時刻は独立して保存でき、雲が通る間に星の並びが崩れない。[星位置・可視係数・太陽高度の照合](sky-check.json)

比較では低雲の高さ660 m、上層1,650 m。低層の模様は地表に対して西13・北3、上層は西6・南1.9 m/映像秒で移動する。天候入力は被覆、低層の前縁、天空光の明るさ。地面から太陽への線が交わる雲の位置で日射を弱める。世界座標上の木・地形の遮蔽を昼間の17方向で計算し、間を補間。曇天は輪郭の隙間を減らし、嵐前は低層の暗い前縁を持つ。雲影を別の模様で地面に貼る処理は用いない。雲の密度、風速、2層の高さは比較設定。

海の色は水面法線から見た空、浅底の透過、濡れ際で構成する。海岸4–5・99–100・104頁は既存の波面＋87–91頁の修正案を引き継ぐ。時計映像の穏やかな海は低いさざ波の光学用見本。砕波・上陸・接地は各専用カメラで判断する。川は保存された河床と水位に沿う流れで、大きいうねりと岩鼻の砕波は海の条件。落差のある川、降雨濁水、異なる潮位での反射、LOWの連続性、ゲーム内での同期・荷重・初見判断は保留。

### 原本と再生成

| 入力 | 担当と対応 |
|---|---|
| [D01の海岸シーン](../d01-ridge-shore/coast_scene.py) と [枝先の原本](../d01-ridge-shore/coastal_sprays_v2.h) | 旧・修正の岸と木。D01の共有直参照。個体127と遠景の樹木を同じ変換で描画。 |
| [海の波面](../../../phase-02-wave-source.zip) と [3.45秒の修正](../d02-wave/wave.patch) | 形、底、泡、飛沫、引き波。 |
| [双岩沢の岸材](../../../review-sources/terrain-revision/)・[登録個体](../../../review-sources/tree-revision/)・[D01の共通描画](../d01-ridge-shore/ridge.py) | 同じ地盤の全域と岸の12 m区画、同じ七配列と樹種・株位置。ハンノキT061-094の元位置（61.5,64.78125,94.5）m。 |
| [岸の準備・描画](shore_inputs.py) と [昼光の参照](env_sample.h) | 砂浜・岩礁は海岸原本から選んだ5ファイルを一時作業先へ読み、現行・修正・反射比較元を生成。 |
| [日周カメラ](sky_camera.cpp)・[空と影・反射・映像](sky.py)・[星と旧方式の空](diagnostics.py) | カメラの第一交点と遮蔽物を一度求め、時刻別に2つの映像を描画。 |
| [川の原本登録](river.py)・[元の地表と透過面の描画](river.cpp) | 保存済みの世界頂点、支持面と水面、Blockbenchの面ごとのUV、葉のアルファを読み込む。 |
| [PDFの組版](booklet.py)・[全頁と映像の照合](review_verify.py)・[出力結果](full-frame-check.json) | 3301c22の担当冊のうち影響した頁だけを更新し、追補を追加。 |

再生成は、このフォルダを作業場所にする。Python 3、NumPy、SciPy、Pillow、PyMuPDF、fontTools、Noto Sans CJK、C++17、OpenMP、patch、FFmpegを使用。accepted と plants は[D01の復元記録](../d01-ridge-shore/)と同じ入力で、7つの採用配列・plant-rgba.npyを含む。比較はリポジトリの固定コミットから始める。出力先の画像名は本文の表と同じ。

```sh
python shore_inputs.py /tmp/liferp-coast-review
c++ -O3 -fopenmp -std=c++17 -I/tmp/liferp-coast-review/after sky_camera.cpp -o /tmp/liferp-coast-review/camera
/tmp/liferp-coast-review/camera 704 336 /tmp/liferp-coast-review/sky.bin
OPENBLAS_NUM_THREADS=1 python sky.py /tmp/liferp-coast-review
OPENBLAS_NUM_THREADS=1 python diagnostics.py /tmp/liferp-coast-review
python river.py /tmp/liferp-coast-review/river /path/to/accepted /path/to/plants
python booklet.py
python review_verify.py /tmp/liferp-coast-proof
```

設計用の一部レンダラーは天空色を近似し、樹木や岩の水面への鏡像、屈折による底の位置ずれ、嵐の降水・増水は今回の比較外。海と川の入射日光は同位相。水量・熱・鉱物の所有権に変更はない。
