# 新01-01 成人比較 P01-01-R1｜刊行・保存記録

記録日：2026-12-10（日本時間）。対象は新01-01「素体と体格差」の成人比較30頁だけ。

**全30頁の表示検版・GitHub保存・再取得照合済み／設計採用未判定／Blockbench未確認／MOD未実装。** 最終PDF本体の固定版と再取得結果は末尾に記録する。旧地形 `design-01/` の図・原本・PDFは変更していない。

## 検版したPDF

- ファイル：`review.pdf`。30頁、A3横。
- 版：`P01-01-R1`。
- SHA-256：`a3c2887e92745fef16ffddac9f7645221fb62916aba05809de752c3116ff8a50`。
- 編集元：`review.html`、`tools/build_review.py`、`tools/review.css`。出力：WeasyPrint 70.0。日本語フォント：Noto Sans CJK。
- 保存PDFをPyMuPDFで全30頁再描画し、1〜10頁は主担当、11〜20頁と21〜30頁は別担当が実画像を各頁開いて確認した。変更していない頁は最終PNGと目視済みPNGのSHA一致でも確認した。

## 確認の結果

| 項目 | 実際の確認と結果 |
|---|---|
| 頁と案の対応 | 1頁は15案の全一覧。10〜24頁は各案に1頁、四面・斜め・通常距離・寸法表を配置。頁番号・案IDの混在なし。 |
| 欠図 | PDFの画像178配置を抽出し、頁索引が示す元PNGのRGB画素と一致。表示上の欠落も全頁で確認。 |
| 文字切れ | 全頁目視とPDFの文字領域を確認。日本語、差分欄、寸法、頁脚の切れ・重なりなし。 |
| 同じ表示縮尺 | 3〜8頁の各比較は上下も同じ画像配置寸法。10〜24頁の四面と斜めは全案210×240pt。4m/8mは全1280×720画面を222.66667×125.25ptで配置。正射と透視を同一投影として比較しない。 |
| 数値と図 | 全15案の案別寸法表225行・450値をPDFから抽出し、uとmを台帳と丸め範囲内で照合。25〜27頁は接点台帳と独立監査で照合。 |
| 無地／表面 | 全15案で実メッシュが一致。量感V群は関節基準点と骨長を固定。UVの面内距離が1texel/uと一致。詳しくは数値監査。 |
| 出典と未確認 | R79固定原本3件とGit blob SHAを保存。同一人物の採用原本・未取得角度の証明にはしない。全新案は提案・Blockbench未確認と明記。 |
| 他冊 | 全26設計・5実装セットの参照影響を記録。他冊の全頁検版を行ったとは扱わず、未照合を維持。 |

自動照合の実結果は `pdf-content-check.json`、再描画した頁のSHAは `pdf-render-manifest.json`、頁ごとの目視記録は `qa-pages-01-10.md`、`qa-pages-11-20.md`、`qa-pages-21-30.md`。形状・UV・基準点・接点の独立した照合は `numeric-audit.md`。

## 検版で直した点

1. 初回のPDFでは、通常距離2枠の入れ子gridがWeasyPrintで細く潰れた。ブロック配置へ変え、4m/8mの図を全幅で表示するよう修正した。
2. 無地／テクスチャの上下段で画像高が310px／285pxになっていた。両段を310pxに統一した。
3. 案別ページの斜め図は列幅が狭く、四面図より縮小されていた。列幅を300pxに広げ、四面・斜めの実画像領域を210×240ptに統一した。
4. 四面と寸法表の高さを調整し、末尾の差分・注記と頁脚を分離した。8頁には同じ原本から作った目線・股関節・手首・足裏の目印図を掲載した。

修正後に全30頁を再描画し、変更頁を全て開き直した。検版前のPDFは最終版として保存・案内しない。

## 小分けの保存点

| 保存 | 固定コミット | 内容 |
|---|---|---|
| 開始版 | [4fc6634](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/4fc663488ed408c5f566ad4baba47644d3d55a86) | 新01正本と旧素体照合手順。開始時のブランチ先頭と一致し、後続保存なしを確認。 |
| 原本照合 | [331593b](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/331593bb841b015bcc249a1de96d0fb460a58c5b) | 出典・人物ID・版・採用範囲、比較限定のR79原本3件、設計入口。 |
| 成人原本 | [5e27f26](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/5e27f2677939e22bdeeca0e4da342db763c71d31) | 15案の数値原本、30件の生成bbmodel、接点変換原本、テクスチャ、再現用プログラム。 |
| 図と組版 | [59bcfb6](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/59bcfb6385756edb15a8070f197651587d2dca1e) | 201比較図、最終30頁の編集HTML・組版原本・頁索引・影響表。PDF本体より先に保存。 |
| 最終PDFと原本ZIP | [e5b02f6](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/e5b02f66564d203c82efb092b08c4498bf709be9) | 検版済み30頁PDF、編集原本ZIP、表紙一覧、判定票、刊行記録と入口。 |

## 最終保存・再取得

**保存・再取得照合済み。** [30頁PDFの固定版](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/e5b02f66564d203c82efb092b08c4498bf709be9/docs/experience-design/design-person/01-01/review.pdf) ／ [編集原本ZIPの固定版](https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/e5b02f66564d203c82efb092b08c4498bf709be9/docs/experience-design/design-person/01-01/P01-01-R1-editable-source.zip)。

固定コミット `e5b02f66564d203c82efb092b08c4498bf709be9` をGitから取得し、PDFとZIPをそれぞれ別パスへ書き出して確認した。PDFは1,330,374 bytes・30頁・SHA-256が検版版と完全一致。ZIPは1,038,947 bytes・309ファイルで、CRCとバイト列の一致を確認。新01-01のローカル321ファイルのGit blob SHAが保存先のtreeと一致した。開始版からの差分は新01-01ディレクトリと正本・索引3ファイルのみで、旧地形 `design-01/` の変更は0件。

詳細は [再取得記録](readback.json)。この段落と再取得記録はPDFを変更せず、後続の記録コミットで追加した。編集ZIPはモデル・図・組版の固定一式で、最終再取得記録は別添とする。

## 次の判断

今回の完了は、成人の比較を選べる資料と原本を保存すること。採用元画像と同一人物の対応、Blockbench実アプリ、年代差、関節可動域、自然な座位・把持、実機は未確認。採否は `review-record.md` に部位と条件ごとに残す。
