# 身体・顔・衣服・動作の制作要素

[制作要素の目次へ](README.md) · [01.0 自然な素体の仕様](../specs/01.0-natural-body.md) · [発注順と依存関係](../development-order.md)

[素体・顔・髪](#g-e8095e172d) · [衣服・型紙・試着](#g-074baa6951) · [身体の動き・接触](#g-44f90316c0)

<a id="g-e8095e172d"></a>
## 素体・顔・髪

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-1a3cd6e990"></a>**素体の輪郭** | 既決の人物を無地の素体表示で立たせ、同じ縮尺の正面・側面・背面を原本と照合する。肩から腰への幅の変化と、腕・脚の筋肉の量感を通常のプレイ距離でも読み取れるかを見る。 | [01.0](../development-order.md#u01-0) ／ [01.1](../development-order.md#u01-1)・[01.2](../development-order.md#u01-2)・[04.4](../development-order.md#u04-4) |
| <a id="e-623291b641"></a>**肩の回転支点** | 上着を外した素体で腕を上げて戻し、肩から上腕へのつながりと、静止時の肩の線へ戻る位置を比べる。 | [01.0](../development-order.md#u01-0) ／ [01.1](../development-order.md#u01-1)・[01.2](../development-order.md#u01-2)・[02.6](../development-order.md#u02-6) |
| <a id="e-ce867f1660"></a>**肘の回転支点** | 真横から前腕を曲げて戻し、肘の曲がり目が上腕と前腕の境に残るかを見る。上着を合わせるときは同じ姿勢を使う。 | [01.0](../development-order.md#u01-0) ／ [01.1](../development-order.md#u01-1)・[01.2](../development-order.md#u01-2)・[02.6](../development-order.md#u02-6) |
| <a id="e-bc982aed8f"></a>**胸郭と背中の厚み** | 素体を真横と斜めから見て、胸元・背中・腹部の奥行きを原本と照合する。輪郭が分かる無地の状態で立ち姿を並べる。 | [01.0](../development-order.md#u01-0) ／ [01.1](../development-order.md#u01-1)・[01.2](../development-order.md#u01-2) |
| <a id="e-e24d0b92b2"></a>**腰と骨盤の輪郭** | 正面と背面で、胴から腰、骨盤、太腿へ幅がどう移るかを比べる。くびれや骨盤幅は選んだ人物の原本に合わせる。 | [01.0](../development-order.md#u01-0) ／ [01.1](../development-order.md#u01-1)・[01.2](../development-order.md#u01-2) |
| <a id="e-bf49083987"></a>**股関節と膝の位置** | 同じ床に立った側面像で股関節・膝・足首の高さを追い、素体の輪郭と関節の支点を照合する。後の歩行と着座では同じ支点を使う。 | [01.0](../development-order.md#u01-0) ／ [02.1](../development-order.md#u02-1)・[02.3](../development-order.md#u02-3) |
| <a id="e-b30913fc40"></a>**肩幅** | 肩幅だけを変え、同じ上着の袖付けが肩に残るか見る。 | [01.2](../development-order.md#u01-2) ／ [01.4](../development-order.md#u01-4)・[08.3](../development-order.md#u08-3) |
| <a id="e-26fde382b4"></a>**腕の長さ** | 腕長が異なる二人で、同じ袖口と取手への届き方を比べる。 | [01.2](../development-order.md#u01-2) ／ [02.6](../development-order.md#u02-6)・[08.3](../development-order.md#u08-3) |
| <a id="e-4be0f2ca90"></a>**胴回り** | 胴回りを変え、正面と横で身頃の余裕を見る。 | [01.2](../development-order.md#u01-2) ／ [01.4](../development-order.md#u01-4)・[08.3](../development-order.md#u08-3) |
| <a id="e-45a21def46"></a>**顔の輪郭** | 髪型を固定し、同じ顔の正面・横顔を通常距離で見比べる。 | [01.3](../development-order.md#u01-3) ／ [04.4](../development-order.md#u04-4) |
| <a id="e-53e68fbd8e"></a>**肌色** | 同じ照明で肌色だけを替え、保存後に同じ設定を読み戻す。 | [01.3](../development-order.md#u01-3) ／ [04.4](../development-order.md#u04-4) |
| <a id="e-abaca88402"></a>**まぶたの形** | 閉じたときに顔の面に沿う形を確認し、眠った人物で見直す。 | [01.3](../development-order.md#u01-3) ／ [04.1](../development-order.md#u04-1)・[02.1](../development-order.md#u02-1) |
| <a id="e-83936ee0eb"></a>**前髪** | 前髪を替え、正面で生え際と目元の見え方を比べる。 | [01.3](../development-order.md#u01-3) ／ [01.5](../development-order.md#u01-5) |
| <a id="e-1d9b249e59"></a>**後ろ髪** | 後ろ髪を替え、側面と背面で首と襟との重なりを見る。 | [01.3](../development-order.md#u01-3) ／ [01.5](../development-order.md#u01-5) |
| <a id="e-3e5d576694"></a>**髪の結び位置** | 結い目を変えてほどき直し、元の長さと襟との干渉を比べる。 | [01.5](../development-order.md#u01-5) |

<a id="g-074baa6951"></a>
## 衣服・型紙・試着

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-35b86ad1c6"></a>**基礎服** | 上着を脱いだ直後と再参加後に、同じ下の服が見えるか確認する。 | [01.1](../development-order.md#u01-1) ／ [01.2](../development-order.md#u01-2)・[04.4](../development-order.md#u04-4) |
| <a id="e-82139ef0fe"></a>**上着の袖** | 横から肘を曲げて戻し、袖の途中から腕が出る瞬間を探す。 | [01.1](../development-order.md#u01-1) ／ [01.2](../development-order.md#u01-2)・[01.4](../development-order.md#u01-4)・[08.3](../development-order.md#u08-3) |
| <a id="e-01b82eeca2"></a>**袖口** | 立ち姿と腕上げで、袖の端と手首の位置を比べる。 | [01.1](../development-order.md#u01-1) ／ [01.2](../development-order.md#u01-2)・[01.4](../development-order.md#u01-4) |
| <a id="e-156bcfbd4c"></a>**襟** | 腕を下ろした背面で、髪先と襟の重なりが元に戻るか見る。 | [01.1](../development-order.md#u01-1) ／ [01.4](../development-order.md#u01-4)・[01.5](../development-order.md#u01-5) |
| <a id="e-3230fb68c3"></a>**身頃** | 袖を残して身頃の形を替え、脇の接ぎ目と裾を見る。 | [01.4](../development-order.md#u01-4) ／ [08.3](../development-order.md#u08-3) |
| <a id="e-796c98ba5f"></a>**フード** | 上げた姿と下ろした姿で、髪への干渉と首元の厚みを比べる。 | [01.4](../development-order.md#u01-4) ／ [08.3](../development-order.md#u08-3) |
| <a id="e-5a39ee44af"></a>**服の型紙** | 部位の組み合わせを一版として保存し、別人物に同じ版を着せる。 | [01.4](../development-order.md#u01-4) ／ [08.3](../development-order.md#u08-3) |
| <a id="e-e607dcac9f"></a>**生地のUV** | 同じ生地が袖側面だけ引き伸ばされないか、肘を曲げて見る。 | [01.1](../development-order.md#u01-1) ／ [01.4](../development-order.md#u01-4)・[08.3](../development-order.md#u08-3) |
| <a id="e-d0b73f4e55"></a>**生地の画素密度** | 袖と身頃を同じ距離・照明で並べ、継ぎ目で布目の一画素だけが大きく見えないか確認する。 | [01.1](../development-order.md#u01-1) ／ [01.4](../development-order.md#u01-4)・[08.3](../development-order.md#u08-3) |
| <a id="e-7a88269530"></a>**重ね順** | 生地を重ね、縁と継ぎ目が正面と側面でどう見えるか確かめる。 | [01.4](../development-order.md#u01-4) ／ [08.3](../development-order.md#u08-3) |
| <a id="e-85a2205492"></a>**着用スロット** | 確定した一着の所在を装備と所持の間で移し、再参加して数える。 | [01.1](../development-order.md#u01-1) ／ [04.4](../development-order.md#u04-4)・[05.5](../development-order.md#u05-5) |
| <a id="e-077e4a9d68"></a>**試着プレビュー** | 試着中の姿は本人だけに見える。取消後の見た目と視点操作を確かめる。 | [01.1](../development-order.md#u01-1) ／ [05.5](../development-order.md#u05-5) |
| <a id="e-5bfac3abeb"></a>**衣服の個体ID** | 脱いで収納し、入り直した後も同じ一着を追える。型紙が同じ二着は別々に数える。 | [01.1](../development-order.md#u01-1) ／ [02.2](../development-order.md#u02-2)・[05.1](../development-order.md#u05-1)・[04.6](../development-order.md#u04-6) |
| <a id="e-b144ea04d6"></a>**衣服の所有者** | 借りて持つ状態と購入した状態を比べる。店頭で試着を取り消しても店の所有が続く。 | [01.1](../development-order.md#u01-1) ／ [05.1](../development-order.md#u05-1)・[05.5](../development-order.md#u05-5) |

<a id="g-44f90316c0"></a>
## 身体の動き・接触

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-835a08b67c"></a>**足裏の接地** | 止まる一歩を横から見て、足が床を滑る位置を特定する。 | [02.1](../development-order.md#u02-1) ／ [02.3](../development-order.md#u02-3)・[06.1](../development-order.md#u06-1) |
| <a id="e-fd1bfbe7d8"></a>**歩幅** | 体格と疲れを変え、歩行から停止までの足運びを見比べる。 | [02.1](../development-order.md#u02-1) ／ [06.1](../development-order.md#u06-1)・[13.1](../development-order.md#u13-1) |
| <a id="e-bb8d96e13e"></a>**視線** | 顔を向ける途中と止めた時の目線を、実際の相手・取手と比べる。 | [02.1](../development-order.md#u02-1) ／ [03.2](../development-order.md#u03-2)・[02.6](../development-order.md#u02-6) |
| <a id="e-3b4614b6e4"></a>**まばたき** | 歩行から停止する一往復で、まぶたが閉じて開く間を横顔から確認する。 | [02.1](../development-order.md#u02-1) ／ [03.2](../development-order.md#u03-2)・[04.1](../development-order.md#u04-1) |
| <a id="e-d4681055d6"></a>**呼吸** | 立ち止まった胸元と就寝中の布団を見比べ、呼吸の動きが服や寝具と合うかを見る。 | [02.1](../development-order.md#u02-1) ／ [03.2](../development-order.md#u03-2)・[04.1](../development-order.md#u04-1) |
| <a id="e-280a38babe"></a>**口の動き** | 会話する二人を並べ、発話・聞き返しと口が動く時機を比べる。 | [03.2](../development-order.md#u03-2) ／ [03.3](../development-order.md#u03-3) |
| <a id="e-ba6c465112"></a>**把持位置** | 同じ道具を持ち替え、握る手と取手の位置を確認する。 | [02.4](../development-order.md#u02-4) ／ [02.6](../development-order.md#u02-6)・[08.2](../development-order.md#u08-2) |
| <a id="e-cd83b6e9db"></a>**接触音** | 道具が対象に触れた瞬間と、素材に応じて音が出る瞬間を合わせる。 | [02.4](../development-order.md#u02-4) ／ [08.2](../development-order.md#u08-2)・[13.1](../development-order.md#u13-1) |
| <a id="e-190f14ac69"></a>**腰と座面の接触** | 同じ人物を座らせて立たせ、横から腰・座面・足元の高さを見る。 | [02.3](../development-order.md#u02-3) ／ [10.1](../development-order.md#u10-1)・[11.1](../development-order.md#u11-1) |
| <a id="e-1693751c40"></a>**座席の占有** | 二人が同じ席を選び、先に座った一人だけが使用者に残るか確かめる。 | [02.3](../development-order.md#u02-3) ／ [10.1](../development-order.md#u10-1)・[11.6](../development-order.md#u11-6) |
| <a id="e-b272373db2"></a>**品物の所在** | 借りた一品を棚から手、箱へ移し、所有者と実際の所在を照合する。 | [02.2](../development-order.md#u02-2) ／ [05.1](../development-order.md#u05-1)・[11.2](../development-order.md#u11-2) |
| <a id="e-b9ddff1700"></a>**荷物の仮置き** | 両手の荷を台に置いて別の品を渡す。中断後も台の荷を指せる。 | [02.5](../development-order.md#u02-5) ／ [11.2](../development-order.md#u11-2) |
| <a id="e-6e88b0d4fc"></a>**取る動作の順番** | 視線・手伸ばし・握り・持上げの間を変え、握る前に品が動かないか見る。 | [02.6](../development-order.md#u02-6) ／ [08.2](../development-order.md#u08-2) |
| <a id="e-567026f00c"></a>**手の届く範囲** | 二つの腕長で同じ取手を狙う。届かない側は品を元の場所に残す。 | [02.6](../development-order.md#u02-6) |
| <a id="e-72de0779d9"></a>**重力による落下と着地** | 手を離す位置を棚の中央と棚の外で変える。後者は床で止まり、再参加後の品と支持面を照合できる。〔追加設計案・参照 02.2・02.5。地上での落下を対象にする。〕 | [02.2](../development-order.md#u02-2) ／ [02.5](../development-order.md#u02-5)・[10.1](../development-order.md#u10-1) |
