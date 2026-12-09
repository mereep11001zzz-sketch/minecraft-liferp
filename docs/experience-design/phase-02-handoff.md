# 58頁版の引き継ぎ記録

統合版作成時の記録。現在の比較と採用票は[担当フェーズ一覧](phase-reviews.md)、水辺と気象の状態は[照合済みの台帳](owner-reviews/d02-inventory.md)で確認できる。

91頁の統合履歴は[作業記録](phase-02-revision-log.md)・[部位別採用票](phase-02-review.md)から開く。以下は旧版の完了記録。


2026年12月9日。設計ブランチ `design/18-phases-terrain`。5項目の比較と保存・照合を完了。新規案は全件採用待ち。

## 固定版を開く

| 版 | 内容 |
|---|---|
| [45頁の出発点 · 01eb391](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/01eb391a2c7e2da31c816490f2db61a7609372b1) | 以前の比較を参照する地点。再開時に設計ブランチの先頭と一致。ブランチを起点・終点に持つPRと、D02で検索した関連PRはいずれも該当なし。 |
| [等速の補足動画 · 36c4410](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/36c44103d68fb66d4d586b6541657042ac37bba2/docs/experience-design/phase-02-weather-water-studies.mp4) | 前回の動画コミットを設計ブランチの履歴に復帰。H.264、14.25秒、7つの観察区間。 |
| [58頁の比較改訂 · 6298272](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/6298272f89af424fab6d0c2b53854989e5c62873) | 前回の途中成果から設計書・PDF・判定票・一覧を回収。比較に使う3点はこのコミットで固定。 |

[設計書](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6298272f89af424fab6d0c2b53854989e5c62873/docs/experience-design/phase-02.md) ／ [比較PDF](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6298272f89af424fab6d0c2b53854989e5c62873/docs/experience-design/phase-02-comparison.pdf) ／ [判定票](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6298272f89af424fab6d0c2b53854989e5c62873/docs/experience-design/phase-02-review.md) ／ [改訂した図版・キャプションの編集用原本](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/261078ac48cac1d68c04c1523305345663b68d67/docs/experience-design/phase-02-comparison-source.zip?raw=true)

## 再開時の照合と完了箇所

| 項目 | 45頁版の状態 | 回収した58頁版の状態 | 比較の入口 |
|---|---|---|---|
| 雪 | 途中。旧14〜16頁に積雪・融解・氷・除雪。 | 反映済み。同一地点の4段階、枝葉・岩・道・庇の内外、除雪帯・氷縁・開水面。 | [2〜4頁](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6298272f89af424fab6d0c2b53854989e5c62873/docs/experience-design/phase-02-comparison.pdf#page=2) |
| 嵐・地域気候 | 途中。旧7〜13・39頁に雨風・遮蔽・尾根と低地。 | 反映済み。嵐の4段階で斜雨、草木、水面、視程と退路を追い、海岸と高地には共通の擾乱を与える。 | [5〜7頁](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6298272f89af424fab6d0c2b53854989e5c62873/docs/experience-design/phase-02-comparison.pdf#page=5)・[8〜9頁](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6298272f89af424fab6d0c2b53854989e5c62873/docs/experience-design/phase-02-comparison.pdf#page=8) |
| 木 | 途中。旧38頁に単木比較。 | 反映済み。同一個体の旧方式との対照、両面に同じUVを使う透過平面、川辺・海岸・冬景色。双岩沢の非葉材262,186三角形の頂点は採用原本と一致。 | [10〜12頁](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6298272f89af424fab6d0c2b53854989e5c62873/docs/experience-design/phase-02-comparison.pdf#page=10) |
| 水・飛沫 | 途中。旧20・24・30〜31頁に砕波、滝の主流・飛沫。 | 反映済み。浅瀬の足・滝つぼ・岩岸を同縮尺で比較し、各発生源の4時点と、通常／空中粒子ゼロの同時相を収録。 | [13〜15頁](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6298272f89af424fab6d0c2b53854989e5c62873/docs/experience-design/phase-02-comparison.pdf#page=13) |
| 水たまり | 未着手。旧10・40頁は路肩からの流出と低地の水収支。 | 反映済み。独立した道路試験区で溜まる・踏む・残る・縮むを追い、湿った土・細流・水平な液面を同じ画面と断面で照合。 | [16〜18頁](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6298272f89af424fab6d0c2b53854989e5c62873/docs/experience-design/phase-02-comparison.pdf#page=16) |

双岩沢は1ブロック＝1 m。採用済みのD01地形・道・足場、草花C・根元Jを基準にした。調べた道材152セルと道中心線近傍160セルでは、水を保持できる閉じたくぼみを確認できなかった。水たまりの図に使う地形と水位は専用の試験入力。比較条件は各頁に記載し、側面からの樹冠、足元の拡大、地形の断面は主視点と対にした。

## 照合結果

- `6298272` から設計書・比較PDF・判定票・一覧・動画を再取得し、回収したファイルとGit blob値が一致した。
- PDF全58頁を描画し、本文に配置した画像247点すべての描画を確認。画像の参照・配置数を組版原本と突き合わせた。内部リンク78件と外部リンク13件を確認。55〜57頁の判定票から図に飛ぶ57か所は、別紙の判定票と順序・行き先が一致した。
- 設計書98件、別紙判定票64件、同コミットの一覧104件のリンクを照合。旧版の頁指定は旧版の固定コミットに結び、現行の図は58頁版の該当頁を指す。比較PDFのSHA-256は `ce5dd6b3e39a63e5e59a81f94eecd072a3c547555920d20cd177089a9a990b5c`。
- 2〜18頁の編集用原本はHTMLと図版74枚（76配置）、飛沫の元コマ12枚を収録。展開したHTMLを17頁すべて描画し、記録した比較PDFの該当頁と等倍で画素が一致した。図ごとの対応表と画像のSHA-256を同梱。

## 残りと次の作業

次は、[今回の5項目の判定票（55頁）](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/6298272f89af424fab6d0c2b53854989e5c62873/docs/experience-design/phase-02-comparison.pdf#page=55)から各図へ戻り、雪や氷の境目、枝の抜け、退路、飛沫の消え際、水たまりの縁をプレイ目線で指せるかを確認する。採用・部分採用・差戻し・保留を部位単位で記録し、迷った位置と頁番号を添える。

実機で確認済みの範囲は、既存の双岩沢の乾いた棚までの往復。氷の荷重支持、濡れた退路の通行、粒子表示と足場判定の一致、保存再開・同期、通常／LOWの性能と120 FPS、各地域の長期的な気候値は未確認。担当と受入条件は設計書の「採用の記録と実機の受入」にある。
