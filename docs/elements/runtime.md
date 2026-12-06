# 導入・描画・保存の制作要素

[制作要素の目次へ](README.md) · [発注順と依存関係](../development-order.md)

[単体導入・再開](#g-8e7e482405) · [画面・外観・負荷の確認](#g-822d5b5987) · [長期生活・配布](#g-655cf5ff9d) · [同期・保存・実行性能](#g-a38753996b)

<a id="g-8e7e482405"></a>
## 単体導入・再開

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-8868ef1715"></a>**LifeRPの配布JAR** | 同じJARを一人用と専用サーバーへ入れ、MOD名・版・チェックサムを照合する。 | [00](../bootstrap.md) ／ [18.4](../development-order.md#u18-4) |
| <a id="e-f8149a9bf5"></a>**保存地点の目印** | 地点と目印を記録し、保存終了・再起動後に同じワールドで見つける。 | [00](../bootstrap.md) ／ [06.4](../development-order.md#u06-4)・[18.3](../development-order.md#u18-3) |

<a id="g-822d5b5987"></a>
## 画面・外観・負荷の確認

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-86c7e332fd"></a>**試着画面の入力復帰** | プレビューを回した後に取消・決定し、元の視点から一歩進んでマウスで見回す。 | [01.1](../development-order.md#u01-1) ／ [05.5](../development-order.md#u05-5) |
| <a id="e-3ff413e258"></a>**既存テクスチャの素材参照** | 使用した既存素材の参照を残し、追加した面を同じ照明で並べて色と画素密度を比べる。 | [01.1](../development-order.md#u01-1) ／ [10.1](../development-order.md#u10-1)・[10.2](../development-order.md#u10-2)・[11.4](../development-order.md#u11-4) |
| <a id="e-72f0efa580"></a>**壁材の反復模様** | 同じ壁材を縦横に並べ、継ぎ目と模様の周期をゲーム内の距離から見る。 | [10.2](../development-order.md#u10-2) ／ [10.3](../development-order.md#u10-3)・[17.3](../development-order.md#u17-3) |
| <a id="e-4655d11738"></a>**LOW設定での衣服の輪郭** | 同じ光・距離・ポーズで描画設定だけ変え、袖と手の境目、着用状態を確かめる。 | [01.1](../development-order.md#u01-1) ／ [01.2](../development-order.md#u01-2)・[18.3](../development-order.md#u18-3) |

<a id="g-655cf5ff9d"></a>
## 長期生活・配布

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-f00d662c20"></a>**不在中の活動報告** | 委任した授業・仕事と未選択の進路を、本人の再参加画面で見分ける。 | [18.1](../development-order.md#u18-1) ／ [18.2](../development-order.md#u18-2)・[18.3](../development-order.md#u18-3) |
| <a id="e-de06aad7a3"></a>**停止時刻からの再開** | 稼働中に離れた場合と停止中を比べ、世界時刻と進んだ活動を照合する。 | [18.1](../development-order.md#u18-1) ／ [18.3](../development-order.md#u18-3) |
| <a id="e-09e7da5f88"></a>**引退による操作権の引渡し** | 明示して人物を交代し、以前の人物の内的記憶が移らないか見る。 | [18.2](../development-order.md#u18-2) ／ [18.3](../development-order.md#u18-3) |
| <a id="e-8e5de6cfb8"></a>**世代を越す権利** | 作品や財産の引継ぎ先を追い、旧人物の契約と新人物の権利を照合する。 | [18.2](../development-order.md#u18-2) |
| <a id="e-d3abf84c57"></a>**遠方の更新頻度** | 距離による集約とLOWの条件を変え、遠方の期限・決済・所在を照合する。 | [18.3](../development-order.md#u18-3) ／ [18.4](../development-order.md#u18-4) |
| <a id="e-47e2c8cea9"></a>**セーブの版移行** | 更新中に中断したコピーを再開し、同じ人物と取引が一度だけ復元する。 | [18.3](../development-order.md#u18-3) ／ [18.4](../development-order.md#u18-4) |
| <a id="e-91cd25d0c6"></a>**追加MOD向けの対応版表示** | LifeRPの配布版と追加側が使える接続口の版を確認できる。 | [18.4](../development-order.md#u18-4) |
| <a id="e-4cb816489c"></a>**既存世界への導入確認** | LifeRPを導入した保護対象の既存ワールドを開き、元の建物と生活セーブから再参加できるか照合する。 | [18.4](../development-order.md#u18-4) |

<a id="g-a38753996b"></a>
## 同期・保存・実行性能

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-aa172a1b57"></a>**同時操作の競合解決** | 二人が同じ席を同時に選び、使用者は一人に決まり、双方から同じ結果が見えるか確かめる。〔関連する既存設計 CORE-025・02.3〕 | [02.3](../development-order.md#u02-3) ／ [05.1](../development-order.md#u05-1)・[18.3](../development-order.md#u18-3) |
| <a id="e-6ef10408f1"></a>**応答喪失後の再送** | 会計を確定した直後に切断し、同じ操作が再送されても商品・引落し・店の記録が一回ずつ残るか調べる。〔関連する既存設計 CORE-025・LW-CORE-04〕 | [05.1](../development-order.md#u05-1) ／ [12.4](../development-order.md#u12-4)・[18.3](../development-order.md#u18-3) |
| <a id="e-1fb5242ea8"></a>**中断した作業の再開点** | 加工の途中で保存・再開し、既に消費した材料、端材、残り工程と作業者を照合する。〔関連する既存設計 LW-CORE-02・08.2〕 | [08.2](../development-order.md#u08-2) ／ [10.4](../development-order.md#u10-4)・[18.3](../development-order.md#u18-3) |
| <a id="e-06d02d3467"></a>**フレーム時間と画面の引っ掛かり** | 同じ機種・解像度・人数・街区で通常とLOWを動かし、フレーム時間の推移と引っ掛かった操作を記録する。〔関連する既存設計 r5:family/performance_quality・18.3〕 | [18.3](../development-order.md#u18-3) |
| <a id="e-1cec3e173b"></a>**サーバー更新時間と入力の遅れ** | 参加人数を変えて同じ売買と移動を繰り返し、サーバーの更新時間と操作が確定するまでの遅れを記録する。〔関連する既存設計 r5:family/performance_quality・18.3〕 | [18.3](../development-order.md#u18-3) |
| <a id="e-21ee78588e"></a>**長時間利用時のメモリ** | 同一条件で移動・退出・再参加を繰り返し、読み込みと解放の前後で使用量がどう推移するか測る。〔関連する既存設計 r5:family/performance_quality・18.3〕 | [18.3](../development-order.md#u18-3) |
| <a id="e-e445ff2c87"></a>**負荷上限に達した時の受付** | 高負荷で新規作業を受け付けた時、待機理由と再開点が分かり、既に確定した所在・残高・期限が維持されるか確かめる。〔関連する既存設計 LW-CORE-06〕 | [18.3](../development-order.md#u18-3) ／ [18.4](../development-order.md#u18-4) |
