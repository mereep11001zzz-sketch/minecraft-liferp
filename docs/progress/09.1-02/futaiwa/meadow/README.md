# 草・花Cを再生成する

ここにある生成器は Meadow 原本の `plants/` と同じ内容。草5,737株と花519株の配置、各株の頂点・UV・材番号、三角面から所有株への対応を再生成できる。`habitat8.py` が立地と生育段階、`generate8.py` が形状、`plants8.py` が11層の顔料（205–215）を定める。旧F7の斜面草（林床の材185–187）だけを外して草・花を加える。従来の他の草本・低木・落葉は引き継ぐ。

## 生成入力

| キー | 入力 | 保存先 |
|---|---|---|
| f0 | 光・土・湿りなどの環境場 | `plants/source-inputs-delta.npz` |
| f1 | F7の草適性と保護域を含む診断場 | 同上 |
| f2 | 地表の数値原本 `basin.npz` | 09.1-01の `futaiwa/terrain/` |
| f3 | 採用経路 `route.csv` | 同上 |
| f4 | 幹・根・倒木の元記録 | `plants/source-inputs-delta.npz` |

差分NPZは元の `plants/source-inputs.npz` のうち f0、f1、f4 と対応する3つのハッシュを収録し、内側の各NPYは原本と同一。素材比較専用の旧草タイルは草花の再生成には使わない。

## 再現手順

この文書と同じディレクトリから実行する。確認環境は Python 3.12.16、NumPy 2.3.5、SciPy 1.17.0。新しく作る一時ディレクトリに生成器と5入力を組み合わせ、原本の入力ハッシュ・全頂点・株IDを照合する。

```sh
python - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import shutil
import subprocess
import sys
import numpy as np

repo = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
terrain = repo / "docs/progress/09.1-01/futaiwa/terrain"
templates = Path("plants")
output = Path("rebuilt-plants").resolve()
with TemporaryDirectory() as tmp:
    kit = Path(tmp) / "plants"
    shutil.copytree(templates, kit)
    with np.load(kit / "source-inputs-delta.npz", allow_pickle=False) as delta:
        inputs = dict(delta)
    for index, name, expected in [
        (2, "basin.npz", "de911c27d835f0a31386b010935ce33e405f361a477fe5d0506f36317341c90a"),
        (3, "route.csv", "86a198f788246ce91f4dd7565c3b523a5bcfbe7a8ee875e9d1e404bb371ad49e"),
    ]:
        blob = (terrain / name).read_bytes()
        if hashlib.sha256(blob).hexdigest() != expected:
            raise ValueError(name)
        inputs[f"f{index}"] = np.frombuffer(blob, dtype=np.uint8)
        inputs[f"hash{index}"] = expected
    np.savez(kit / "source-inputs.npz", **inputs)
    subprocess.run([sys.executable, str(kit / "rebuild8.py"), "--out", str(output)], check=True)
PY
```

`rebuilt-plants/plants.npz` は位置・母群・各株の値と列名を持つ。`grass.npy`・`flowers.npy` の1頂点はfloat32の15列で、XYZは先頭3列、UVは6・7列、材番号は8列（0始まり）。`*-owners.npy` から各三角面の株をたどれる。4ファイルの期待SHA-256は [原本の再現照合表](plants/generated/reproduction-check.json)。

保存時に生成器を実行し、4ファイルがZIP内の採用頂点・所有株とバイト単位で一致し、`plants.npz` 内の6配列、接合検査表と配置検査表も一致した。試験踏み跡の未通行・一度・反復・回復は既存仕様を維持する。草の生成が距離から読む踏圧値は静的な配置用の値。Minecraft上の通行・見え方は実機確認に引き継ぐ。

## 11種のテクスチャを取り出す

この文書のディレクトリから次を実行する。既存アトラスを持っている場合は、同じ `apply_atlas` にその配列を渡し、材205–215を参照する。ここで保存する `plant-rgba.npy` はその11層だけで、先頭が材205、各層は64 × 64のRGBA。必要なライブラリはNumPyとSciPy。

```sh
PYTHONPATH=plants python - <<'PYCODE'
import hashlib
import numpy as np
from plants8 import apply_atlas

rgba = apply_atlas(np.empty((0, 64, 64, 4), dtype=np.uint8))[205:216]
expected = "c7c347cb15c214540caecb422c68d80312835c06a4e5efb1ea4ba092ab64550d"
if hashlib.sha256(rgba.tobytes()).hexdigest() != expected:
    raise ValueError("材205–215のRGBAが保存時の照合値と異なります")
np.save("plant-rgba.npy", rgba)
PYCODE
```

保存時に異なる親アトラス2種から11層の全画素が一致することを確認した。原本ZIPの `plants/generated/materials.json` が個別に記録する新材5層（205・206・208・211・212）も同じRGBAのSHA-256になった。残り6層を含む上記の結合ハッシュは、保存時に原本生成器から測った値。
