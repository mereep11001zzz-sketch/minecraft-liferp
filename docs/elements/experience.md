# ゲーム体験・操作・表現の品質の制作要素

[制作要素の目次へ](README.md) · [発注順と依存関係](../development-order.md)

[ゲーム体験・日常の遊び方](#g-e1eb3b8f37) · [操作・アクセシビリティ](#g-04c438f5d6) · [見た目・音・手応えの品質](#g-80404e4985)

<a id="g-e1eb3b8f37"></a>
## ゲーム体験・日常の遊び方

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-34194fabea"></a>**今日やりたいことの発見** | 初めて入る人が家族、今日の予定、持ち物を見て、一日の最初にやりたいことと選んだ理由を自分の言葉で話せるか確かめる。〔追加設計案〕 | [04.4](../development-order.md#u04-4) ／ [06.4](../development-order.md#u06-4)・[18.4](../development-order.md#u18-4) |
| <a id="e-9dbda017ce"></a>**行動の選択と結果の違い** | 閉店時に待つ・別の店へ行く・買い物をやめる選択を試し、帰宅時の時間・財布・手元の品を比べる。〔関連する既存設計 05.2・06.4〕 | [05.2](../development-order.md#u05-2) ／ [03.4](../development-order.md#u03-4)・[06.4](../development-order.md#u06-4) |
| <a id="e-5db2f8d59f"></a>**遊びの手応えと再挑戦** | 一度暮らしを遊んだ人に、工夫が効いた瞬間と、もう一度違うやり方で試したい場面を尋ねてその操作を記録する。〔追加設計案〕 | [06.4](../development-order.md#u06-4) ／ [13.1](../development-order.md#u13-1)・[18.4](../development-order.md#u18-4) |
| <a id="e-6d10c5feea"></a>**日常動作のテンポ** | 生活暦をそろえ、家から店まで歩く・横断を待つ・扉を開く時間を別々に測り、待たされる箇所を実プレイで特定する。〔関連する既存設計 LW-CORE-03・06.1〕 | [06.1](../development-order.md#u06-1) ／ [04.1](../development-order.md#u04-1)・[11.6](../development-order.md#u11-6) |
| <a id="e-d197a862c9"></a>**待つ間の過ごし方** | 店の混雑や次便待ちで、その場を離れる・相談する・待つときの残り予定を比べる。〔関連する既存設計 CORE-R-010・03.4〕 | [03.4](../development-order.md#u03-4) ／ [06.3](../development-order.md#u06-3)・[11.6](../development-order.md#u11-6) |
| <a id="e-e838e8c8c2"></a>**失敗理由と再試行の入口** | 買えない、材料が足りない場面で、理由を読んで元の品や作業を失わず、自分で選び直せるか試す。〔関連する既存設計 05.2・08.2〕 | [05.2](../development-order.md#u05-2) ／ [08.2](../development-order.md#u08-2)・[10.4](../development-order.md#u10-4) |
| <a id="e-7d06a2c539"></a>**役割を選び直す自由** | 住民が依頼を受ける・辞退する場合を比べ、引き受けた作業と次に選べる仕事が画面から分かるか見る。〔関連する既存設計 PLAY-14・08.1〕 | [08.1](../development-order.md#u08-1) ／ [07.5](../development-order.md#u07-5)・[16.3](../development-order.md#u16-3) |
| <a id="e-62ec0ab86e"></a>**入力の腕前と人物の技能** | 同じ課題を、入力の時機だけ変えた場合と、人物の技能だけ変えた場合で試し、結果の違いを説明できるか確かめる。〔関連する既存設計 U-10〕 | [07.2](../development-order.md#u07-2) ／ [02.4](../development-order.md#u02-4)・[13.1](../development-order.md#u13-1) |
| <a id="e-e0c306d68b"></a>**手動と委任の公平さ** | 同じ人物・教材・時間を使い、手動と委任で受けた授業の消費、進捗、評価条件を照合する。〔関連する既存設計 U-03・07.3〕 | [07.3](../development-order.md#u07-3) ／ [08.1](../development-order.md#u08-1)・[18.1](../development-order.md#u18-1) |
| <a id="e-4199e51433"></a>**プレイヤー不在の街への再参加** | 店の在庫と家族の行動を退出前後で比べ、稼働中に誰が何をしたために変化したかをたどる。〔関連する既存設計 PLAY-32・CORE-R-021〕 | [18.1](../development-order.md#u18-1) ／ [18.3](../development-order.md#u18-3) |

<a id="g-04c438f5d6"></a>
## 操作・アクセシビリティ

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-005f93fd22"></a>**文字と音声で同じ会話を選ぶ** | 同じ相手へ同じ用件を文字と音声で送り、訂正・返答・約束の結果を比べる。〔関連する既存設計 PLAY-10・03.3〕 | [03.3](../development-order.md#u03-3) ／ [18.4](../development-order.md#u18-4) |
| <a id="e-31e18d0aa5"></a>**無音でも分かる行動の結果** | 音量をゼロにして同じ道具を使い、接触した相手・成功または中断を視覚と文字から読み取れるか試す。〔関連する既存設計 PLAY-10・18.4〕 | [02.4](../development-order.md#u02-4) ／ [13.1](../development-order.md#u13-1)・[18.4](../development-order.md#u18-4) |
| <a id="e-a3597bdbf2"></a>**操作の割り当て変更** | 着替え画面の確定・取消を別の入力に割り当て、元の操作と同じ結果になり通常操作へ戻るか確かめる。〔関連する既存設計 PLAY-10・r5:family/ui_editor〕 | [01.1](../development-order.md#u01-1) ／ [03.3](../development-order.md#u03-3)・[18.4](../development-order.md#u18-4) |
| <a id="e-35fe3be1fc"></a>**手元を隠さない操作表示** | 棚の品と取手を視界に入れ、操作案内が対象や指先を覆わず、どれを持つか選べるか見る。〔関連する既存設計 LW-CORE-07〕 | [02.2](../development-order.md#u02-2) ／ [06.2](../development-order.md#u06-2)・[11.3](../development-order.md#u11-3) |
| <a id="e-8f5cc61628"></a>**標識と文字の視認性** | 標識を置いた交差点を通常距離で歩き、案内の向き・行き先を渋滞時にも判別できるか確かめる。〔関連する既存設計 PLAY-04・LW-CORE-07〕 | [06.1](../development-order.md#u06-1) ／ [14.3](../development-order.md#u14-3)・[17.2](../development-order.md#u17-2) |
| <a id="e-c315e6983c"></a>**初回に見える遊びと対応モード** | 新規導入と更新後にタイトルを開き、LifeRPで始められる遊びと使用できる追加要素の表示を導入構成と照合する。〔関連する既存設計 18.4・r5:family/session_rules〕 | [18.4](../development-order.md#u18-4) ／ [04.4](../development-order.md#u04-4) |

<a id="g-80404e4985"></a>
## 見た目・音・手応えの品質

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-9e732bb80a"></a>**シルエットと用途の読みやすさ** | 同じ素材・同じ色の設計違いを通常距離で並べ、形から用途や型式の違いを見分けられるか確かめる。〔関連する既存設計 CORE-R-004・CORE-R-005〕 | [01.1](../development-order.md#u01-1) ／ [10.1](../development-order.md#u10-1)・[11.10](../development-order.md#u11-10) |
| <a id="e-872caa564e"></a>**造形の比率と部品数** | 近景とプレイ距離でモデルを比べ、用途に必要な段差・支点・可動部が読める形状と部品数を選ぶ。〔関連する既存設計 LW-CORE-08・CORE-R-005〕 | [01.1](../development-order.md#u01-1) ／ [10.2](../development-order.md#u10-2)・[11.10](../development-order.md#u11-10) |
| <a id="e-b83e326ff6"></a>**色の段階と陰影の統一** | 既存素材の隣で明るさをそろえ、ハイライト・影・輪郭の色段階が不自然に浮く面を記録する。〔関連する既存設計 Minecraftらしさの採用基準・01.1〕 | [01.1](../development-order.md#u01-1) ／ [10.2](../development-order.md#u10-2)・[11.4](../development-order.md#u11-4) |
| <a id="e-4253d102ba"></a>**動作と接触音の同期** | 手・道具・対象が触れる瞬間を同じ映像と音で比べ、中断して触れなかったときは打音が出ないか確かめる。〔関連する既存設計 CORE-R-002・LW-CORE-12〕 | [02.4](../development-order.md#u02-4) ／ [06.2](../development-order.md#u06-2)・[13.1](../development-order.md#u13-1) |
| <a id="e-92ba0d13c9"></a>**音の方向・距離・遮蔽** | 同じ公演を正面・背後・壁の向こうから聴き、音源の方向と聞こえ方が位置に対応するか記録する。〔関連する既存設計 14.2・r5:family/acoustic_environment〕 | [14.2](../development-order.md#u14-2) ／ [15.5](../development-order.md#u15-5)・[18.4](../development-order.md#u18-4) |
| <a id="e-98c1d91b8f"></a>**材質と荷重で変わる足音** | 同じ人物で床材だけを替え、次に同じ床で歩速・荷の有無を替え、接地時の音を比べる。〔関連する既存設計 LW-CORE-09・CORE-R-003〕 | [02.1](../development-order.md#u02-1) ／ [06.1](../development-order.md#u06-1)・[11.2](../development-order.md#u11-2) |
| <a id="e-b3b957dedf"></a>**取り消せる編集操作** | 部材を仮置き・回転して取り消し、元の図面・資材数と作業位置に戻るか確認する。〔関連する既存設計 08.7・U-11〕 | [08.7](../development-order.md#u08-7) ／ [10.1](../development-order.md#u10-1)・[11.10](../development-order.md#u11-10) |
