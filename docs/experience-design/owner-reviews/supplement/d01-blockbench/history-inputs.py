"""Reproduce the rejected 47-page scenes without modifying historical sources.

Run from any directory. Requires Python 3.11+, NumPy, SciPy, Pillow and a C++17
compiler. Bulky arrays and extracted C inputs remain under --work (default:
<repo>/build/d01-blockbench-review). The existing prepare_meadow.py entry point
restores and verifies C inputs when absent. No full source ZIP is extracted.

The historical Studio argument 'new' means the REJECTED 47-page proposal.
Its argument 'old' means the older 49-page reconstruction. Neither is adopted.
"""
from pathlib import Path
import argparse
import gc
import hashlib
import importlib.util
import json
import os
import subprocess
import sys

sys.dont_write_bytecode = True
import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
HISTORY = HERE.parent / 'd01-landscape'
SITES = ('futaiwa', 'estuary', 'coast', 'volcano')
INPUT_NAMES = ('plant-rgba.npy', 'grass.npy', 'flowers.npy',
               'grass-owners.npy', 'flowers-owners.npy', 'plants.npz')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def array_sha(value):
    return hashlib.sha256(np.ascontiguousarray(value)).hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2,
        default=lambda v: v.tolist() if hasattr(v, 'tolist') else str(v)) + '\n')


def ensure_symlink(path, target):
    path, target = Path(path), Path(target)
    resolved = (path.parent / target).resolve() if not target.is_absolute() else target.resolve()
    if path.is_symlink() or path.exists():
        if path.resolve() != resolved:
            raise ValueError(f'Existing path has another target: {path}')
        return
    path.symlink_to(target, target_is_directory=resolved.is_dir())


def run(work, input_folder=None, report=None):
    work = Path(work).resolve()
    inputs = Path(input_folder).resolve() if input_folder else work / 'adopted-meadow'
    output = work / 'old47-scenes'
    adapter = work / 'old47-inputs'
    work.mkdir(parents=True, exist_ok=True)
    output.mkdir(exist_ok=True)
    adapter.mkdir(exist_ok=True)
    if not all((inputs / n).is_file() for n in INPUT_NAMES):
        if input_folder:
            raise FileNotFoundError(f'Incomplete adopted C input directory: {inputs}')
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        subprocess.run([sys.executable, '-B', str(REPO / 'tools/futaiwa/prepare_meadow.py'),
                        '--out', str(inputs)], env=env, check=True)
    for folder in ('plants', 'geometry'):
        ensure_symlink(adapter / folder, inputs)

    historical_manifest_path = HISTORY / 'render/scene-manifest.json'
    historical_manifest = json.loads(historical_manifest_path.read_text())
    # Keep all historical Python, JSON, model and raster sources byte-identical.
    protected = sorted(set(p for pattern in ('*.py', '*.json', '*.bbmodel', '*.cpp')
                           for p in HISTORY.rglob(pattern)))
    before = {str(p.relative_to(REPO)): sha(p) for p in protected}
    spec = importlib.util.spec_from_file_location('rejected47_studio', HISTORY / 'render/render.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    # Studio writes placement records through this function. Redirect every one.
    module.save_json = lambda path, data: write_json(output / 'records' / Path(path).name, data)
    studio = module.Studio(adapter)
    # Historical main() allocated water first, then loaded four registered old49
    # models before building rejected47. Preload textures in that exact order;
    # no old49 geometry is inserted in any rejected47 scene.
    studio.terrain_mesh('futaiwa', 'old', flat=True)
    preload = []
    for entry in studio.registered:
        name = entry['id']
        source = (module.HERE.parent.parent / 'd01/T043-010-crown.bbmodel'
                  if name == 'T043-010' else module.SOURCE / f'{name}.bbmodel')
        first = len(studio.tiles)
        studio.read_model(source)
        preload.append({'source': str(source.relative_to(REPO)), 'sha256': sha(source),
                        'atlas_indices': list(range(first, len(studio.tiles)))})

    verification = {
        'schema': 'liferp-d01-rejected47-reconstruction-1',
        'status': 'Historical comparison only; rejected47 remains rejected',
        'reproduction_command': 'python docs/experience-design/owner-reviews/supplement/d01-blockbench/history-inputs.py',
        'optional_work_argument': '--work /absolute/path/to/review-work',
        'optional_input_argument': '--inputs /absolute/path/to/verified-adopted-meadow',
        'default_work': 'build/d01-blockbench-review',
        'output_subdirectory': 'old47-scenes',
        'historical_source': str(historical_manifest_path.relative_to(REPO)),
        'historical_manifest_sha256': sha(historical_manifest_path),
        'exporter_sha256': sha(__file__),
        'version_argument': 'new',
        'geometry_layout': {'dtype': 'float32', 'shape': ['triangles', 3, 15],
            'units': 'metres', 'columns': {'0:3': 'position', '3:6': 'normal',
            '6:8': 'UV normalized to 256 pixels', '8': 'atlas layer',
            '9:12': 'RGB multiplier', '12': 'legacy material flag, 0 for rejected47',
            '13': 'root class: 1 adjusted; 2 adopted J', '14': 'smooth terrain normal flag'}},
        'input_npy_file_sha256': {n: sha(inputs / n) for n in INPUT_NAMES},
        'source_code_hashes': studio.source_hashes,
        'startup_texture_preload': preload,
        'sites': {},
        'scope_notes': [
            'Exact original scene() and new_wood() code generates placement and root adjustments.',
            'Source scene array hashes include all 15 columns, including normals, UVs and material indices.',
            'Historical material and plant arrays are temporary local reproduction outputs, not committed assets.',
            'The shared atlas is the final cumulative atlas. Per-site aliases point to that same file.',
            'No original history-source file is edited; save_json output is redirected to local records/.',
        ],
    }
    for site in SITES:
        print(f'Reconstructing rejected47: {site}', flush=True)
        scene = studio.scene(site, 'new')
        terrain = studio.terrain_mesh(site, 'new')
        water = studio.water_mesh(site)
        np.save(output / f'{site}.npy', scene)
        np.save(output / f'{site}-terrain.npy', terrain)
        np.save(output / f'{site}-water.npy', water)
        actual = studio.scene_records[f'{site}-new']
        expected = historical_manifest[f'{site}-new']
        geometry_hash = array_sha(scene)
        models = {r['model']: r['model_sha256'] for r in actual['tree_instances']}
        expected_models = {r['model']: r['model_sha256'] for r in expected['tree_instances']}
        verification['sites'][site] = {
            'scene_file': f'{site}.npy', 'atlas_file': f'{site}-atlas.npy',
            'shape': list(scene.shape), 'array_sha256': geometry_hash,
            'expected_array_sha256': expected['geometry_sha256'],
            'array_matches_saved_manifest': geometry_hash == expected['geometry_sha256'],
            'npy_sha256': sha(output / f'{site}.npy'),
            'positions_sha256': array_sha(scene[:, :, :3]),
            'terrain_triangles': len(terrain), 'terrain_array_sha256': array_sha(terrain),
            'water_triangles': len(water), 'water_array_sha256': array_sha(water),
            'material_min_max': [int(scene[:, :, 8].min()), int(scene[:, :, 8].max())],
            'tree_instance_count': len(actual['tree_instances']),
            'tree_instance_records_match': actual['tree_instances'] == expected['tree_instances'],
            'models_match_saved_manifest': models == expected_models,
            'model_sha256': models,
            'source_code_hashes_match': actual['source_code_hashes'] == expected['source_code_hashes'],
            'support_sha256_match': actual['support_source_sha256'] == expected['support_source_sha256'],
        }
        studio.scenes.clear()
        del scene, terrain, water
        gc.collect()
    atlas = np.ascontiguousarray(studio.tiles, dtype=np.uint8)
    np.save(output / 'atlas.npy', atlas)
    for site in SITES:
        ensure_symlink(output / f'{site}-atlas.npy', Path('atlas.npy'))
        assert verification['sites'][site]['material_min_max'][1] < len(atlas)
    write_json(output / 'generated-scene-records.json', studio.scene_records)
    verification['atlas'] = {'file': 'atlas.npy', 'shape': list(atlas.shape),
        'dtype': 'uint8', 'array_sha256': array_sha(atlas), 'npy_sha256': sha(output / 'atlas.npy'),
        'all_site_indices_in_range': True}
    after = {str(p.relative_to(REPO)): sha(p) for p in protected}
    verification['existing_history_sources_unchanged'] = before == after
    verification['all_scene_arrays_match_saved_manifest'] = all(
        r['array_matches_saved_manifest'] for r in verification['sites'].values())
    verification['all_model_sources_match_saved_manifest'] = all(
        r['models_match_saved_manifest'] for r in verification['sites'].values())
    verification['all_placement_and_root_adjustment_records_match'] = all(
        r['tree_instance_records_match'] for r in verification['sites'].values())
    write_json(output / 'export-manifest.json', verification)
    if report:
        write_json(report, verification)
    if not all(verification[k] for k in (
            'existing_history_sources_unchanged', 'all_scene_arrays_match_saved_manifest',
            'all_model_sources_match_saved_manifest', 'all_placement_and_root_adjustment_records_match')):
        raise RuntimeError(f'Historical reconstruction differs; inspect {output / "export-manifest.json"}')
    print(f'All four arrays exactly match saved scene hashes. Atlas: {atlas.shape}.', flush=True)
    return verification


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work', type=Path, default=REPO / 'build/d01-blockbench-review')
    parser.add_argument('--inputs', type=Path, help='Existing verified adopted-meadow inputs; otherwise restore under --work')
    parser.add_argument('--report', type=Path, default=HERE / 'history-reconstruction.json',
                        help='Small verification JSON, outside immutable historical sources')
    args = parser.parse_args()
    run(args.work, args.inputs, args.report)
