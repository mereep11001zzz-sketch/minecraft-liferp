# 地形・気候・作物・動物の制作要素

[制作要素の目次へ](README.md) · [発注順と依存関係](../development-order.md)

[P0で最初に歩く一流域と採用条件](../specs/09.1-natural-environment.md)

[土地・作物・動物](#g-9e699b8aea) · [地形・水文・土壌](#g-92b33699b9) · [気候・天候・季節と外気温](#g-5244338b0f)

<a id="g-9e699b8aea"></a>
## 土地・作物・動物

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-3d1e816c4f"></a>**流域** | 雨の前後に上流と下流の同じ地点を見て、集水と流出先をたどる。 | [09.1](../development-order.md#u09-1) ／ [15.1](../development-order.md#u15-1)・[17.1](../development-order.md#u17-1) |
| <a id="e-b902247830"></a>**地質** | 地表と採取地点を照合し、その土地の資源の出所を記録する。 | [09.1](../development-order.md#u09-1) ／ [09.7](../development-order.md#u09-7)・[17.1](../development-order.md#u17-1) |
| <a id="e-856853eb6a"></a>**作物の生育** | 同じ作物を水条件の違う二地点で育て、収穫後の残量を比べる。 | [09.2](../development-order.md#u09-2) ／ [09.6](../development-order.md#u09-6)・[09.7](../development-order.md#u09-7) |
| <a id="e-0c35e60c30"></a>**採取跡** | 切り株・採掘跡・漁場の一例を再訪し、収穫時の消費とその後の再生を照合する。 | [09.7](../development-order.md#u09-7) ／ [17.4](../development-order.md#u17-4) |
| <a id="e-c147afc51b"></a>**動物の骨格** | 一種の足・ひれ・翼のうち使う部位を決め、接地・遊泳・飛行時の姿勢を比べる。 | [09.3](../development-order.md#u09-3) ／ [09.4](../development-order.md#u09-4)・[13.6](../development-order.md#u13-6) |
| <a id="e-b674bdf45b"></a>**生息場所** | 一匹を追い、摂食・休息にその種が使う場所へ戻れるか確かめる。 | [09.3](../development-order.md#u09-3) ／ [09.4](../development-order.md#u09-4)・[09.6](../development-order.md#u09-6) |
| <a id="e-bded2f78df"></a>**飼育当番** | 飼い主を保持したまま当番を替え、給餌・給水の受持ちと残量を引き継ぐ。 | [09.4](../development-order.md#u09-4) ／ [09.5](../development-order.md#u09-5) |
| <a id="e-17e8ea30ba"></a>**鼻の長さ** | 同種の親子を同じ横向きで並べ、個体ごとの輪郭と成長を見比べる。 | [09.5](../development-order.md#u09-5) |
| <a id="e-6681bf0ffd"></a>**毛量** | 同じ角度の立ち姿で毛の輪郭を比べ、保存後も同じ個体差が続く。 | [09.5](../development-order.md#u09-5) |
| <a id="e-cf94826857"></a>**繁殖系統** | 子から両親へ記録をたどり、別の飼育者が同じ個体の世話を引き継ぐ。 | [09.5](../development-order.md#u09-5) |
| <a id="e-10951399c3"></a>**果樹の受粉** | 開花した同じ木への訪花を追い、結実と収穫済みの数を再訪後にも照合する。 | [09.6](../development-order.md#u09-6) |

<a id="g-92b33699b9"></a>
## 地形・水文・土壌

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-5a502058d0"></a>**標高と高低差** | 同じ川沿いの高台と低地を断面で読み、水の流れる先・橋の位置・避難先に重ねる。〔追加設計案（L-REG-001の地形を細分）〕 | [09.1](../development-order.md#u09-1) ／ [06.1](../development-order.md#u06-1)・[15.4](../development-order.md#u15-4)・[17.1](../development-order.md#u17-1) |
| <a id="e-21f58988cf"></a>**斜面の傾斜** | 同じ高低差に緩い道と急な道を置き、街路の取り回し・造成する床の高さを比べる。〔追加設計案（PLAY-06の地勢を細分）〕 | [09.1](../development-order.md#u09-1) ／ [06.1](../development-order.md#u06-1)・[10.2](../development-order.md#u10-2)・[17.1](../development-order.md#u17-1) |
| <a id="e-275ec75601"></a>**地形の起伏と谷筋** | 稜線・谷・平地を同じ地図に示し、谷筋の流路をまたぐ道路の位置を追う。〔追加設計案（L-REG-001の地形を細分）〕 | [09.1](../development-order.md#u09-1) ／ [15.1](../development-order.md#u15-1)・[17.1](../development-order.md#u17-1) |
| <a id="e-bb0b6fcd3a"></a>**河川の水位** | 降雨の前後に同じ岸の目印で水位を読む。後に橋と道を置き、通れる経路と退避先の変化を確認する。〔関連する既存設計 EC-001・EC-003〕 | [09.1](../development-order.md#u09-1) ／ [06.3](../development-order.md#u06-3)・[15.4](../development-order.md#u15-4) |
| <a id="e-e493d31225"></a>**海岸の潮位** | 同じ岸を満潮・干潮で比較し、陸と水域の境界と船着場の接岸位置を確かめる。〔関連する既存設計 ECO-R-004〕 | [09.1](../development-order.md#u09-1) ／ [09.3](../development-order.md#u09-3)・[11.8](../development-order.md#u11-8) |
| <a id="e-975e6faa7f"></a>**地下水位** | 上流の水収支と井戸の水頭を別々に記録し、汲み上げた量が同じ水源から一度だけ減るか照合する。〔関連する既存設計 EC-001・EC-002・ECO-R-002〕 | [15.1](../development-order.md#u15-1) ／ [09.1](../development-order.md#u09-1) |
| <a id="e-f91bd47089"></a>**土壌の保水と根域** | 同じ種と給水量で土の条件を変え、根域の水分とその後の発芽・生育を見比べる。〔関連する既存設計 EC-007・ECO-R-007〕 | [09.2](../development-order.md#u09-2) ／ [09.6](../development-order.md#u09-6)・[09.7](../development-order.md#u09-7) |
| <a id="e-7f50d497e5"></a>**湿地と岸辺** | 岸の高低と水域を照合し、水際の植生・動物・歩行者が実際に使える場所を確かめる。〔関連する既存設計 EC-004・EC-008〕 | [09.1](../development-order.md#u09-1) ／ [09.3](../development-order.md#u09-3)・[17.1](../development-order.md#u17-1) |
| <a id="e-76cb58804e"></a>**資源・鉱床の分布** | 採れる資源の位置・残量を地図に置き、集落の産業や搬出路がその場所に結び付くか追う。〔関連する既存設計 L-REG-001・r5:family/geology_deposit〕 | [09.1](../development-order.md#u09-1) ／ [09.7](../development-order.md#u09-7)・[17.1](../development-order.md#u17-1) |

<a id="g-5244338b0f"></a>
## 気候・天候・季節と外気温

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-8ce623e119"></a>**地域の気候** | 一地域の季節別の気温・降水傾向と、その日の観測を記録する。地区生成後、同じ季節の乾燥地と雪の多い地区で、水の得方・建物の工夫を比べる。文化と所得は個別の条件にする。〔関連する既存設計 L-REG-003・LIFE-N035〕 | [09.1](../development-order.md#u09-1) ／ [17.1](../development-order.md#u17-1)・[17.2](../development-order.md#u17-2)・[17.3](../development-order.md#u17-3) |
| <a id="e-1efa3da639"></a>**季節と生物季節** | 最初の流域では同じ地点を季節別の比較条件で観測する。作物・果樹の導入後、芽・花・葉・収穫可能時期を同じ生活暦で追う。季節換算は未確定。〔関連する既存設計 EC-006・ECO-R-006〕 | [09.1](../development-order.md#u09-1) ／ [09.6](../development-order.md#u09-6)・[09.7](../development-order.md#u09-7)・[18.1](../development-order.md#u18-1) |
| <a id="e-95a6109d1d"></a>**天候の観測と予報** | ある時点の予報と後の現地観測を分けて記録し、予報を聞いた住民だけが外出・大会準備を見直す。〔関連する既存設計 EC-005〕 | [09.1](../development-order.md#u09-1) ／ [03.1](../development-order.md#u03-1)・[13.7](../development-order.md#u13-7)・[15.4](../development-order.md#u15-4) |
| <a id="e-216d0985b5"></a>**降雨と雨よけ** | 最初の流域で草地・岸に雨を降らせ、水の集まる先を追う。街区では軒下と屋外を比べ、衣服・葉・路面の濡れと排水先を照合する。〔関連する既存設計 ECO-R-005・LIFE-R-011〕 | [09.1](../development-order.md#u09-1) ／ [04.6](../development-order.md#u04-6)・[06.2](../development-order.md#u06-2)・[15.3](../development-order.md#u15-3) |
| <a id="e-02c5e99301"></a>**降雪と積雪** | 同じ道を降雪前・積雪時・除雪後に通り、歩ける幅と使える経路が戻るか確かめる。〔関連する既存設計 L-REG-011・LIFE-N035〕 | [09.1](../development-order.md#u09-1) ／ [06.3](../development-order.md#u06-3)・[11.1](../development-order.md#u11-1)・[15.3](../development-order.md#u15-3) |
| <a id="e-96e89d7748"></a>**外気温** | 屋外の空気の温度を同じ時刻・位置・天候で記録し、住民・植物・建物が同じ観測値を参照できるか確かめる。〔関連する既存設計 LIFE-N035・EC-005〕 | [09.1](../development-order.md#u09-1) ／ [04.6](../development-order.md#u04-6)・[09.2](../development-order.md#u09-2)・[15.2](../development-order.md#u15-2) |
| <a id="e-366d06c833"></a>**風向・風の強さ** | 同じ時刻に開けた道と建物の風下で風を比較し、衣服の乾き方や花粉の運ばれ方を追う。〔追加設計案〕 | [09.1](../development-order.md#u09-1) ／ [04.6](../development-order.md#u04-6)・[09.6](../development-order.md#u09-6)・[17.2](../development-order.md#u17-2) |
| <a id="e-f530f46a3c"></a>**空気の湿度** | 同じ気温で湿り具合だけを変え、干した同じ服の水分と、室内の結露を別々に読む。〔追加設計案（CORE-R-009に接続）〕 | [09.1](../development-order.md#u09-1) ／ [04.6](../development-order.md#u04-6)・[15.2](../development-order.md#u15-2) |
| <a id="e-3c5ecf67dc"></a>**日照と日陰** | 同じ時刻・天候で建物の影と日なたを比較し、届く光と地表の温まり方を観察する。〔追加設計案（ECO-R-027に接続）〕 | [09.1](../development-order.md#u09-1) ／ [09.2](../development-order.md#u09-2)・[10.2](../development-order.md#u10-2)・[15.2](../development-order.md#u15-2) |
| <a id="e-c04cfcc461"></a>**微気候** | 同じ地域の温室、樹陰、舗装路で観測点を分け、広域の天候を保ったまま局所の気温・湿度の差を測る。〔関連する既存設計 EC-027・ECO-R-027（屋外の比較地点は追加設計案）〕 | [09.1](../development-order.md#u09-1) ／ [09.2](../development-order.md#u09-2)・[15.2](../development-order.md#u15-2)・[17.2](../development-order.md#u17-2) |
| <a id="e-fb8b277984"></a>**凍結と融解** | 同じ水たまりを冷えた時と暖まった時に見直し、氷・液体の量と通行／取水条件を確かめる。〔関連する既存設計 EC-026〕 | [09.1](../development-order.md#u09-1) ／ [06.3](../development-order.md#u06-3)・[09.3](../development-order.md#u09-3)・[15.1](../development-order.md#u15-1) |
| <a id="e-95fc09273e"></a>**蒸発** | 離れて再訪した水面の減少量を、取水・流出分と区別して記録する。〔関連する既存設計 EC-026〕 | [09.1](../development-order.md#u09-1) ／ [04.6](../development-order.md#u04-6)・[09.2](../development-order.md#u09-2) |
