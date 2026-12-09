# D01 Blockbench基準の全体再設計・作業記録

## 保存点 01：出発状態と不採用の確定

- 出発コミット：`5d3103baaa094a637f686c24cce4b63d352b2d77`。
- GitHub `design/18-phases-terrain` と比較：ahead 0 / behind 0、同一。対象ブランチの関連PRは検索結果0。
- ユーザー指示：47頁案は不採用。旧49頁・47頁の設計は比較履歴。全景の造形・地表材・境界・植生を作り方から見直す。
- 47頁PDFと横移動映像は出発コミットの実ファイル一覧にない。リンクや組版原本があることをPDF保存済みとは記録しない。今回は未保存47頁の書出しを優先しない。
- 旧詳細設計・判定票を `../../history/phase-01-5d3103b.md` / `../../history/d01-5d3103b.md` に保全。旧モデル・生成器・原本は変更しない。
- 維持：1ブロック=1m、16px/m、採用道・支持面、草花Cの原形・寸法・ID・母群・元配置、根元Jの原形・位置。
- Cの47頁版配置候補（非表示756株等）は採用済み条件に昇格させない。
- 範囲：参考調査、設計、編集可能な見本、比較PDF、採用判定票、GitHub保存。MOD実装、Codex起動、採用確定は含めない。

### 次の一手

公式ガイド・作者の一次資料を照合し、Blockbench造形証拠／公開原本確認／完成画像の観察を分ける。岩の張出しと割れ、土だまり、草の移行帯を独立した設計操作にし、同じカメラで旧案と異なる構法を比較する。無地で形を判定してから材と植生を重ねる。

### 状態

参考台帳：調査中。新設計・新原本・比較PDF：制作中。新案採用：未確定。実機：未検証。

## 保存点 02〜10：既存作業の回収を先行

ユーザーの「作り直さず、残っている比較見本とBlockbench原本を先に小分け保存」の指示を優先し、生成・描画を停止した。次のファイルは再生成せず、現物のまま保存した。

| 固定コミット | 保存内容 | ファイル数 |
|---|---|---:|
| [83a9b54](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/83a9b540ed331de4d461739850e3a9810af63aac) | 参考台帳、材比較2図・自作マスク、旧47入力復元、描画器 | 19 |
| [df767bb](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/df767bb53944680bbe99a491ac417cfea25499c2) | 植生設計入力、生成器、UV・材の検査記録 | 10 |
| [b614ea1](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/b614ea1e2146332755b9ba2e3920b7cb0a81a75a) | ハンノキ・海岸マツの編集原本 | 8 |
| [d908b37](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/d908b3706c0c368ba7171e5bce6a1f7763e377b4) | 海岸・尾根・低木・倒木の編集原本 | 8 |
| [4f3750c](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/4f3750cff8b3ade8bd97d35594b110777e2ca515) | 若マツ・低木の編集原本 | 7 |
| [aeb3c1b](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/aeb3c1b29a69c078fde3583932a3ce3098b7e293) | 比較画像・カメラ記録 1/3 | 23 |
| [2e36582](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/2e365826e194303222327bc4aa40999f3bb98766) | 比較画像・カメラ記録 2/3 | 23 |
| [8de2943](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/8de2943b725889505e0de6140392b9c84c6d1339) | 比較画像・カメラ記録 3/3 | 23 |
| [5e64799](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/5e64799c01a7f074705c5aeb6e30cf7c382a0a1c) | 未完の地形生成器・保護位置データ | 2 |

回収総数123ファイル、9,626,649 byte。GitHubから5e64799をfetchし、全123件のGit blob SHAと手元SHA256を照合。不一致0。READMEの固定URLを開き直して内容を確認した。詳細は[回収一覧](recovery-snapshot.json)。

### 何が残っていたか

植生23 BBMODEL（11骨格のA/B＋倒木）、32単独PNG・対応32JSON・4比較JPG・index、材対照2図、参考台帳、旧47全景入力の正確な復元記録。旧47の4立地全景配列は既存scene-manifestのSHAと一致している。

地形は未実行の生成器と保護位置データまで。新しい地形BBMODEL・全景比較・統合PDF・今回の判定票は、この回収点では未完。できていないものを保存済みと記録しない。

### 回収した植生の判定

比較可能な下書き。Aは枝から葉への連続を読めるが、見上げで葉が薄く、同形反復が残る。Bは厚みが出るが箱状の葉群と枝の遮蔽が残り、不合格候補。JのXYZ・ネイティブUVは保持したが過去のシェーダー重ね合わせを全て再現した画像ではない。採用判断は保留。

### 読込と確認の限界

Blockbench Web 5.2.4は `Error creating WebGL context. Try to update your web browser.` で起動できず、再読込1回でも解消しなかった。原本をエディター上で開いた確認は未完。既存図はBBMODELを読むオフライン設計描画で、BlockbenchキャプチャでもMinecraft実機像でもない。外部参考の編集原本を実取得した件数は0。公開リンク・配布メタデータと現物解析を分けて記録済み。

### 次の一手

保存済みの植生原本・比較画像を固定し、未完のterrain/から続ける。双岩沢の独立した岩体・土だまりA/Bを先に1案ずつ保存し、同じカメラの全景・足元・断面で比較。その構法を河口・海岸／岩礁・火山の別構造へ適用し、設計・図・判定票を結ぶ。原本を作り直して回収工程へ戻らない。
