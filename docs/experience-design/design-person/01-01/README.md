# 新01-01｜素体と体格差

**成人の比較提案。採用未判定。** 新01「人体・内面・全身動作」のうち01-01だけを扱う。旧地形の `design-01/`、新01-02〜01-09、本番MODには変更を加えない。

- 出発版：[4fc6634](https://github.com/mereep11001zzz-sketch/minecraft-liferp/commit/4fc663488ed408c5f566ad4baba47644d3d55a86)。作業開始時に対象ブランチと同一で、後続保存なしを照合。
- 正本：[新01の範囲](../../phase-01-person.md)、[旧01.0の照合手順](../../../specs/01.0-natural-body.md)。
- この冊子の定義：[設計と判定条件](design.md)。出典と採用範囲は `source-audit.md` に記録する。
- 保存先：`docs/experience-design/design-person/01-01/`。旧地形資料と別に管理する。

## 比較PDFと現在の状態

**[成人15案の比較PDF・30頁](review.pdf) — P01-01-R1、全頁の表示検版・GitHub保存・再取得照合済み。** [表紙の一覧](review-overview.png) ／ [判定票](review-record.md) ／ [刊行・保存記録](publication-audit.md)。採用済みの人物やゲーム共通寸法を表すものではない。

| 最初に見る頁 | 判断すること |
|---|---|
| 1 | 全15案の同縮尺・無地の一覧 |
| 3–4 | 肩・胸の奥行・骨盤部の外幅・胴脚配分の独立比較と、輪郭の組合せ |
| 5–7 | 同じ関節基準点・骨長での量感、同一形状の無地／表面、輪郭と量感の組合せ |
| 8–9 | 同じ原本の目線・手首・股関節・足裏と、全案の寸法一覧 |
| 10–24 | 各案の正面・右側面・背面・上面・斜め・4m/8mと、入力差分・寸法表 |
| 25–27 | 共用の取っ手と椅子による、中心目標・支持目印・足裏・幅の比較 |
| 28–30 | 年代差などの残件、未記入の採否欄、出典・再現方法 |

あーしの推奨は、N0を比較作業の基準に置き、E1/N0/E2/E3から輪郭の部位を選び、V1/V2/V3の量感を別に選べる構成。N0の1.75mを標準身長に採用する提案ではない。

## 編集原本

- [編集原本・比較図・組版一式ZIP](P01-01-R1-editable-source.zip)：展開するとこのディレクトリ構成で編集できる。PDF本体は別添。
- [モデル](models/)：身体原本JSON 15件、無地／テクスチャの生成 `.bbmodel` 30件、座位・到達の変換原本8件。例：[N0無地](models/N0-plain.bbmodel) ／ [N0テクスチャ](models/N0-texture.bbmodel)。
- [図版](figures/) 201枚、[テクスチャ](textures/) 30枚、[数値台帳](candidates.json)、[接点数値](contact-metrics.json)、[撮影条件](cameras.json)。
- [編集HTML](review.html)、[頁索引](page-map.json)、[モデル再現手順](tools/MODEL_README.md)、[数値監査](numeric-audit.md)。

**すべての新モデルは「Blockbench未確認」。** 数値から生成したGeneric編集モデルと外部レンダーであり、Blockbench実アプリで作成・再読込した見本とは区別する。

## 再現と検版

Python 3.12、NumPy・Pillow、WeasyPrint・PyMuPDF、およびNoto Sans CJKを使用した。依存版は `tools/requirements-model.txt` と `tools/requirements-pdf.txt`。フォントのパスは `tools/model_build.py` と `tools/review.css` を参照する。保存済み原本・図の確認だけなら再生成は不要。

組版を編集した場合は、このディレクトリで次を実行する。

```bash
python tools/build_review.py
python tools/print_review.py
python tools/verify_review.py
```

PDFは再度全頁を画像へ描画して開く。`verify_review.py` はPDF内178図の元PNGとの一致、案別寸法表450値、図の表示縮尺、頁数・頁脚・文字領域を照合する。自動照合だけでは目視検版の代わりにしない。今回の頁別確認は `qa-pages-01-10.md`、`qa-pages-11-20.md`、`qa-pages-21-30.md` に保存した。

## 未確認事項

同一人物の採用元画像・編集素体・人物ID・版の対応、未取得の採用原本の角度・部位は未確認。今回の新提案の背面・上面を、既存採用原本の証拠にしない。ゲーム共通の身長・関節可動域・全年齢の形状・把持・自然な着座は未決。成人以外の年代差は別の比較項目として28頁に残した。

椅子の図は近位太腿下面を座面へ置いた仮姿勢。取っ手の図は手先端面中心から中心目標までの長さの比較であり、表面接触・把持の成功は判定しない。

## 原本の扱い

`references/r79/` は旧V2の比較原本を取得したまま保存したもの。取得時のGit blob SHAを照合済み。旧資料の「adopted」表記は旧プロジェクトの履歴であり、新LifeRPの人物ID・採用元画像・素体版が対応した証拠ではない。

新見本は数値から作る設計用3Dと編集データ。実際のBlockbenchで開いていないものは **Blockbench未確認** と明記する。外部レンダリング・JSON整合・PDF検版を、Blockbench確認やゲーム内合格に読み替えない。

## 再開時

1. 設計ブランチの最新保存を確認し、このディレクトリの原本・図・組版・刊行記録を優先する。
2. 比較案のID・版・形状ハッシュと頁索引を照合する。保存済みの原本・図は再作成しない。
3. 未保存・未確認の工程だけを続ける。ユーザーの採否は部位・視点・条件ごとに別記録する。
