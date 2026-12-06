# LifeRP 制作要素の索引

**9分野・27分類・225要素。** 「袖口」「前輪の操舵」「目撃の記憶」のように、一部だけ変えて結果を確かめられる単位で引く。各項目に、見比べる現物や状態、その要素を担当する仕様、組み合わせて確かめる別の仕様を記載した。番号からは106件の発注と準備00へ戻れる。

## 対象から探す

| 対象 | 個別に開ける要素の例 |
|---|---|
| [身体・顔・衣服・動作](person.md)（40） | [肩の回転支点](person.md#e-623291b641)、[袖口](person.md#e-01b82eeca2)、[まばたき](person.md#e-3b4614b6e4) |
| [住民・家庭・学校](daily.md)（32） | [目撃の記憶](daily.md#e-7c99202cb2)、[気分](daily.md#e-7c87d5ed72)、[一人分の取り分](daily.md#e-e5ad55ca86)、[時間割](daily.md#e-9ea537dbc2) |
| [素材・工房・家具・建築](craft.md)（37） | [木目の向き](craft.md#e-7f1e32fc6d)、[座板](craft.md#e-f467a5f6c2)、[梁](craft.md#e-b4ac3dd1b2)、[扉の蝶番](craft.md#e-731a446b73) |
| [土地・作物・動物](nature.md)（11） | [流域](nature.md#e-3d1e816c4f)、[鼻の長さ](nature.md#e-17e8ea30ba)、[毛量](nature.md#e-6681bf0ffd) |
| [車と交通](vehicles.md)（19） | [車軸](vehicles.md#e-ddf38d633f)、[前輪の操舵](vehicles.md#e-e72977aa01)、[預け手荷物](vehicles.md#e-83acda5ef0) |
| [店・企業・ブランド](trade.md)（21） | [取り置き期限](trade.md#e-6f1436f134)、[客室割当](trade.md#e-5fe372b5d7)、[補修部品の部番](trade.md#e-1ded3683d4) |
| [競技・作品・公演](culture.md)（22） | [得点表示](culture.md#e-097ac15763)、[公演の会場割当](culture.md#e-bc0f06ad3a)、[記事の訂正版](culture.md#e-de2a506275) |
| [街の設備・住民支援・地域生成](town.md)（29） | [給水の受け口](town.md#e-18f9959bc3)、[支援への同意](town.md#e-94f31a61cb)、[施設の生成位置](town.md#e-57778d936b) |
| [導入・描画・保存](runtime.md)（14） | [LifeRPの配布JAR](runtime.md#e-8868ef1715)、[試着画面の入力復帰](runtime.md#e-86c7e332fd)、[セーブの版移行](runtime.md#e-47e2c8cea9) |

## 上着なら、どこを直すか

| 見えた問題 | 開く要素 | 同じ条件で見直すこと |
|---|---|---|
| 腕を下ろした状態ですでに手が隠れる | [袖口](person.md#e-01b82eeca2)・[腕の長さ](person.md#e-26fde382b4) | 同じ人物の基礎服と上着を横から比べ、手首と袖の端を個別に合わせる。 |
| 腕を上げる時だけ肩が抜ける | [肩の回転支点](person.md#e-623291b641)・[上着の袖](person.md#e-82139ef0fe) | 肩を固定して肘を曲げた場面と、腕全体を上げた場面を分けて見る。 |
| 袖の形は合うが柄が伸びる | [生地のUV](person.md#e-e607dcac9f)・[生地の画素密度](person.md#e-d0b73f4e55) | 同じ生地を正面と側面で比べ、模様を置いた面を直す。 |
| 試着を取り消しても服が残る | [試着プレビュー](person.md#e-077e4a9d68)・[着用スロット](person.md#e-85a2205492) | 本人のプレビュー、他の参加者の見た目、確定した一着の所在を照合する。 |

## 造形や仕組みを横断して探す

| 見たいこと | 別の対象での例 |
|---|---|
| モデル・寸法 | [袖口](person.md#e-01b82eeca2)、[座面高](craft.md#e-d743563d67)、[フェンダー](vehicles.md#e-3165b2f93b) |
| テクスチャ・仕上げ | [生地のUV](person.md#e-e607dcac9f)、[木目の向き](craft.md#e-7f1e32fc6d)、[壁材の反復模様](runtime.md#e-72f0efa580)、[車体塗装](vehicles.md#e-0eaf89dd3c) |
| 可動部・接触 | [肘の回転支点](person.md#e-ce867f1660)、[腰と座面の接触](person.md#e-190f14ac69)、[扉の可動域](craft.md#e-37190637b7)、[前輪の操舵](vehicles.md#e-e72977aa01) |
| 編集・再利用 | [服の型紙](person.md#e-5a39ee44af)、[工房の取付面](craft.md#e-ae4b7854a8)、[部品の適合規格](trade.md#e-782ae66183) |
| 音・表情・画面操作 | [接触音](person.md#e-cd83b6e9db)、[口の動き](person.md#e-280a38babe)、[話者の字幕](daily.md#e-48951de6bd)、[試着画面の入力復帰](runtime.md#e-86c7e332fd) |
| 所有・記憶・保存 | [衣服の所有者](person.md#e-b144ea04d6)、[目撃の記憶](daily.md#e-7c99202cb2)、[作品の版](culture.md#e-107f97cf97)、[セーブの版移行](runtime.md#e-47e2c8cea9) |

## 設計・採用への使い方

たとえば座りにくい椅子なら、まず座板の高さを変える。同じ椅子・体型・側面の画角で腰が浮いたままなら、着座時の腰と座面の接触を調べる。採用票には「この座板は採用」「着座時の腰だけ修正」のように、残す部分と直す部分を別々に記録する。

この索引は個別に設計・評価するための分解案。採用したモデルや数値は各仕様の原本・受入記録に載せる。「組み合わせ先」は関連する試験を示し、各回の着手条件は発注表の「直接前提」を使う。一回の実装では、その遊びに必要な要素を組み合わせ、同じ対象を別々に作り直す手間を省く。

[01.1の図入り仕様・部位別採用票](../specs/01.1-character-jacket.md) · [発注表](../development-order.md) · [状態の担当](../ownership.md) · [原本の索引](../liferp-design.md)

スマートフォン用の検索版は、リポジトリ直下で `python tools/export_elements.py LifeRP_Elements.html` を実行すると、この索引から1ファイルに書き出せる。
