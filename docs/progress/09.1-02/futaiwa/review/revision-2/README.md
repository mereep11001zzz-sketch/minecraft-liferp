# 双岩沢　葉裏と地表の比較レビュー

**[比較PDFを開く（11ページ）](Futaiwa-09.1-02-review.pdf)** ｜ [設計・採用欄](DESIGN.md) ｜ [元画像36枚](images) ｜ [編集原本・再生成](source/README.md) ｜ [実機の受け入れ条件](../ACCEPTANCE.md)

**再開点**　PDFの1ページで葉裏を無地で選び、2ページで共通材を戻す。3ページで成木5本の骨格オン／オフを独立に選ぶ。地表は5ページの地図から6〜8ページの三地点へ進み、通常画と枠内の寄りで採る区間を決める。草花C・根元J修正版は設計採用済み。今回の葉、成木5本、地表三地点および試遊版は採用保留。

|頁|比較と元画像|判断の対象|
|---|---|---|
|1|無地の見上げ [A](images/up-A-plain.png)・[旧提案B](images/up-B-plain.png)・[新提案D](images/up-D-plain.png)、枝端単体 [B](images/terminal-B.png)・[D](images/terminal-D.png)|下面の段差、親枝の向き、外縁の切れ込み|
|2|共通材の [地上](images/ground-D.png)・[見上げ](images/up-D.png)・[俯瞰](images/valley-D.png)。各視点のA／B／Dを同ページに掲載|近くの板端と対岸の幹列|
|3–4|[骨格固定](images/ground-D.png)・[成木5本のみ変更](images/ground-D5.png)、[同縮尺](images/profiles.png)・[無地立面](images/profiles-clay.png)|若木・標準木・大木の根張り、枝下、見切れる梢|
|5|[俯瞰と対象区間](images/overview.png)|表面の変更を許す範囲|
|6|斜面　[現行相当](images/slope-before.png)・[修正](images/slope-after.png) ／ 寄り [現行相当](images/slope-before-crop.png)・[修正](images/slope-after-crop.png)|草の株元から土と露岩への移行|
|7|道肩　[現行相当](images/shoulder-before.png)・[修正](images/shoulder-after.png) ／ 寄り [現行相当](images/shoulder-before-crop.png)・[修正](images/shoulder-after-crop.png)|踏み面、短草、群れの縁|
|8|林縁　[現行相当](images/edge-before.png)・[修正](images/edge-after.png) ／ 寄り [現行相当](images/edge-before-crop.png)・[修正](images/edge-after-crop.png)|露岩・土・下草のつなぎ、残す硬い縁|
|9|[影あり](images/slope-before.png)・[影なし](images/diagnostic-no-shadow.png)・[材のみ](images/diagnostic-material-unlit.png)・[一定材と影](images/diagnostic-flat-shadow.png)・[法線陰影のみ](images/diagnostic-flat.png)・[無照明一定材](images/diagnostic-unlit.png)|元の波状帯は同定できず、実機診断待ち|
|10–11|[前回の倒木](../images/log.png)・[キノコ、草花、落ち葉の標本](../images/floor.png)・[試験票](../ACCEPTANCE.md)|接合、静的踏み跡と実機遷移、性能、コピーしたソロ世界での尾根開始|

Dでは外付けの葉先カードを外し、3つの帯の段差に面を使った。B→Dで葉の三角面は45,766→89,880。一方、見上げの画角内に投影された葉面の平均枚数は5.71→4.72。実機の描画時間は未測定。地表の奥行・色・影は設計プレビューで、実機写真と同じピクセルを再現するものではない。[数値と撮影値](metrics.json)

基点は [cc3bdff](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/cc3bdffc46cfe4273d9f29e335b8e2d97be5fb06)。途中記録は [7c09f01](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/7c09f01)。以前の設計・実機の保留は[前回のレビュー](../README.md)に残している。次は部位・区間・理由を本人が選択し、固定コミットと一緒に[採用欄](DESIGN.md#採用前の記録欄)へ記録する。

**今後の同工程の納品条件**　設計、比較元画像、編集原本、比較条件・採用基準を記したPDF、再開点を同じ作業ブランチに保存。全ページの描画を点検し、コミット後にPDFと元画像をGitHubから読み戻す。完了メッセージに直接PDFを添付する。PDF未提出はレビュー準備未完として扱う。
