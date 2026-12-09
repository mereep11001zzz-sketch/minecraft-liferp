# 双岩沢の葉層と地表を横から読む

[設計書](../../../phase-01.md#d01-extra) ／ [D01比較PDF・36頁](../../d01.pdf#page=36) ／ [追加判定票](../../d01.md#additional)

## 比較図と編集元

| 頁 | 同じ条件で比較するもの | 原本と撮影条件 |
|---|---|---|
| [2–5](../../d01.pdf#page=2)、[36](../../d01.pdf#page=36) | 2–5頁は尾根の成木の通常目線・横90°・見上げ・枝先の接写。36頁は同じ4個体を水平・仰角65°で表示。各個体の2方向は同縮尺。個体をまたぐ身長の比較にはD03の原寸図を使う。 | [保存後の4モデル](../../../review-sources/tree-revision/README.md)・[通常目線ほか3方向の撮影条件](../../../review-sources/tree-revision/views.json)・[追加の図](tree-leaf-angles.jpg)・[撮影原本](tree_angles.py)・[各個体の表示倍率](tree-angle-check.json) |
| [37](../../d01.pdf#page=37) | T043-010の同じ小枝を固定し、左列を保存済み原本、右列を間引き案とする。各行内はカメラ・縮尺・光・UVが共通。上段の丸で背景が見えるようになり、下段の枝先に葉が残るかを確かめる。 | [保存済み原本](../../../review-sources/tree-revision/T043-010.bbmodel)・[局所間引き案](T043-010-crown.bbmodel)・[比較画像](young-crown-comparison.jpg)・[編集と撮影](young_crown.py)・[原本照合と面ID](young-crown-check.json) |
| [38](../../d01.pdf#page=38)、[39](../../d01.pdf#page=39) | 各地点45コマ／15 fps。中央の足元カメラから横へ左右0.60 m、目線の向きと高さを固定。上段と下段の差は地表材とUV。中央・下段の記号は冊子内の注記。 | [地表の前後4モデル・材マスク](../../../review-sources/terrain-revision/README.md)・[撮影条件](../../../review-sources/terrain-revision/cameras.json)・[斜面](slope-lateral.jpg)・[道肩](bank-lateral.jpg)・[連続動画](lateral.mp4)・[作図](lateral.py)・[背景露出の記録](lateral-check.json) |

39頁のAは上側の砂礫と保護された踏み面の直線で、目印の上下の材番号は4・2。Bは右下の踏み面と短草の斜線で、上下の材番号は2・7。中央の修正案の表示枠（496×310、左上原点）で、Aは (320, 83)、Bは (380, 235) 付近。38頁のAは (351, 262) 付近にある、土と露岩が作る角張った縁。地形表面の白枠（X80–415、Y160–275画素）は背景の露出を数えるための範囲。奥の紫は12 m四方の切出しの外側。

## 再撮影と実機への引き渡し

Python 3、NumPy、SciPy、Pillow、C++17、FFmpeg と Noto Sans CJK JP を使う。このフォルダで `python tree_angles.py`、`python young_crown.py`、`python lateral.py` を実行すると、それぞれの保存済み原本から比較図が再現できる。樹木の描画は[保存済み撮影コード](../../../review-sources/tree-revision/figure-source.zip)の指定2ファイルを読む。地表の光と材は横移動の前後で共通。

[追補の組版原本](append.py)はPyMuPDF、fontTools、Pillowで動く。入力に[保存点の35頁版](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/3fe2a48f8efadc0b007b3aadef25a73b377f944c/docs/experience-design/owner-reviews/d01.pdf)、出力に別のPDFパスを渡す。既存頁の掲載順を維持し、目次・通し頁・追加図のリンクを更新する。

実機の横歩きでは同じ2地点・同じ移動線で、地面のブロック段、縞の往復、隙間、靴底の浮き、樹影とフレーム時間を確認する。設計用描画で白枠の背景露出が0でも、これらは未検証。葉層の見え方、若木の間引き、地表材の採用判断は判定票に残す。
