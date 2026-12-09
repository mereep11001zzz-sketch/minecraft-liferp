# 分冊の生成と読み直し

各冊の `books/<設計ID>/book.html` のsectionが本文の物理1頁。CSSはA4縦、日本語フォントはNoto Sans/Serif CJK JPを用いる。各冊にはそのIDの担当分だけ、旧334＋追加77要素の通常・失敗・復帰条件を元台帳から追録する。D05-VとD29の共用要素は親冊・元担当の固定IDで逆引きする。PDF内のファイル参照・各頁の原本リンクは、原本を先に保存したコミットに固定する。

再生成環境はPython 3、lxml、Playwright、Chromium、PyMuPDF、日本語フォント。下例はリポジトリのルートから実行する。検版の固定点は各冊の索引から選ぶ。

```sh
python3 docs/experience-design/rebaseline/build.py D25 --ref 7feafd9090a1fb3e17f5cc451a994b50679ac9dc
pdftoppm -r 120 -png docs/experience-design/rebaseline/books/D25/review.pdf /tmp/D25
```

原本のコミットをチェックアウトして書き出す。未コミットの校正では `--draft --out /tmp/liferp-proof` を用いる。印刷前に頁別の画像・領域・リンク先を、印刷後に物理頁数と頁番号・日本語本文・原本リンクを検査する。全頁を画像で開き、図、文字、端、頁送りと図の比較条件を照合する。原本に描画された操作・材・状態とゲーム内の観測はそれぞれに対象と版を記録する。

再読には索引の固定版から取得したPDFのSHA-256・頁数・リンクをローカルの検版物と照合し、画像・表・次の一手への参照を開く。読めなかった固定ファイルや、採用前の原本・未実施の動作試験はその冊の残件に残す。

固定版の遠隔検査は次の例で全30冊を検査する。末尾にD番号を追加すると、その冊だけを再検査できる。

```sh
python3 docs/experience-design/rebaseline/verify_publication.py --ref 146d583621addb6eafb9f6701e1401e7ca5fff85 --output /tmp/liferp-publication.json
```
