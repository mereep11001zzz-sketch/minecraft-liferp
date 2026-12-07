# 基礎Jから草花C・幹元修正版を組み合わせる

採用景の木・葉・既存草本には、草花の比較列Jで直した接合・接地が入る。まずF7の林を基礎Jにし、旧斜面草をCの群落に替え、最後にマツ `T076-121` の幹元だけを差し替える。対象は設計モデル。Minecraftの歩行・描画は未検証。

## GitHubの作業ブランチだけで再現する

現在の作業ブランチから、次の3手順で採用形状を復元できる。個人ライブラリ、旧チャット、手元の過去フォルダは不要。実行場所はリポジトリのルート。草花の検算には Python 3.12、NumPy 2.3.5、SciPy 1.17.0 を使う。

```sh
python docs/progress/09.1-02/futaiwa/joins-base/github-geometry/restore_f7.py --out build/f7-parents
python tools/futaiwa/prepare_meadow.py --out build/adopted-meadow
python docs/progress/09.1-02/futaiwa/joins-base/assemble_adopted.py build/f7-parents/F7_SCENE build/f7-parents/BASE_RUN build/adopted-meadow build/adopted-geometry
```

1. 最初の処理は GitHub にある18分割の形状データだけを読み、連結ZIPと5つのNPYをSHA-256で照合する。既存の出力フォルダは上書きしない。
2. 次に草花C・所有株ID・材205〜215・局所Rを、保存済み入力から照合する。
3. 最後に、基礎J・草花C・局所Rを組み合わせ、採用景の7配列を照合する。ここまでの成功は**設計データの再現**で、JARへの統合とMinecraft実機は別の合格条件。

保存内容は geometry-only の親5配列。比較画像、動画、原本ZIP、Minecraftの元テクスチャは同梱しない。以下の原本欄は設計の出典と旧手順の記録であり、上記の復元には使用しない。

## 親の所在（出典・旧手順）

全域のF7森林は、過去に保存した次の原本から読む。リンク先は原本へのアクセス権を持つアカウントで開く。表のSHA-256は各ZIPファイル全体に対する値。数値形状の再現には画像やMinecraftのテクスチャを使わない。

| 原本 | 用途 | ZIPのSHA-256 |
|---|---|---|
| [Futaiwa-Forest-Study.zip](https://chatgpt.com/library?file_id=libfile_ac7d6aaaa4288191afac4c876b34c519&account_id=personal) | F7の木・葉・林床の生成器 | `f0212777ffba76b539d5389f22fdd20145e6a01061856d94a36c4f8ed5a192ee` |
| [Futaiwa-Canopy-Study.zip](https://chatgpt.com/library?file_id=libfile_75e13ab63aa88191ac3fc7a1e25e8c17&account_id=personal) | 樹冠と葉の取付記録 | `2c51d75e5ec4250fd077c9d9e6a4a7baea3b5c2f3d2a4400bc2837d0e74ee11f` |
| [Futaiwa-Form-Study.zip](https://chatgpt.com/library?file_id=libfile_1e1c85c1c4688191b546a954b67b90b9&account_id=personal) | 親木の形、既存草本・低木 | `8417b770fb344b2c324eae8627c609b0b9ee42609ec34406efdb98c5b8d62a4c` |
| [Futaiwa-Study.zip](https://chatgpt.com/library?file_id=libfile_22e6f9befe308191957a6e187696905a&account_id=personal) | 流域と植生の入力 | `5f645ab2f5d73b34178309fb9ad9c2024f1c606236777d84ef3af94b7561323a` |
| [Futaiwa-Ground-Study.zip](https://chatgpt.com/library?file_id=libfile_ce191e50007481918f93e48e616d26b5&account_id=personal) | 元の全景を再撮影するときの地表・材質参照 | `6a8dda02e20eb851fc2a2f34fc66e6da8fe26ca02acff5588e501633f1d181d2` |

旧版の再撮影済み作業木がある場合は、F7の `scene` を `F7_SCENE`、Canopy再現時の `--work` を `BASE_RUN` として次節に進む。最初から親形状を復元する場合は、空の作業ディレクトリで次の順に進める。必要な環境はPython、NumPy、SciPy、Pillow。

1. Canopy ZIPから `replay/recapture.py`、`data/{originals,expected}.json`、`design/layers.py` を同じ構成で取り出す。`python replay/recapture.py --geometry-only --ecology <Futaiwa-Study.zip> --forms <Futaiwa-Form-Study.zip> --work <BASE_RUN>` を実行する。この原本スクリプトはFormsの生成器とEcologyの指定入力を選択して読む。Formsの12出力と樹冠の3出力のハッシュを検算する。
2. Forest ZIPから `wood/prepare.py` と `floor/generate.py` を同じ構成で取り出す。流域の `basin.npz` と `route.csv` は09.1-01の [地形原本](../../../09.1-01/futaiwa/terrain/) を使う。元ZIPの収録位置は Ecology の `replay/inputs/prepared/earth/`。確認値は幹元の [採用景の照合記録](../foot/photos/R/camera.json) の `geo.terrain` と `geo.route` にある。
3. 次のコマンドでF7の親配列を生成する。作業前に `BASE_RUN`、`F7_SCENE`（新規出力先）、`TERRAIN`（地形原本のディレクトリ）を絶対パスで設定し、Forestの2スクリプトを置いたルートで実行する。

```sh
FORM="$BASE_RUN/run/work/form4"
ECO="$BASE_RUN/run/work/eco3"
CANOPY="$BASE_RUN/canopy"
python wood/prepare.py --wood "$FORM/wood/woody.npy" --leaves "$CANOPY/extra.npy" \
  --record "$FORM/wood/wood-record.json" --census "$ECO/forest/forest-record.json" \
  --forest-fields "$ECO/forest/forest-fields.npz" --seats "$CANOPY/leaf-seats.json" \
  --index "$CANOPY/additive-index.json" --basin "$TERRAIN/basin.npz" \
  --route "$TERRAIN/route.csv" --out "$F7_SCENE/wood/generated"
python floor/generate.py --floor "$ECO/floor/output/floor-fields.npz" \
  --basin "$TERRAIN/basin.npz" --wood "$FORM/wood/wood-record.json" \
  --route "$TERRAIN/route.csv" --out "$F7_SCENE/floor/generated"
```

## 採用形状を取り出す

[草花Cの手順](../meadow/README.md)で `rebuilt-plants` を作る。次の例はこのREADMEがあるディレクトリで実行する。`F7_SCENE` と `BASE_RUN` を前節で使ったパスに設定する。第3引数は再生成した草花のディレクトリ、第4引数は新規の出力先。旧版の入力ファイルは読み取り専用として扱う。

```sh
python - "$F7_SCENE" "$BASE_RUN" ../meadow/rebuilt-plants ./accepted-geometry <<'PY'
from pathlib import Path
from tempfile import TemporaryFile
import hashlib
import json
import sys
import numpy as np

forest, baseline, plants, target = map(Path, sys.argv[1:])
target.mkdir(parents=True, exist_ok=False)
foot = Path("../foot")
audit = json.loads(Path("joins/generated/audit.json").read_text())
review = json.loads((foot / "photos/R/camera.json").read_text())
interval = json.loads((foot / "wood/model/interval.json").read_text())

def file_sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: {actual} != {expected}")

def save_accepted(key, mesh):
    digest = hashlib.sha256(memoryview(np.ascontiguousarray(mesh)).cast("B")).hexdigest()
    check(digest, review["geo"]["sha256"][key], key)
    np.save(target / f"{key}.npy", mesh)

sources = {
    "wood": forest / "wood/generated/wood.npy",
    "leaves": forest / "wood/generated/leaves.npy",
    "herbs": baseline / "run/work/form4/ground/herbs.npy",
    "floor": forest / "floor/generated/extra.npy",
}
for key, source in sources.items():
    parent_sha = audit["input_sha256"][key]
    check(file_sha(source), parent_sha, f"{key} F7")
    mesh = np.load(source, allow_pickle=False)
    if key == "floor":
        keep = ~np.isin(mesh[:, 8], [185, 186, 187])
        check(int((~keep).sum()), review["geo"]["removed_F7_slope_grass_vertices"], key)
        save_accepted(key, mesh[keep])
        continue
    with np.load(Path("joins/delta") / f"{key}.npz", allow_pickle=False) as delta:
        check(str(delta["parent"]), parent_sha, key)
        mesh[delta["row"], :6] = delta["values"]
        result_sha = str(delta["result"])
    check(result_sha, audit["outputs"][key]["sha256"], key)
    # 監査表のJハッシュはNPYヘッダーを含む。
    with TemporaryFile() as staged:
        np.save(staged, mesh, allow_pickle=False)
        staged.seek(0)
        check(hashlib.file_digest(staged, "sha256").hexdigest(), result_sha, f"{key} J")
    if key == "wood":
        lo, hi = interval["replace_rows"]
        replacement = foot / "wood/model/foot.npy"
        check(file_sha(replacement), review["source_sha256"]["corrected_foot"], "T076-121")
        mesh = np.concatenate((mesh[:lo], np.load(replacement, allow_pickle=False), mesh[hi:]))
    save_accepted(key, mesh)

save_accepted("shrubs", np.load(baseline / "run/work/form4/ground/shrubs.npy", allow_pickle=False))
for key, file_name in [("grass", "grass.npy"), ("flowers", "flowers.npy")]:
    check(file_sha(plants / file_name), review["source_sha256"][f"approved_{key}"], key)
    save_accepted(key, np.load(plants / file_name, allow_pickle=False))
PY
```

各 `.npy` は1頂点15列。差分は行番号と先頭6列（XYZ・法線）だけを持つ。NPZの `parent/result` と監査表はヘッダー込みのNPYファイルのSHA-256。採用景の `geo.sha256` はヘッダーを除いたC順の配列バイトのSHA-256。出力の木は基礎Jの `[135588, 135828)` を修正版1,398頂点に置換済み。元の木部配列に格納していた後続範囲は1,158頂点ずれる。植生以外の `retained`、地形、流路、水深、道、歩行支持面は09.1-01を継承する。

## 基礎Jの編集と旧林床

木・葉・既存草本の差分は [joins/delta](joins/delta/) にある。旧林床に対するJの変更60,849行はすべて材185〜187に含まれる。Cを組み合わせる際に旧斜面草331,350頂点を外すと、残った落葉・落枝など256,617頂点は元のF7とJでバイト単位で一致する。

草花を旧版に戻した比較列Jを検査する場合のみ、[Meadow原本ZIP](https://chatgpt.com/library?file_id=libfile_8058a964de148191b0317510dbb9f318&account_id=personal) の `joins/delta/floor.npz` を使う。ファイルSHA-256は `ae88c656f417ec98b86d406bb9d073eb31ee9d30cfe47145b8db702c97890985`。入力は同じF7の `floor/generated/extra.npy`。他の差分と同様、検算後に先頭6列を書き換えて保存する。

接合規則自体を編集する場合は [repair.py](joins/repair.py) を使う。9入力を同ファイル `run()` の相対パスに配置し、`python joins/repair.py --work <作業木> --out <新しい出力先>` を実行する。`forest7/` はF7の `scene/`、`form4/` と `eco3/` は `BASE_RUN/run/work/` 内の同名ディレクトリ、`palette/clean-run/wash-prepared/earth/basin.npz` は採用地形に対応する。保存時、4つのNPYと監査表が原本と全バイト一致した。参照するSHAは [入出力の監査](joins/generated/audit.json)、接地の数値は [接合の検査](joins/generated/verification.json) にある。
