# 双岩沢　Aの樹冠、地表、足元FPSの採用前レビュー

**[比較PDFを開く（13頁）](Futaiwa-09.1-02-A-review.pdf)** ｜ [詳細設計](DESIGN.md) ｜ [比較元画像31枚](images) ｜ [編集原本・再生成](source/README.md) ｜ [実機試験票の追補](FLIGHT-TEST.md) ｜ [既存の試験票](../ACCEPTANCE.md)

**再開点**　まず1〜3頁でA・控えめ・しっかりの葉を選ぶ。4頁の成木5本、5〜7頁の地表3地点は個別に判断する。最後の13頁は部位別採用票。本人がAを好んだのは葉の見え方についてで、A全体の採用は未決。以前の[改訂2](../revision-2/README.md)と[初回レビュー](../README.md)も保存している。

|項目・PDF頁|比較条件|採用基準|設計見本／既存の実機証拠／未確認|
|---|---|---|---|
|葉の厚み 1–3|[A](images/up-A.png)・[控えめ](images/up-M.png)・[しっかり](images/up-H.png)。木と地表・光固定。歩く目線／見上げ／谷|Aの枝先・葉群が読め、厚みと枝間・谷の抜けが両立。面数と画角別の被覆も判断|設計見本。[既存林縁写真](../../trial/flower-family.png)は地点の参考。新案の歩行時・性能は未確認|
|成木の骨格 4|5本を同縮尺。木部だけで[現行](images/T044-079-base.png)／[変更](images/T044-079-tall.png)|ID別に根張り・主軸・分岐の採る部位を指定|設計見本。大木の実機の梢・接地は未確認|
|斜面 5|[現行相当](images/slope-before.png)／[仕上げ](images/slope-after.png)、寄り[前](images/slope-before-crop.png)・[後](images/slope-after-crop.png)|花・草の根元と硬い露岩の縁が残る|設計見本。旧候補の[斜面写真](../../trial/sunny.png)は別画角。新表面は未確認|
|道肩 6|[現行相当](images/shoulder-before.png)／[仕上げ](images/shoulder-after.png)、寄り[前](images/shoulder-before-crop.png)・[後](images/shoulder-after-crop.png)|踏まれた裸地→疎らな短草→群生が読める|設計見本。[旧道肩の固定写真](../../trial/shoulder.png)あり。新表面は未確認|
|林縁 7|[現行相当](images/edge-before.png)／[仕上げ](images/edge-after.png)、寄り[前](images/edge-before-crop.png)・[後](images/edge-after-crop.png)|岩の硬い突端、林床の土と下草の接点を守る|設計見本。[旧林床の写真](../../trial/broad-floor.png)あり。新表面は未確認|
|波状帯 8|同一画角の[影あり](../revision-2/images/slope-before.png)・[影なし](../revision-2/images/diagnostic-no-shadow.png)・[材のみ](../revision-2/images/diagnostic-material-unlit.png)・[一定材と影](../revision-2/images/diagnostic-flat-shadow.png)・[面陰影のみ](../revision-2/images/diagnostic-flat.png)・[無照明](../revision-2/images/diagnostic-unlit.png)|地点・画角・画面上の帯を実機で固定し、同じ現象で対照|設計プレビュー。元の波状帯は未再現、原因未確定|
|倒木 9|[連続断面・割れ・無地](../images/log.png)|連続部だけを閉じ、意図した割れ・露根間は保つ|設計標本。[既存の根元観測](../../trial/downhill.png)は別対象。倒木ID・横移動は未確認|
|性能 10–12|旧／問題の現行／修正。林縁と砂礫で静止とクリエイティブ飛行。照準と枠を独立切替|通常画質で中央値・p95、足元差と正面復帰差が旧版基準内。両地点・両動作で一致|本人の実機観察あり。[旧地点写真](../../trial/gravel.png)は急落の記録ではない。実測・原因・改善は未確認|

**判定記入形式**　項目／個体ID・区間／採用・部分採用・差戻し・保留／理由／日時・判定者・固定SHA。草花Cと根元J修正版は設計採用済み。上の各行は今回の本人判断を待つ。葉や地表を採用しても、足元FPSの改善を実測するまでは試遊版を採用せず09.1-03へ進まない。

**次の引き継ぎ**　設計採用後にDotsがこの版の固定コミットからCodex用の `/goal` を作る。次の実装で作るのは独立した照準・選択枠の診断、記録リプレイ、フレーム時間と画像の対応付け。まず[正常な別PCでの試験設計](FLIGHT-TEST.md)と[記録項目](capture-plan.json)を開く。今回の工程は設計・PDF・GitHubまで。[開始時点](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/6b204be6b45946d2becd92a5a9cd418c5530c4f1)・[途中保存](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/e19cfc881013b5b5d7c1c10383fb4ba493c8490f)。
