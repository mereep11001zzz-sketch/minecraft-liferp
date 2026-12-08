# LifeRP の作業方針

[現行の設計方針](docs/experience-design/README.md)から該当する体験と[全要素台帳](docs/experience-design/inventory.md)を開く。次に[直接前提と監査](docs/experience-design/audit.md)、[今回決める設計範囲](docs/experience-design/design-roadmap.md)、[体験ごとの実装着手条件](docs/experience-design/implementation-roadmap.md)、[採用条件](docs/experience-design/acceptance.md)を使う。従来の元ID・親ID・枝番号・発注番号は[旧IDの対応表](docs/experience-design/old-id-map.md)から比較と追跡に使う。各要素の種類と既存原本は[旧索引](docs/liferp-design.md)、状態の管理主体は[共有する状態の担当](docs/ownership.md)を参照する。

最初の比較は既決の人物の立ち姿と一つの土地で独立に進められる。特定の体験に必要な見本とその範囲の採用後に実装へ渡す。旧フェーズ表に記録された一律の順番は過去の比較用。採用済み範囲と回帰対象は次の作業に持ち越す。

[制作要素の一覧](docs/elements/README.md)で、今回変える部位・動作・状態を選ぶ。採用票には修正する対象と、組み合わせたときに再確認する対象をそれぞれ記録する。

発注を受けたら、固定ID、出発コミット、詳細仕様の固定版、必要な原本・版、前提と今回の合格条件を作業記録に結ぶ。既存機能を利用する箇所、今回書き換えてよい状態、統合時に再現する条件を確認する。仕様や担当が衝突した箇所は該当ID・影響を設計側へ渡し、独立した範囲を続ける。

一件ずつ正常、失敗・取消、保存・再開、直前に合格した例を実際に試し、各結果にコミット・ビルド・環境・手順を添える。設計と見本の採用、実装、実機観察、けーくんのプレイ採用をそれぞれ記録する。[発注と採用の手順](docs/experience-design/acceptance.md)
