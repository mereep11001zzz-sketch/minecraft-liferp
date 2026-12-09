# LifeRP｜設計分冊とレビューの再開点

> **この30冊は旧構成の比較資料です。** 最新の構成とPDF更新条件は [現行フェーズ順](../phase-sequence.md) ／ [全フェーズの更新ルール](../phase-publication.md)。旧冊の検版は、新構成での採用や実機合格を意味しない。

**[全30冊の設計PDF・比較原本・次の判定を開く](progress.md)**

対象は `design/18-phases-terrain`。出発時の先端は[指定版 5f0ae5c](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/5f0ae5c6333bb037b732c5a8e1639aa65bc10656)。[作業範囲](../phase-rebaseline-goal.md)と[着手時の照合表](../phase-rebaseline-audit.md)の後にこの索引を読む。けーくんが部位・場面ごとに採否を記録する設計レビュー用。

| 読みたいもの | 正本 | ここで確認できること |
|---|---|---|
| 設計する順番と分担 | [再編案と旧→新の対応](plan/README.md) | D01〜D28とD05-Vの継続、共通の引渡しをD29へ切り出す理由、先行・同時・後接続 |
| 体験のつなぎ目 | [横断する行程と追試](plan/journeys.md) | 人・現物・場所の担当が変わる瞬間、未達、取消、退出、翌日の戻り先 |
| 旧仕様と根拠 | [照合入口](coverage/) ／ [設計ごとの採否・原本・図・旧冊](coverage/baseline.md) ／ [親仕様](coverage/parents.md) ／ [旧作業枝](coverage/branches.md) | 旧334＋追加77の要素。107親と272枝を別粒度で逆引きする |
| 実装を別に依頼できる条件 | [I01〜I29とI07-Vの30件](plan/implementation.md) ／ [採用票の書き方](../acceptance.md) | 選んだ範囲・原本・根拠、確定前後の取消／再参加、実測が必要な条件 |

30冊は本文130頁、対象要素の付録80頁。各冊を全頁描画して目視し、GitHubの固定版からPDFと参照する編集原本・図を読み直した。[頁別の目視検版](proofreading.md) ／ [固定版の機械照合結果](publication.json) ／ [外部資料52件](references.md) ／ [再生成と再検査](BUILD.md)

各冊の直前の仕様・比較物と差戻し理由は[開始時点の一覧](coverage/baseline.md)にある。最初にレビューする候補はD01の採用路上の岩棚、D06の人物編集と採用元の対応、D29の受渡し照会。これらは独立に判定できる。人物の採用元や採用者の選択が要る箇所は該当項目に留め、他の資料調査・設計見本と検版を進める。

設計案、見本の採用、ゲームへの実装、実機観察はそれぞれに対象と固定版を持つ。R4.2のLinux記録は視点操作・2.16 mの歩行と同地点への復帰等、元票の試行範囲に限る。[実機記録](../../progress/09.1-02/futaiwa/trial/revision-4/R4.2-handoff.md)
