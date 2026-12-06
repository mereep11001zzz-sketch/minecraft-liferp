# 素材・工房・家具・建築の制作要素

[制作要素の目次へ](README.md) · [発注順と依存関係](../development-order.md)

[仕事・素材・製作図](#g-3ef53dcb35) · [家具の部材・組立](#g-12e0949c43) · [建築部材・室内](#g-280e1183df) · [街路・扉・施設動線](#g-2df7fc9b24)

<a id="g-3ef53dcb35"></a>
## 仕事・素材・製作図

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-80046a44a2"></a>**勤務記録** | 勤務を途中で引き継ぎ、完了分だけに賃金が発生する。 | [08.1](../development-order.md#u08-1) ／ [12.3](../development-order.md#u12-3)・[18.1](../development-order.md#u18-1) |
| <a id="e-30c803eb18"></a>**素材の加工面** | 木・金属・布・皮・ゴムのうち一材を加工し、元材と加工後の面を並べる。 | [08.2](../development-order.md#u08-2) ／ [10.1](../development-order.md#u10-1)・[10.2](../development-order.md#u10-2) |
| <a id="e-d0fb7623a0"></a>**端材** | 一材を切り、製品に使った量と手元に残る切れ端を合わせる。 | [08.2](../development-order.md#u08-2) ／ [10.4](../development-order.md#u10-4)・[15.3](../development-order.md#u15-3) |
| <a id="e-1146fcb28e"></a>**製造ロット** | 同じ設計の別製造分を分け、どの在庫が同一ロットかを追う。 | [08.2](../development-order.md#u08-2) ／ [10.1](../development-order.md#u10-1)・[12.8](../development-order.md#u12-8) |
| <a id="e-ae4b7854a8"></a>**工房の取付面** | 一つの面を指定し、接続する部材を回して仮置き・取消する。 | [08.7](../development-order.md#u08-7) ／ [10.1](../development-order.md#u10-1)・[10.2](../development-order.md#u10-2)・[11.10](../development-order.md#u11-10) |
| <a id="e-379bba5b5f"></a>**部材表** | 途中の図面から必要な種類・本数を出し、図面を複製しても在庫が増えない。 | [08.7](../development-order.md#u08-7) ／ [08.4](../development-order.md#u08-4)・[08.5](../development-order.md#u08-5) |
| <a id="e-7f1e32fc6d"></a>**木目の向き** | 同じ角材を回転し、組んだ面と木口に現れる模様を比べる。 | [08.7](../development-order.md#u08-7) ／ [10.1](../development-order.md#u10-1)・[10.2](../development-order.md#u10-2) |
| <a id="e-52d30ecd89"></a>**仕立ての注文票** | 依頼主の体型で仕上がった一着を合わせ、設計者・製作者・所有者を確認する。 | [08.3](../development-order.md#u08-3) |
| <a id="e-b8fd6c39d4"></a>**家具の見積** | 張地と座面高を替え、同じ椅子の設計版に対応する部材と費用を読む。 | [08.4](../development-order.md#u08-4) ／ [10.1](../development-order.md#u10-1) |
| <a id="e-47f8d29c95"></a>**改装の寸法図** | 窓や荷下ろし口の一か所を直し、平面・立面・断面と必要資材を更新する。 | [08.5](../development-order.md#u08-5) ／ [10.2](../development-order.md#u10-2)・[10.3](../development-order.md#u10-3) |
| <a id="e-34bda0b483"></a>**試作の比較記録** | 仕上がり・材料費・所要時間を並べ、改良法を伝えた相手の知識に残す。 | [08.6](../development-order.md#u08-6) |

<a id="g-12e0949c43"></a>
## 家具の部材・組立

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-0ed50bc84f"></a>**椅子の脚** | 脚を一本ずつ置き、同じ脚を長椅子へ流用して支持の違いを見る。 | [10.1](../development-order.md#u10-1) ／ [12.9](../development-order.md#u12-9) |
| <a id="e-ad192073fc"></a>**横桟** | 脚と脚をつなぐ位置を替え、座板を支える接合を横から確かめる。 | [10.1](../development-order.md#u10-1) |
| <a id="e-f467a5f6c2"></a>**座板** | 図面の取付面に座板を載せる。旧型の板を外しても椅子本体の履歴が残る。 | [10.1](../development-order.md#u10-1) ／ [12.9](../development-order.md#u12-9) |
| <a id="e-b336778b11"></a>**背板** | 背の傾きを変え、人物を座らせて背中との当たり方を横から見る。 | [10.1](../development-order.md#u10-1) ／ [12.9](../development-order.md#u12-9) |
| <a id="e-a98854425f"></a>**張地** | 同じ椅子の張地だけ替え、図面の材質指定と施工後の座面を見比べる。 | [08.4](../development-order.md#u08-4) ／ [10.1](../development-order.md#u10-1) |
| <a id="e-37f608001a"></a>**クッション** | 同じ座板でクッションを替え、座ったときの腰と足の高さを比べる。 | [10.1](../development-order.md#u10-1) |
| <a id="e-d743563d67"></a>**座面高** | 脚と座面の寸法を変え、異なる体型の足裏と床の関係を施工後に比べる。 | [08.4](../development-order.md#u08-4) ／ [10.1](../development-order.md#u10-1) |

<a id="g-280e1183df"></a>
## 建築部材・室内

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-789ebecdb4"></a>**基礎** | ブロック面に基礎を置き、その上で柱が支持される位置を確かめる。 | [10.2](../development-order.md#u10-2) ／ [10.4](../development-order.md#u10-4)・[15.4](../development-order.md#u15-4) |
| <a id="e-6d19ac2077"></a>**柱** | 柱の割付を変え、荷重を受ける位置と室内の通り幅を確かめる。 | [10.2](../development-order.md#u10-2) ／ [10.3](../development-order.md#u10-3)・[10.4](../development-order.md#u10-4) |
| <a id="e-b4ac3dd1b2"></a>**梁** | 梁の両端を柱の取付面へつなぎ、上部の支持がどこへ伝わるか追う。 | [10.2](../development-order.md#u10-2) ／ [10.4](../development-order.md#u10-4)・[15.4](../development-order.md#u15-4) |
| <a id="e-a30d8f6da6"></a>**床** | 床を施工し、出入口から室内設備まで人物と荷物を通す。 | [10.2](../development-order.md#u10-2) ／ [10.3](../development-order.md#u10-3) |
| <a id="e-a0ffe71d67"></a>**壁の開口** | 同じ壁で開口幅を変え、戸・歩行者・荷物が通るときの余裕を測る。 | [10.2](../development-order.md#u10-2) ／ [10.3](../development-order.md#u10-3)・[11.2](../development-order.md#u11-2) |
| <a id="e-4a1ed14db3"></a>**屋根** | 改装図で屋根の構成を替え、施工後に外形と室内側の納まりを比べる。 | [08.5](../development-order.md#u08-5) ／ [10.3](../development-order.md#u10-3)・[17.3](../development-order.md#u17-3) |
| <a id="e-2853730c1c"></a>**窓** | 図面で窓位置を動かし、施工時に壁の開口と窓が合うかを確認する。 | [08.5](../development-order.md#u08-5) ／ [10.2](../development-order.md#u10-2)・[10.3](../development-order.md#u10-3) |
| <a id="e-3f84dbc911"></a>**階段の納まり** | 改装で階段の位置を動かし、頭上や家具との間を通れるか歩いて確かめる。 | [08.5](../development-order.md#u08-5) ／ [10.2](../development-order.md#u10-2)・[10.3](../development-order.md#u10-3) |
| <a id="e-e6f8f71464"></a>**居住中の通路** | 外装や室内を変え、施工中も入居者が鍵と私物を持って出入りできるか比べる。 | [10.3](../development-order.md#u10-3) ／ [17.3](../development-order.md#u17-3) |
| <a id="e-daacd3bbe6"></a>**瓦礫片** | 壊れた新規部材から分離した片を回収し、残存部と修復材を照合する。 | [10.4](../development-order.md#u10-4) ／ [15.3](../development-order.md#u15-3)・[15.4](../development-order.md#u15-4) |
| <a id="e-8ec441dd8a"></a>**賃貸の鍵** | 契約時に鍵を渡し、退去後は前の入居者の私物と備品を区別する。 | [10.5](../development-order.md#u10-5) ／ [12.6](../development-order.md#u12-6) |

<a id="g-2df7fc9b24"></a>
## 街路・扉・施設動線

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-8503dfb139"></a>**歩道の段差** | 家から店への歩道で立ち止まり、足裏が縁をすり抜けないか横から見る。 | [06.1](../development-order.md#u06-1) ／ [06.5](../development-order.md#u06-5)・[07.1](../development-order.md#u07-1) |
| <a id="e-1701af4ec8"></a>**横断の待ち時間** | 横断地点に着いてから渡り切るまでを操作し、生活暦と別に体感を確認する。 | [06.1](../development-order.md#u06-1) ／ [06.4](../development-order.md#u06-4)・[07.1](../development-order.md#u07-1) |
| <a id="e-731a446b73"></a>**扉の蝶番** | 支点と開く向きを決め、一枚の戸を手前・奥から動かして軌道を見る。 | [06.2](../development-order.md#u06-2) ／ [10.2](../development-order.md#u10-2) |
| <a id="e-37190637b7"></a>**扉の可動域** | 扉の途中に荷物を置き、戸が止まる角度とどかした後の開き方を比べる。 | [06.2](../development-order.md#u06-2) ／ [10.2](../development-order.md#u10-2)・[11.2](../development-order.md#u11-2) |
| <a id="e-25a8c7b258"></a>**通れない時の経路** | 同じ閉鎖でも、別の道を知る住民と知らない住民がどこへ向かうか追う。 | [06.3](../development-order.md#u06-3) ／ [11.6](../development-order.md#u11-6)・[17.2](../development-order.md#u17-2) |
| <a id="e-2cc93c2ccb"></a>**横断待ちの再開位置** | 横断待ちで保存し、再開時の安全な立ち位置と持っている品を照合する。 | [06.4](../development-order.md#u06-4) ／ [06.5](../development-order.md#u06-5)・[17.1](../development-order.md#u17-1) |
| <a id="e-44bae608ab"></a>**上階への通路** | 階段・斜路・エレベーターを一経路ずつ通り、表玄関から上階へ着けるか試す。 | [06.5](../development-order.md#u06-5) ／ [10.2](../development-order.md#u10-2) |
| <a id="e-90a4e13229"></a>**搬入口** | 歩行者と台車を同じ入口へ進め、譲る場所と荷受け先までの経路を確認する。 | [06.5](../development-order.md#u06-5) ／ [10.2](../development-order.md#u10-2)・[11.2](../development-order.md#u11-2) |
