# Minecraft LifeRP

NPCの暮らしが続く街に住民の一人として入り、学校へ通う、友達と遊ぶ、店や工房を営む、家で過ごす。仕事を自分で担う範囲と、人に任せる範囲を工程ごとに選べる。Minecraft Java版向けの単体MODとして設計している。

## 現在の設計

| 読みたいもの | 開く文書 |
|---|---|
| 各フェーズの設計と採用待ちをレビューする | [全30冊の設計PDF・原本・次の判定](docs/experience-design/rebaseline/progress.md) ／ [以前の比較冊子と履歴](docs/experience-design/phase-reviews.md) |
| 次に設計する範囲と、体験ごとの実装着手条件 | [設計フェーズ表](docs/experience-design/design-roadmap.md) ／ [実装フェーズ表](docs/experience-design/implementation-roadmap.md) ／ [旧ID対応表](docs/experience-design/old-id-map.md) |
| 今回見つけた重要な要素・設計方針・原本の状態 | [体験から組み直した設計](docs/experience-design/README.md) ／ [確認した原本と未決](docs/experience-design/sources.md) |
| 普通の日・予定が崩れた日・不在や再参加 | [一日を前後まで追う](docs/experience-design/journeys.md) |
| 既存要素・新規要素・親仕様・作業番号 | [全要素台帳](docs/experience-design/inventory.md) |
| 人の作り方・会話・学校・競技・創作 | [人物と暮らし](docs/experience-design/people.md) |
| 地区・家庭・ものづくり・移動、仕事・公共サービス | [土地と生活](docs/experience-design/world.md) ／ [仕事と社会](docs/experience-design/society.md) ／ [交通・創作・地域の継続](docs/experience-design/expanded.md) |
| 入力と物の確定・同期・保存 | [操作と状態の詳細設計](docs/experience-design/interaction.md) |
| 見本・実機・単体配布の合格条件 | [採用と計測](docs/experience-design/acceptance.md) |
| 前提を外した理由・並行して作れる範囲・以前の開発順 | [依存と抜けの監査](docs/experience-design/audit.md) ／ [旧7段階表](docs/experience-design/phases.md) |

**地形・水辺・溶岩の設計レビューは[担当別の索引](docs/experience-design/phase-reviews.md)から。** [D01の地形・地表・植生・歩行の全景再設計](docs/experience-design/owner-reviews/d01.md#ridge-shore)、[D02の上陸・日周・給水](docs/experience-design/owner-reviews/d02.md#shore-sky)、[D05-Vの三状態・断面・退路](docs/experience-design/owner-reviews/d05-v.md#surface-r2)を各判定票から開ける。 D01の地形と部位別の採用記録は[既存の設計書と比較PDF](docs/experience-design/phase-01.md)から確認できる。既決人物の原本・見本を照合して立ち姿を比べる作業と、標準プレイヤーで土地を歩く作業は独立して始められる。人物設計全体の採用には、異なる年代・体格・所作のNPCが生成され、同じ仕組みをキャラメイクから実際に操作できることが要る。土地で既に確認できた操作と、今後の実機試験は[現在の証拠](docs/experience-design/design-roadmap.md#resume)から引ける。

対象環境はMinecraft Java版26.1.2・NeoForge 26.1.2.130・JDK 25。LifeRPだけで初日から翌日、不在後の再参加まで通す。Robot RP・SF RP・Fantasy RPは任意の拡張。[環境の採用記録](docs/minecraft-version.md)

## 以前の設計を照合する

[334制作要素の原本索引](docs/elements/README.md) ／ [107親仕様の旧発注表](docs/development-order.md) ／ [以前のフェーズ台帳](docs/phase-register/README.md) ／ [要素別の枝番号](docs/element-phases/README.md) ／ [元要求・状態の担当](docs/liferp-design.md) ／ [改訂前のREADME](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/fb1375944d1f74e96ace93e2701ef9636643009a/README.md)
