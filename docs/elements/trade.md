# 店・企業・ブランドの制作要素

[制作要素の目次へ](README.md) · [発注順と依存関係](../development-order.md)

[店頭・取引](#g-016458d463) · [店舗・企業・金融](#g-54212b3e7a) · [製品系列・ブランド](#g-8f815f798a) · [商品・サービスの品質](#g-cd6ff9cbe4)

<a id="g-016458d463"></a>
## 店頭・取引

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-3f30711dc3"></a>**売場の在庫** | 最後の一個を二人が手に取り、会計後の残数と持主を確かめる。 | [05.1](../development-order.md#u05-1) ／ [05.5](../development-order.md#u05-5)・[12.1](../development-order.md#u12-1) |
| <a id="e-11abb2b42f"></a>**会計の取引記録** | 支払い直後に再参加し、客と店の財布・商品・取引が一回分だけ動いたか見る。 | [05.1](../development-order.md#u05-1) ／ [05.3](../development-order.md#u05-3)・[12.4](../development-order.md#u12-4) |
| <a id="e-b63d16af30"></a>**買えない理由の表示** | 売切れ・閉店・残高不足をそれぞれ起こし、品を戻すか代品を選べるか試す。 | [05.2](../development-order.md#u05-2) ／ [12.1](../development-order.md#u12-1) |
| <a id="e-b814c1ff73"></a>**返品の検品** | 購入記録と品の状態を照らし、同じ品で二度返金できないか試す。 | [05.3](../development-order.md#u05-3) ／ [12.8](../development-order.md#u12-8) |
| <a id="e-e67c87436b"></a>**店別の値札** | 同じ品を扱う二店の表示価格を比べ、会計時に固定した金額を読む。 | [05.4](../development-order.md#u05-4) ／ [12.1](../development-order.md#u12-1) |
| <a id="e-d0b4ff8d45"></a>**売場の試着枠** | 試着中に他の客が同じ一着を選んでも、店が所有するその品を二重に売らない。 | [05.5](../development-order.md#u05-5) ／ [12.6](../development-order.md#u12-6)・[14.2](../development-order.md#u14-2) |
| <a id="e-6f1436f134"></a>**取り置き期限** | 期限前後の陳列と予約を比べ、売場へ戻る個数を確かめる。 | [05.5](../development-order.md#u05-5) ／ [12.6](../development-order.md#u12-6) |

<a id="g-54212b3e7a"></a>
## 店舗・企業・金融

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-9993e0f267"></a>**営業日程** | 開始と終了の時刻を変え、店の開閉、客の来店と締め時の在庫を照合する。 | [12.1](../development-order.md#u12-1) ／ [17.4](../development-order.md#u17-4) |
| <a id="e-6a476b8df4"></a>**仕入伝票** | 注文済み・到着・受領を区別し、破損品を除いた売場在庫を照合する。 | [12.2](../development-order.md#u12-2) ／ [12.8](../development-order.md#u12-8) |
| <a id="e-7ad04d7312"></a>**従業員の権限** | 雇用後に任せる作業を替え、担当者と賃金の記録を同じ勤務に戻す。 | [12.3](../development-order.md#u12-3) ／ [18.1](../development-order.md#u18-1) |
| <a id="e-e87115c6f7"></a>**支店間の移送** | 支店間で同じ品を送り、発送側と受領側に在庫が同時に残らないか確認する。 | [12.3](../development-order.md#u12-3) |
| <a id="e-446e04ffbe"></a>**家計口座と法人口座** | 同じ支払いを正しい口座に記帳し、送金中の切断でも双方の残高が合う。 | [12.4](../development-order.md#u12-4) ／ [16.2](../development-order.md#u16-2)・[18.3](../development-order.md#u18-3) |
| <a id="e-69cd97abd3"></a>**返済期日** | 収入が途絶えた世帯で支払日を再交渉し、翌日も残額と合意が続く。 | [12.5](../development-order.md#u12-5) ／ [17.4](../development-order.md#u17-4) |
| <a id="e-5fe372b5d7"></a>**客室割当** | 一室を宿泊日ごとに割り当て、遅着・満室・清掃中の重複予約を確かめる。 | [12.6](../development-order.md#u12-6) ／ [11.9](../development-order.md#u11-9) |
| <a id="e-38d46423d6"></a>**飲食店の注文票** | 注文した一皿を厨房から配膳先へ渡し、欠品時の変更と会計を照合する。 | [12.7](../development-order.md#u12-7) |
| <a id="e-50b7dbd9d1"></a>**回収対象リスト** | 対象ロットの既売品だけに連絡し、返却・交換と保証費を個体で追う。 | [12.8](../development-order.md#u12-8) |
| <a id="e-6264c9f604"></a>**需給と補充の遅れ** | 納入数を固定して同じ品への注文を増やし、品切れ・追加発注・納期を追う。初期設定では需要による値上げを行わない。〔関連する既存設計 L-ECO-001・r5:family/commerce_supply・05・12.2〕 | [12.2](../development-order.md#u12-2) ／ [05.4](../development-order.md#u05-4)・[12.1](../development-order.md#u12-1) |

<a id="g-8f815f798a"></a>
## 製品系列・ブランド

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-82a11b9ef0"></a>**ブランドの共通意匠** | 椅子と長椅子を他社品と並べ、同じ材料・色でも脚の断面や背の作りを見分けられるか試す。 | [12.9](../development-order.md#u12-9) |
| <a id="e-a496469296"></a>**車種の型式** | 同じメーカーの二車種を並べ、用途・座席位置・車輪間隔の差と製造版を照合する。 | [11.10](../development-order.md#u11-10) |
| <a id="e-782ae66183"></a>**部品の適合規格** | 取付面の寸法と向きを図面に残し、旧型の現物で合う部品を選べるか確かめる。 | [08.7](../development-order.md#u08-7) ／ [10.1](../development-order.md#u10-1)・[11.3](../development-order.md#u11-3)・[12.9](../development-order.md#u12-9) |
| <a id="e-1ded3683d4"></a>**補修部品の部番** | 旧型椅子の座面に合う番号で注文し、届いた一枚を装着して履歴を残す。 | [12.9](../development-order.md#u12-9) |
| <a id="e-491bf457cc"></a>**製品の年式** | 同じ系列の新旧型を並べ、製造年・設計版が変わった箇所と、共用できる部品を区別する。 | [12.9](../development-order.md#u12-9) |

<a id="g-cd6ff9cbe4"></a>
## 商品・サービスの品質

| 要素 | 何を変えて、どこを見るか | 担当仕様／組み合わせ先 |
|---|---|---|
| <a id="e-57279820f7"></a>**店頭での品質比較** | 同じ型・同じ状態の品を別の店で比較し、現物の状態、価格、保証条件を個別に表示する。〔関連する既存設計 L-ECO-001・L-ECO-006〕 | [05.4](../development-order.md#u05-4) ／ [05.3](../development-order.md#u05-3)・[12.9](../development-order.md#u12-9) |
| <a id="e-bf73d594e9"></a>**製造不良と保証** | 製造時の対象ロットと使用による摩耗を区別し、現物ごとの確認結果・交換・保証費を照合する。〔関連する既存設計 12.8・L-ECO-006・CORE-039〕 | [12.8](../development-order.md#u12-8) ／ [05.3](../development-order.md#u05-3)・[12.9](../development-order.md#u12-9) |
| <a id="e-223c2a71bd"></a>**接客・提供の品質** | 同じ注文で待ち時間・取り違え・代案の説明を変え、実際の提供記録と受け取った本人の反応を比べる。〔追加設計案・参照 12.7・LIFE-J-04〕 | [12.7](../development-order.md#u12-7) ／ [12.1](../development-order.md#u12-1)・[03.2](../development-order.md#u03-2) |
| <a id="e-063694c107"></a>**客室の清掃状態** | 退室直後と清掃後で同じ客室の利用可否を比べ、次の客へ渡した状態が予約記録と合うか見る。〔関連する既存設計 12.6〕 | [12.6](../development-order.md#u12-6) ／ [11.9](../development-order.md#u11-9) |
| <a id="e-88e8281f20"></a>**ブランドの評判** | 同じ製品について修理を受けた客、評判だけ聞いた人、知らない人の判断を比較する。〔追加設計案・参照 L-ECO-004・PLAY-34・L-NPC-008〕 | [12.1](../development-order.md#u12-1) ／ [12.8](../development-order.md#u12-8)・[14.3](../development-order.md#u14-3) |
