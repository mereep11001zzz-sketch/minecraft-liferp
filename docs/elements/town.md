# 街の設備・住民支援・地域生成の制作要素

[制作要素の目次へ](README.md) · [発注順と依存関係](../development-order.md)

[給排水・設備・通信](#g-1b7ef26de9) · [被災・復旧](#g-e37b5700a3) · [ケア・行政・組織](#g-8392f0797d) · [地域の成立・変化](#g-cef0675ead) · [室内環境・温度と熱の授受](#g-151328aa9d) · [災害と地盤の変化](#g-86a9d2ae98)

<a id="g-1b7ef26de9"></a>
## 給排水・設備・通信

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-0c2dee0d31"></a>**取水地点** | 地域に合う井戸や共同水場を選び、取り出した水量と供給先を照合する。 | [15.1](../development-order.md#u15-1) ／ [15.4](../development-order.md#u15-4)・[17.1](../development-order.md#u17-1)・[17.2](../development-order.md#u17-2) |
| <a id="e-18f9959bc3"></a>**給水の受け口** | 家の蛇口や容器へ水を入れ、家庭の備蓄と引渡量を比べる。 | [15.1](../development-order.md#u15-1) ／ [15.4](../development-order.md#u15-4)・[17.2](../development-order.md#u17-2) |
| <a id="e-a86876d35e"></a>**電気の供給回路** | 一区間を遮断し、接続した照明や冷蔵設備だけが止まるかを見る。 | [15.2](../development-order.md#u15-2) ／ [15.4](../development-order.md#u15-4) |
| <a id="e-e02835ff0a"></a>**暖冷房・換気系統** | 一室の設備を停止・復帰させ、接続先の稼働状態を照合する。 | [15.2](../development-order.md#u15-2) ／ [15.4](../development-order.md#u15-4) |
| <a id="e-f8841e5531"></a>**燃料の供給系統** | 供給停止と再開を切り替え、利用先と料金の記録を確認する。 | [15.2](../development-order.md#u15-2) ／ [15.4](../development-order.md#u15-4) |
| <a id="e-73b1d80233"></a>**通信回線の稼働状態** | 一つの回線を止め、つながる地区と途切れる地区を確認する。 | [15.2](../development-order.md#u15-2) ／ [15.5](../development-order.md#u15-5) |
| <a id="e-6623b96bd2"></a>**排水の回収先** | 引き渡された排水を一回受領し、使用元の水が再び減らないかを見る。 | [15.3](../development-order.md#u15-3) ／ [15.4](../development-order.md#u15-4) |
| <a id="e-940733ecbc"></a>**廃材の回収荷** | 廃材を積んで処理先へ渡し、残量と回収費を追う。 | [15.3](../development-order.md#u15-3) ／ [15.4](../development-order.md#u15-4) |
| <a id="e-433104e17a"></a>**伝言の配達記録** | 未達の住民を残して通信を復旧し、同じ伝言が一度だけ届くか確かめる。 | [15.5](../development-order.md#u15-5) |

<a id="g-e37b5700a3"></a>
## 被災・復旧

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-f9daf44d47"></a>**災害の予兆** | 一事象の予兆が、現地の音・表示・住民の避難につながるか見る。 | [15.4](../development-order.md#u15-4) |
| <a id="e-eb49f7c3b4"></a>**代替供給先** | 寸断した一街区で別の給水先を使い、復旧後の残量を照合する。 | [15.4](../development-order.md#u15-4) |
| <a id="e-ab82d1ee52"></a>**仮住居の割当** | 一世帯の避難先を割り当て、帰宅時に同じ人と持ち物を引き継ぐ。 | [15.4](../development-order.md#u15-4) |
| <a id="e-d74ed1058a"></a>**街区の復旧状況** | 修理・回収・再開店の順に一街区を開け直し、各現物の履歴を追う。 | [15.4](../development-order.md#u15-4) |

<a id="g-8392f0797d"></a>
## ケア・行政・組織

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-94f31a61cb"></a>**支援への同意** | 当人の同意と初回担当を同じ案件に記録し、復帰できるか見る。 | [16.1](../development-order.md#u16-1) ／ [16.5](../development-order.md#u16-5)・[15.4](../development-order.md#u15-4)・[17.4](../development-order.md#u17-4) |
| <a id="e-5bada9deda"></a>**介助担当の引継ぎ** | 同じ案件の担当者を交代し、次の約束と引受状況を確認する。 | [16.5](../development-order.md#u16-5) |
| <a id="e-a239576237"></a>**組織の役割** | 住民が役割に就いた時と離れた時で、行える組織操作を比べる。 | [16.3](../development-order.md#u16-3) ／ [16.2](../development-order.md#u16-2)・[16.4](../development-order.md#u16-4) |
| <a id="e-6595c9a7be"></a>**工事の許可記録** | 工事の申請先と決定者をたどり、決定した設備だけに反映する。 | [16.2](../development-order.md#u16-2) ／ [16.4](../development-order.md#u16-4)・[17.1](../development-order.md#u17-1) |
| <a id="e-1f14d2da62"></a>**公共予算の支出** | 一事業の決定と支出を結び、設備に使われた額を確認する。 | [16.2](../development-order.md#u16-2) ／ [17.1](../development-order.md#u17-1) |
| <a id="e-be0aef3e15"></a>**事件の証言記録** | 同じ出来事の目撃者・未目撃者を分け、聞き取った内容と出典を照合する。 | [16.4](../development-order.md#u16-4) |
| <a id="e-9d1f264738"></a>**預り品の返還** | 一件の終結後、預り品が元の持ち主に一度だけ返るか見る。 | [16.4](../development-order.md#u16-4) |
| <a id="e-789ff27dc8"></a>**処分への異議** | 同じ事件に異議を結び、終了後の権限と生活への復帰を確認する。 | [16.4](../development-order.md#u16-4) |

<a id="g-cef0675ead"></a>
## 地域の成立・変化

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-85e7dbc84c"></a>**街の成立履歴** | 地形・資源から移住や交易が起きた順をたどり、街路の位置を説明できる。 | [17.1](../development-order.md#u17-1) ／ [17.3](../development-order.md#u17-3)・[17.4](../development-order.md#u17-4) |
| <a id="e-57778d936b"></a>**施設の生成位置** | 採用済みの施設を新規範囲へ置き、再読込で同じ建物が増えないか見る。 | [17.1](../development-order.md#u17-1) ／ [17.2](../development-order.md#u17-2)・[17.3](../development-order.md#u17-3) |
| <a id="e-a820e78395"></a>**住居と世帯の割当** | 生成された住民が割り当て先の家から日課へ出発できる。 | [17.1](../development-order.md#u17-1) ／ [17.2](../development-order.md#u17-2)・[18.3](../development-order.md#u18-3) |
| <a id="e-56c2eb10d8"></a>**地区別の通学・通勤経路** | 二地区で家から同じ目的の施設へ歩き、所要時間と出費を比べる。 | [17.2](../development-order.md#u17-2) ／ [17.4](../development-order.md#u17-4) |
| <a id="e-7e907f1f0b"></a>**代替施設への経路** | 近所に必要な施設がない地区で、行商や近隣地区までの経路を試す。 | [17.2](../development-order.md#u17-2) ／ [17.4](../development-order.md#u17-4) |
| <a id="e-2cae91dd1c"></a>**街並みの工法履歴** | 指定シードの建物を平面・断面で比べ、外装や裏口を決めた履歴をたどる。 | [17.3](../development-order.md#u17-3) ／ [17.4](../development-order.md#u17-4) |
| <a id="e-4424e02db8"></a>**産業変化後の空室** | 休鉱など一つの変化の後、転居した世帯と空いた住居を追う。 | [17.4](../development-order.md#u17-4) |
| <a id="e-ee2591b6bf"></a>**産業変化後の客足** | 交通や雇用が変わったとき、同じ店に通う住民と来店数を比べる。 | [17.4](../development-order.md#u17-4) |

<a id="g-151328aa9d"></a>
## 室内環境・温度と熱の授受

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-a60ea296e2"></a>**室温と空調の届く範囲** | 同じ外気で暖冷房を一室だけ動かし、扉の開閉前後に操作室と隣室の温度を照合する。〔関連する既存設計 L-REG-017・LIFE-N024〕 | [15.2](../development-order.md#u15-2) ／ [04.1](../development-order.md#u04-1)・[10.2](../development-order.md#u10-2)・[15.4](../development-order.md#u15-4) |
| <a id="e-6ea7be17fc"></a>**結露と漏水** | 屋内で結露した面と配管が漏れた場所の水を識別し、換気と修繕のどちらで濡れが収まるかを見る。〔関連する既存設計 CORE-R-009〕 | [15.2](../development-order.md#u15-2) ／ [10.3](../development-order.md#u10-3)・[15.3](../development-order.md#u15-3) |
| <a id="e-596c6610fe"></a>**壁・窓の断熱** | 同じ容積・外気・暖房入力の部屋で、壁または窓の仕様だけを替え、停止後の室温推移を比べる。〔追加設計案（L-REG-017に接続）〕 | [10.2](../development-order.md#u10-2) ／ [10.3](../development-order.md#u10-3)・[15.2](../development-order.md#u15-2) |
| <a id="e-2fab1764b7"></a>**冷蔵庫内の温度** | 一台を停電・復電させ、庫内と食品の温度がどの時点から変わるか同じ記録で確認する。〔関連する既存設計 15.2・LIFE-N024〕 | [15.2](../development-order.md#u15-2) ／ [04.5](../development-order.md#u04-5)・[12.7](../development-order.md#u12-7) |

<a id="g-86a9d2ae98"></a>
## 災害と地盤の変化

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-b3c23b3c7a"></a>**浸水域と引き水** | 増水中・引水後に同じ橋と家を訪れ、通行止め、残った泥、住民の帰路が順にどう変わるか確かめる。〔関連する既存設計 EC-003・ECO-R-003〕 | [15.4](../development-order.md#u15-4) ／ [06.3](../development-order.md#u06-3)・[09.7](../development-order.md#u09-7)・[10.4](../development-order.md#u10-4) |
| <a id="e-fd3293961b"></a>**地盤の揺れと建物の支持** | 同じ揺れを新規物理建築に与え、支点の変化・分離部材・瓦礫のIDと、隣の保護建築を保存前後で照合する。〔関連する既存設計 EC-025〕 | [10.4](../development-order.md#u10-4) ／ [15.4](../development-order.md#u15-4) |
| <a id="e-c5354ad73e"></a>**局所火災と避難経路** | 同じ街区で一か所を使えなくし、知らせを受けた人の迂回、集合、生活への帰還を追う。〔関連する既存設計 15.4・U-12〕 | [15.4](../development-order.md#u15-4) ／ [06.3](../development-order.md#u06-3)・[16.1](../development-order.md#u16-1) |
