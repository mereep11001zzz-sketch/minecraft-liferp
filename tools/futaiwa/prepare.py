"""Export the adopted survey mesh, fixed materials and collision source for the trial JAR."""
import hashlib
import io
import json
import sys
from pathlib import Path
from zipfile import ZipFile

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "docs/progress/09.1-01/futaiwa"
WORK = ROOT / "build/futaiwa-source"
OUT = ROOT / "build/generated/futaiwa/assets/liferp/basin"


def unpack(directory, archive, prefix=""):
    with ZipFile(SOURCE / archive) as z:
        for name in z.namelist():
            if name.startswith(prefix) and "/" not in name[len(prefix):] and name.endswith(".py"):
                (directory / Path(name).name).write_bytes(z.read(name))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    unpack(WORK, "views/render-source.zip")
    unpack(WORK, "appearance-01/replay.zip", "overlay/")
    unpack(WORK, "wash-bank/replay.zip")
    unpack(WORK, "material-family/replay.zip")
    sys.path.insert(0, str(WORK))
    import ground_style, mesh, rock_style, shaders, split_island, surfaces, washing, wood_style

    ref = json.loads((SOURCE / "material-family/verification.json").read_text(encoding="utf-8"))
    survey = SOURCE / "terrain"
    for name in ("route.csv", "basin.npz"):
        data = (survey / name).read_bytes()
        if name.endswith(".csv"):
            data = data.replace(b"\r\n", b"\n")
        assert digest(data) == ref["shared_files_sha256"][name]
    vertices, water, _ = mesh.build(survey / "basin.npz", WORK)
    with np.load(survey / "basin.npz") as basin:
        vertices, flora = washing.reposition(vertices, (WORK / "flora.csv").read_text(), basin)
        basin["corners"].astype(">f4").tofile(OUT / "corners.bin")
        basin["water"].astype(">f4").tofile(OUT / "water-level.bin")
    assert digest(flora.encode()) == ref["shared_files_sha256"]["flora.csv"]
    for name, array in (("terrain", vertices), ("watermesh", water)):
        buf = io.BytesIO()
        np.save(buf, array)
        assert digest(buf.getvalue()) == ref["shared_files_sha256"][name + ".npy"]
    styled, _ = rock_style.rock_faces(vertices)
    np.column_stack((styled, vertices[:, 3:8])).astype("<f4").tofile(OUT / "land.mesh")
    np.column_stack((water, water[:, 3:8])).astype("<f4").tofile(OUT / "water.mesh")

    layers = surfaces.textures()
    layers[5] = rock_style.bedding_tile()
    layers = ground_style.apply_layers(layers)
    # The client fills layer 8 from Minecraft's own oak_log at load time.
    wood_style.oak_side = lambda _: layers[8]
    layers = wood_style.apply_layers(layers, None)
    assert digest(layers[..., 3].tobytes()) == ref["shared_atlas_alpha_sha256"]
    frag = rock_style.fragment_shader(shaders.FRAG)
    frag = ground_style.apply_fragment(washing.gravel_fragment(split_island.apply(frag)))
    from shader_adapter import export
    export(OUT.parent, layers, shaders, rock_style.vertex_shader(shaders.VERT), frag)


if __name__ == "__main__":
    main()
