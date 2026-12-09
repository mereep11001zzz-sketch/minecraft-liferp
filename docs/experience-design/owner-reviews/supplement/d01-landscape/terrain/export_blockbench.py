"""Write the exact new design triangles as editable Blockbench mesh projects."""
from io import BytesIO
from pathlib import Path
import base64
import hashlib
import json
import sys
import uuid
import numpy as np
from PIL import Image
import landforms as land

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(land.REPO / "docs/progress/09.1-02/futaiwa/materials"))
import surfaces
import form_palette
import floor7
import ecology_floor
import rock_style


def stable_id(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "liferp/d01-landscape/terrain/" + name))


def textures():
    atlas = floor7.apply_atlas(form_palette.apply_atlas(ecology_floor.apply_atlas(surfaces.textures())))
    atlas[5] = rock_style.bedding_tile()
    mapping = {"grass": 1, "trail": 2, "earth": 3, "gravel": 4, "rock": 5, "silt": 6, "turf": 7,
               "sand": 4, "basalt": 5, "ash": 6, "scree": 5}
    colors = {"basalt": [.53, .55, .55], "ash": [.89, .87, .83], "sand": [1.2, 1.13, 1.03]}
    output = []
    for index, (name, native_index) in enumerate(mapping.items()):
        pixels = np.tile(atlas[native_index], (4, 4, 1)).copy()
        if name in colors:
            pixels[..., :3] = np.clip(pixels[..., :3].astype(float) * colors[name], 0, 255)
        stream = BytesIO()
        Image.fromarray(pixels).save(stream, format="PNG", optimize=True)
        encoded = base64.b64encode(stream.getvalue()).decode()
        output.append({"name": name + ".png", "id": str(index), "width": 256, "height": 256, "uv_width": 256, "uv_height": 256,
                       "particle": False, "use_as_default": False, "layers_enabled": False, "file_format": "png", "render_mode": "default",
                       "render_sides": "double", "wrap_mode": "limited", "pbr_channel": "color", "visible": True,
                       "internal": True, "saved": False, "uuid": stable_id("texture/" + name), "source": "data:image/png;base64," + encoded})
    return output, {name: index for index, name in enumerate(mapping)}


def export_one(site, texture_data, texture_indices):
    mesh = land.build(site, "new")
    world = mesh["vertices"]
    shared, groups = np.unique(np.round(world, 8), axis=0, return_inverse=True)
    faces = groups[mesh["faces"]]
    origin = np.array([0., 60., 0.])
    blockbench = np.round((shared - origin) * 16, 6)
    xyz = shared[faces]
    normal = np.cross(xyz[:, 1] - xyz[:, 0], xyz[:, 2] - xyz[:, 0])
    visible = np.linalg.norm(normal, axis=1) > 1e-10
    source_faces = mesh["faces"][visible]
    materials = mesh["material"][visible]
    faces, xyz, normal = faces[visible], xyz[visible], normal[visible]
    normal /= np.maximum(np.linalg.norm(normal, axis=1)[:, None], 1e-12)
    normal = np.where(normal[:, 1, None] < 0, -normal, normal)
    tangent = np.cross(np.array([0., 0., 1.]), normal)
    lengths = np.linalg.norm(tangent, axis=1)
    tangent[lengths < .001] = [1, 0, 0]
    tangent /= np.maximum(np.linalg.norm(tangent, axis=1)[:, None], 1e-12)
    bitangent = np.cross(normal, tangent)
    u = np.einsum("nvi,ni->nv", xyz, tangent) * 16
    v = np.einsum("nvi,ni->nv", xyz, bitangent) * 16
    uv = np.stack([u, v], axis=-1)
    # Each original 64 px material repeats four times in the embedded texture.
    # Moving a face by an integer 64 px period preserves its sampled appearance.
    uv -= np.floor(uv.min(axis=1)[:, None, :] / 64) * 64
    if np.max(uv) >= 256:
        raise ValueError("A face exceeds the native repeated texture dimensions")
    project_faces = {}
    for index, (face, coordinates, material) in enumerate(zip(faces, uv, materials)):
        keys = [str(int(vertex)) for vertex in face]
        project_faces[str(index)] = {"vertices": keys, "uv": {key: np.round(coord, 5).tolist() for key, coord in zip(keys, coordinates)},
                                      "texture": texture_indices[str(material)]}
    element_id = stable_id(site + "/mesh")
    element = {"name": site + "-new-land-and-adjacent-area", "type": "mesh", "uuid": element_id,
               "origin": [0, 0, 0], "rotation": [0, 0, 0], "shading": "flat", "export": True, "visibility": True,
               "locked": False, "vertices": {str(index): point.tolist() for index, point in enumerate(blockbench)}, "faces": project_faces}
    project = {"meta": {"format_version": "5.0", "model_format": "free", "box_uv": False}, "name": site + "-new",
               "resolution": {"width": 256, "height": 256}, "elements": [element], "groups": [], "outliner": [element_id], "textures": texture_data,
               "unhandled_root_fields": {"world_origin_m": origin.tolist(), "blockbench_units_per_metre": 16,
                                         "source": "landforms.py + landform-inputs.json", "status": "D01 design candidate; support proposals remain separate"}}
    path = HERE / (site + "-new.bbmodel")
    path.write_text(json.dumps(project, ensure_ascii=False, separators=(",", ":")) + "\n")
    reconstructed = blockbench / 16 + origin
    geometry_error = np.max(np.abs(reconstructed[faces] - world[source_faces]))
    edge_world = np.linalg.norm(xyz[:, 1] - xyz[:, 0], axis=1)
    edge_uv = np.linalg.norm(uv[:, 1] - uv[:, 0], axis=1)
    relative_texel_error = np.max(np.abs(edge_uv - edge_world * 16))
    if geometry_error > 1e-6 or relative_texel_error > 1e-6:
        raise ValueError("Blockbench export changed geometry or texture density")
    return {"path": path.name, "size_bytes": path.stat().st_size, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "vertices": len(shared), "triangles": len(faces), "zero_area_triangles_omitted": int(np.count_nonzero(~visible)), "max_geometry_roundtrip_error_m": float(geometry_error),
            "max_uv_edge_length_error_px": float(relative_texel_error), "pixels_per_metre": 16}


def main():
    texture_data, texture_indices = textures()
    output = [export_one(site, texture_data, texture_indices) for site in ["futaiwa", "estuary", "coast", "volcano"]]
    (HERE / "blockbench-check.json").write_text(json.dumps({"models": output, "root_origin_m": [0, 60, 0], "blockbench_ui_opened": False}, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
