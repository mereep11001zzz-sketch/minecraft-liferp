"""Editable D01 landform study, in metres. Read-only support and new visible land.

The named divide, rock-face, hollow and bank controls in landform-inputs.json
define the large shapes. The old accepted support is never overwritten.
"""
from functools import lru_cache
from pathlib import Path
import hashlib
import importlib.util
import json
from types import SimpleNamespace
from tempfile import gettempdir
from zipfile import ZipFile
import numpy as np
from scipy.interpolate import PchipInterpolator, RBFInterpolator
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree, Delaunay

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[5]
SOURCE = REPO / "docs/progress/09.1-01/futaiwa/terrain"
INPUT = json.loads((HERE / "landform-inputs.json").read_text())
BASIN = dict(np.load(SOURCE / "basin.npz"))
ROUTE = np.genfromtxt(SOURCE / "route.csv", delimiter=",", names=True)
ROUTE_TREE = cKDTree(np.column_stack([ROUTE["x"], ROUTE["z"]]))
PALETTE = {
    "grass": [103, 122, 64], "trail": [125, 106, 77],
    "earth": [124, 103, 75], "gravel": [140, 135, 119],
    "rock": [118, 122, 117], "silt": [98, 96, 68],
    "turf": [117, 123, 77], "sand": [193, 180, 135],
    "basalt": [82, 83, 82], "ash": [132, 124, 108],
    "water": [74, 118, 133], "scree": [111, 109, 101]
}
MATERIAL_NAMES = np.array(["earth", "grass", "trail", "earth", "gravel", "rock", "silt", "turf"])


def smooth(value):
    clipped = np.clip(value, 0., 1.)
    return clipped * clipped * (3. - 2. * clipped)


def sample(array, x, z):
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float))
    shape = x.shape
    points = [np.clip(z.ravel(), 0, array.shape[0] - 1), np.clip(x.ravel(), 0, array.shape[1] - 1)]
    return map_coordinates(array, points, order=1, mode="nearest").reshape(shape)


def curve(knots_z, knots_values, z):
    return PchipInterpolator(knots_z, knots_values)(np.clip(z, knots_z[0], knots_z[-1]))


def profile(x, positions, elevations):
    """Shape-preserving cubic sections retain convex crests and concave toes."""
    spans = [np.maximum(positions[i + 1] - positions[i], .01) for i in range(len(positions) - 1)]
    slopes = [(elevations[i + 1] - elevations[i]) / spans[i] for i in range(len(spans))]
    derivatives = [slopes[0]]
    for index in range(1, len(positions) - 1):
        before, after = slopes[index - 1], slopes[index]
        same_sign = before * after > 0
        weight_a = 2 * spans[index] + spans[index - 1]
        weight_b = spans[index] + 2 * spans[index - 1]
        denominator = weight_a / np.where(same_sign, before, 1) + weight_b / np.where(same_sign, after, 1)
        derivatives.append(np.where(same_sign, (weight_a + weight_b) / denominator, 0))
    derivatives.append(slopes[-1])
    result = np.asarray(elevations[0], float) + np.zeros_like(x)
    for index, span in enumerate(spans):
        t = np.clip((x - positions[index]) / span, 0., 1.)
        segment = ((2 * t ** 3 - 3 * t ** 2 + 1) * elevations[index]
                   + (t ** 3 - 2 * t ** 2 + t) * span * derivatives[index]
                   + (-2 * t ** 3 + 3 * t ** 2) * elevations[index + 1]
                   + (t ** 3 - t ** 2) * span * derivatives[index + 1])
        result = np.where(x >= positions[index], segment, result)
    return result


def old_support(x, z):
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float))
    ix = np.clip(np.floor(x).astype(int), 0, 111)
    iz = np.clip(np.floor(z).astype(int), 0, 127)
    u, v = x - ix, z - iz
    corners = BASIN["corners"][iz, ix]
    return np.where(u >= v,
                    corners[..., 0] * (1 - u) + corners[..., 1] * (u - v) + corners[..., 3] * v,
                    corners[..., 0] * (1 - v) + corners[..., 2] * (v - u) + corners[..., 3] * u)


_wet = BASIN["water_kind"] > 0
_channel_z = np.flatnonzero(_wet.any(axis=1))
_channel_x = np.array([np.flatnonzero(_wet[row]).mean() + .5 for row in _channel_z])
_channel_y = np.array([np.nanmedian(BASIN["water"][row]) for row in _channel_z])
_bank_left = np.array([np.flatnonzero(_wet[row])[0] for row in _channel_z], dtype=float)
_bank_right = np.array([np.flatnonzero(_wet[row])[-1] + 1 for row in _channel_z], dtype=float)
_shore_vertices = np.zeros((129, 113), dtype=float)
for _row in _channel_z:
    _columns = np.flatnonzero(_wet[_row])
    _shore_vertices[_row:_row + 2, _columns[0]:_columns[-1] + 2] = 1.


def river_reference(z):
    stations = np.r_[-48, 0, _channel_z, 176]
    return np.interp(z, stations, np.r_[52, 56, _channel_x, 48]), np.interp(z, stations, np.r_[75.9, 71.4, _channel_y, 58.9])


def futaiwa_curve(name, z):
    control = INPUT["futaiwa"]
    adjacent = control["adjacent_" + name]
    stations = control["adjacent_stations_z"][:2] + control["stations_z"] + control["adjacent_stations_z"][2:]
    values = adjacent[:2] + control[name] + adjacent[2:]
    return curve(stations, values, z)


def preservation_weight(x, z):
    """One means new visible shape. Zero retains exact old local contact."""
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float))
    points = np.column_stack([x.ravel(), z.ravel()])
    route_distance = ROUTE_TREE.query(points)[0].reshape(x.shape)
    control = INPUT["futaiwa"]
    core = control["route_visual_core_radius"]
    transition = control["route_transition_radius"]
    weight = smooth((route_distance - core) / (transition - core))
    for ax, az, radius, outer in control["retained_anchors"]:
        distance = np.hypot(x - ax, z - az)
        weight = np.minimum(weight, smooth((distance - radius) / (outer - radius)))
    # Only original wet-cell vertices and the dry islands inside the same channel
    # are fixed. The adjacent dry bank is redesigned from its own cut and bar controls.
    river_weight = 1. - sample(_shore_vertices, x, z)
    return np.minimum(weight, river_weight)


def futaiwa_macro_shape(x, z):
    control = INPUT["futaiwa"]
    stations = control["stations_z"]
    west = futaiwa_curve("west_divide_x", z)
    west_height = futaiwa_curve("west_divide_above_water", z)
    east = futaiwa_curve("east_divide_x", z)
    east_height = futaiwa_curve("east_divide_above_water", z)
    center, level = river_reference(z)
    toe = center + futaiwa_curve("east_rock_toe_offset", z)
    north_exposure = smooth((z - 13) / 7) * (1 - smooth((z - 35) / 7))
    middle_exposure = smooth((z - 50) / 4) * (1 - smooth((z - 63) / 6))
    south_exposure = smooth((z - 89) / 7) * (1 - smooth((z - 109) / 9))
    exposure = np.maximum.reduce([north_exposure, middle_exposure, south_exposure])
    toe += north_exposure * (.20 * (z - 29) - .7)
    toe += middle_exposure * (-.25 * (z - 59) + .4)
    toe += south_exposure * (.10 * (z - 104) + 1.)
    rock_height = futaiwa_curve("east_rock_height", z) * exposure
    left_positions = [0 * x - 48, 0 * x, west - 4, west, west + .24 * (center - west),
                      west + .61 * (center - west), center - 5, center - 2, center]
    left_elevations = [level + west_height - 12, level + west_height - 6, level + west_height - .8, level + west_height,
                       level + west_height * .69, level + west_height * .23,
                       level + .4, level - .25, level - 1.1]
    cliff_width = 1.4 * exposure + 4.0 * (1 - exposure)
    cliff_top = np.minimum(toe + cliff_width, east - 3.5)
    right_positions = [center, center + 3, center + 6, toe, cliff_top, east - 2, east, east + 7, x * 0 + 112, x * 0 + 160]
    right_elevations = [level - 1.1, level + .2, level + 1.15, level + 3.7,
                        level + 3.7 + rock_height, level + east_height - 1.3,
                        level + east_height, level + east_height - 1.8, level + east_height - 8, level + east_height - 14]
    shape = np.where(x <= center, profile(x, left_positions, left_elevations), profile(x, right_positions, right_elevations))
    # Each shallow hollow has a named position and catchment direction.
    for hx, hz, width, length, depth in control["west_soil_hollows"] + control["east_scree_hollows"]:
        ellipse = ((x - hx) / width) ** 2 + ((z - hz) / length) ** 2
        shape -= depth * np.maximum(0, 1 - ellipse) ** 2
    hx, hz, width, length, rise = control["southern_promontory"]
    ellipse = ((x - hx) / width) ** 2 + ((z - hz) / length) ** 2
    shape += rise * np.maximum(0, 1 - ellipse) ** 2
    for cap in control["outcrop_caps"]:
        cx, cz = cap["center_xz"]
        half_width, half_length = cap["half_width_length"]
        axis = np.asarray(cap["axis_xz"], dtype=float)
        axis /= np.linalg.norm(axis)
        across = axis[0] * (x - cx) + axis[1] * (z - cz)
        along = -axis[1] * (x - cx) + axis[0] * (z - cz)
        envelope = smooth((half_width - np.abs(across)) / 1.7) * smooth((half_length - np.abs(along)) / 2.1)
        plane = level + cap["height_above_water"] + cap["slope_xz"][0] * (x - cx) + cap["slope_xz"][1] * (z - cz)
        shape -= np.maximum(0., shape - plane) * envelope
    fault = control["oblique_fracture"]
    fx, fz = fault["center_xz"]
    axis_x, axis_z = fault["cross_axis_xz"]
    across = axis_x * (x - fx) + axis_z * (z - fz)
    along = -axis_z * (x - fx) + axis_x * (z - fz)
    cleft = np.maximum(0., 1 - np.abs(across) / fault["half_width"])
    cleft *= smooth((fault["half_length"] - np.abs(along)) / 2.5)
    shape -= fault["depth"] * cleft
    shape = bank_shapes(x, z, shape, level)
    return shape


def bank_shapes(x, z, land_height, level):
    """A cut bank and a wide depositional bar have independent land-side profiles."""
    left = np.interp(z, _channel_z, _bank_left)
    right = np.interp(z, _channel_z, _bank_right)
    controls = INPUT["futaiwa"]["bank_cuts"]
    cut = controls["east_erosion"]
    influence = curve(cut["z"], cut["influence"], z)
    crest = curve(cut["z"], cut["crest_offset"], z)
    rise = curve(cut["z"], cut["crest_height"], z)
    back = curve(cut["z"], cut["back_width"], z)
    distance = x - right
    cut_top = level + rise * smooth((distance - np.maximum(.1, crest - .75)) / .75)
    cut_top += .12 * np.maximum(distance - crest, 0)
    influence *= smooth(distance / .45) * (1 - smooth((distance - crest - 1.2) / np.maximum(1., back - crest - 1.2)))
    land_height = land_height * (1 - influence) + cut_top * influence
    bar = controls["west_deposit"]
    influence = curve(bar["z"], bar["influence"], z)
    width = curve(bar["z"], bar["shelf_width"], z)
    rise = curve(bar["z"], bar["shelf_rise"], z)
    distance = left - x
    bar_top = level + rise * smooth(distance / np.maximum(.5, width))
    influence *= smooth(distance / .5) * (1 - smooth((distance - width) / 3.0))
    return land_height * (1 - influence) + bar_top * influence


@lru_cache(maxsize=1)
def route_grade_correction():
    """Carry the accepted longitudinal grade into the entire soil shoulder."""
    indices = np.unique(np.r_[np.arange(0, len(ROUTE), 16), len(ROUTE) - 1])
    route_points = np.column_stack([ROUTE["x"][indices], ROUTE["z"][indices]])
    required = ROUTE["y"][indices] - futaiwa_macro_shape(route_points[:, 0], route_points[:, 1])
    anchor_points = np.array([[x, z] for x in [0, 78, 112] for z in [0, 24, 48, 72, 96, 128]]
                            + [[26, 0], [49, 0], [26, 128], [50, 128], [76.5, 121.5]], dtype=float)
    points = np.concatenate([route_points, anchor_points])
    values = np.r_[required, np.zeros(len(anchor_points))]
    return RBFInterpolator(points, values, kernel="thin_plate_spline", smoothing=.16)


def futaiwa_shape(x, z):
    x, z = np.broadcast_arrays(x, z)
    points = np.column_stack([x.ravel(), z.ravel()])
    correction = route_grade_correction()(points).reshape(x.shape)
    outside_distance = np.hypot(x - np.clip(x, 0, 112), z - np.clip(z, 0, 128))
    return futaiwa_macro_shape(x, z) + correction * np.exp(-(outside_distance / 20) ** 2)


def estuary_shape(x, z):
    control = INPUT["estuary"]
    center = curve(control["river_axis_knots_z"], control["river_axis_knots_x"], z)
    width = curve(control["river_axis_knots_z"], control["channel_halfwidth"], z)
    across = x - center
    outer = np.abs(across) - width
    floodplain = 61.2 + .035 * (92 - z) + .65 * smooth((np.abs(across) - 14) / 20)
    # The west bar is broad at the bend. The opposite bank has a narrow scarp.
    bar = .9 * np.maximum(0, 1 - ((x - 48) / 16) ** 2 - ((z - 64) / 26) ** 2)
    side_width = np.where(across < 0, 7.5, 1.6)
    shore_weight = smooth(outer / side_width)
    riverbed = 58.5 + .016 * (86 - z)
    land = riverbed * (1 - shore_weight) + (floodplain + bar) * shore_weight
    sea_weight = smooth((z - 96) / 23)
    sandbar = 2.3 * np.maximum(0, 1 - ((x - 27) / 26) ** 2 - ((z - 109) / 7.5) ** 2)
    return land * (1 - sea_weight) + (57.8 + sandbar) * sea_weight


def coast_shape(x, z):
    control = INPUT["coast"]
    shore = curve(control["shore_knots_x"], control["shore_knots_z"], x)
    inland = shore - z
    headland = smooth((x - 46) / 26)
    dune = 1.8 * np.maximum(0, 1 - ((x - 29) / 29) ** 2 - ((z - 50) / 15) ** 2)
    sand = 59.9 + .038 * inland + .0015 * np.maximum(inland, 0) ** 2 + dune
    rock = 59.2 + 7.2 * smooth((inland + 1.2) / 2.4) + .052 * np.maximum(inland - 2, 0)
    rock += 2.1 * np.maximum(0, 1 - ((x - 89) / 19) ** 2 - ((z - 36) / 22) ** 2)
    land = sand * (1 - headland) + rock * headland
    # Oblique reefs belong to the bedrock, with three different lengths and crests.
    for rx, rz, length, width, top in [(79, 77, 13, 3, 1.0), (100, 83, 9, 2.5, 1.9), (63, 80, 7, 2, .35)]:
        along = .88 * (x - rx) + .47 * (z - rz)
        across = -.47 * (x - rx) + .88 * (z - rz)
        ridge = np.maximum(0, 1 - np.abs(along) / length) * np.maximum(0, 1 - np.abs(across) / width)
        land = np.maximum(land, 58.2 + (top + 2) * ridge)
    offshore = smooth((z - shore - 14) / 21)
    return land * (1 - offshore) + 56.5 * offshore


def volcano_shape(x, z):
    local_x, local_z = x - 56, z - 28
    radial_x, radial_z = local_x + 4, local_z - 39
    radius = np.sqrt((radial_x * .92) ** 2 + radial_z ** 2)
    # Hollow crater, abrupt inner wall, different outer slopes on each side.
    cone = np.interp(radius, [0, 4.5, 6.5, 8.5, 11, 18, 31, 65], [4.2, 4.2, 8.5, 15, 14, 8, 1, 0])
    notch = .78 * np.exp(-((local_x - .8) / 2.8) ** 2) * smooth((39 - local_z) / 8)
    cone *= 1 - notch
    base = 60 + .058 * local_z
    axis = curve([-28, 0, 14, 27, 39, 55, 100], [-1, .65, 2.1, -.7, 1.4, 1.6, 0], local_z)
    across = np.abs(local_x - axis)
    old_terrace = 1.4 * smooth((across - 2.2) / 1.1) + .9 * smooth((across - 6) / 3)
    old_terrace *= 1 - smooth((local_z - 24) / 13)
    ash_hollow = .95 * np.maximum(0, 1 - ((local_x + 13) / 8) ** 2 - ((local_z - 19) / 13) ** 2)
    talus = 2.3 * np.maximum(0, 1 - ((local_x - 12) / 9) ** 2 - ((local_z - 26) / 16) ** 2)
    return base + cone + old_terrace - ash_hollow + talus


def continuous_shape(site, x, z):
    functions = {"futaiwa": futaiwa_shape, "estuary": estuary_shape, "coast": coast_shape, "volcano": volcano_shape}
    return functions[site](np.asarray(x, float), np.asarray(z, float))


@lru_cache(maxsize=8)
def corners(site, version="new"):
    if site == "futaiwa" and version == "old":
        return BASIN["corners"].copy()
    z, x = np.mgrid[:128, :112].astype(float)
    points_x = np.stack([x, x + 1, x, x + 1], axis=-1)
    points_z = np.stack([z, z, z + 1, z + 1], axis=-1)
    shape = continuous_shape(site, points_x, points_z)
    if site == "futaiwa":
        weight = preservation_weight(points_x, points_z)
        shape = BASIN["corners"] * (1 - weight) + shape * weight
    return shape


def height(site, version, x, z):
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float))
    if site == "volcano" and version == "old":
        return sample(native_volcano()["visible"], (x - 12) * 16, (z - 8) * 16) + 60
    ix = np.clip(np.floor(x).astype(int), 0, 111)
    iz = np.clip(np.floor(z).astype(int), 0, 127)
    u, v = x - ix, z - iz
    values = corners(site, version)[iz, ix]
    result = np.where(u >= v, values[..., 0] * (1 - u) + values[..., 1] * (u - v) + values[..., 3] * v,
                     values[..., 0] * (1 - v) + values[..., 2] * (v - u) + values[..., 3] * u)
    outside = (x < 0) | (x > 112) | (z < 0) | (z > 128)
    if version == "new" and np.any(outside):
        ox, oz = x[outside], z[outside]
        edge_x, edge_z = np.clip(ox, 0, 112), np.clip(oz, 0, 128)
        edge_delta = height(site, version, edge_x, edge_z) - continuous_shape(site, edge_x, edge_z)
        continuation = continuous_shape(site, ox, oz) + edge_delta * (1 - smooth(np.hypot(ox - edge_x, oz - edge_z) / 8))
        result = result.copy()
        result[outside] = continuation
    return result


def surface(site, version, x, z):
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float))
    if site == "futaiwa" and version == "old":
        return MATERIAL_NAMES[BASIN["material"][np.clip(z.astype(int), 0, 127), np.clip(x.astype(int), 0, 111)]]
    if site == "volcano" and version == "old":
        return np.full(x.shape, "basalt", dtype="<U8")
    h = height(site, version, x, z)
    slope = np.hypot(height(site, version, x + .2, z) - height(site, version, x - .2, z),
                     height(site, version, x, z + .2) - height(site, version, x, z - .2)) / .4
    material = np.full(x.shape, "grass", dtype="<U8")
    if site == "futaiwa":
        center, level = river_reference(z)
        material = np.full(x.shape, "grass", dtype="<U8")
        for rx, rz, width, length in [(85, 29, 10, 18), (83, 60, 8, 9), (81, 105, 9, 16), (76, 126, 4.5, 5.5)]:
            ellipse = ((x - rx) / width) ** 2 + ((z - rz) / length) ** 2
            material = np.where((ellipse < 1) & (slope > .45), "rock", material)
            material = np.where((ellipse < 1.35) & (ellipse > .65) & (slope < .65), "gravel", material)
        material = np.where(slope > 1.3, "rock", material)
        for hx, hz, width, length, depth in INPUT["futaiwa"]["west_soil_hollows"]:
            ellipse = ((x - hx) / width) ** 2 + ((z - hz) / length) ** 2
            material = np.where(ellipse < .65, "earth", material)
            material = np.where(ellipse < .15, "silt", material)
        material = np.where((h - level < 1.5) & (slope < .45), "gravel", material)
        cut = INPUT["futaiwa"]["bank_cuts"]["east_erosion"]
        cut_distance = x - np.interp(z, _channel_z, _bank_right)
        cut_crest = curve(cut["z"], cut["crest_offset"], z)
        cut_active = curve(cut["z"], cut["influence"], z) > .15
        material = np.where(cut_active & (cut_distance > .3) & (cut_distance < cut_crest + 1.4), "earth", material)
        bar = INPUT["futaiwa"]["bank_cuts"]["west_deposit"]
        bar_distance = np.interp(z, _channel_z, _bank_left) - x
        bar_width = curve(bar["z"], bar["shelf_width"], z)
        bar_active = curve(bar["z"], bar["influence"], z) > .15
        material = np.where(bar_active & (bar_distance > .1) & (bar_distance < bar_width + 1.), "gravel", material)
        distance = ROUTE_TREE.query(np.column_stack([x.ravel(), z.ravel()]))[0].reshape(x.shape)
        material = np.where(distance < .7, "trail", material)
        material = np.where(preservation_weight(x, z) < .001, surface(site, "old", x, z), material)
    elif site == "estuary":
        material = np.where(h < 61.4, "sand", np.where(h < 62.1, "silt", "grass"))
        material = np.where((slope > .40) & (h > 59.8), "earth", material)
    elif site == "coast":
        material = np.where(x < 59, "sand", "rock")
        material = np.where((z < 46) & (slope < .42), "turf", material)
        material = np.where((x < 46) & (z < 58), "grass", material)
    else:
        material = np.where(slope > .68, "basalt", "ash")
        material = np.where((x > 61) & (x < 77) & (z > 43) & (z < 66) & (slope < .68), "scree", material)
        material = np.where((np.abs(x - 56) < 7) & (z < 57), "basalt", material)
    return np.asarray(material, dtype="<U8")


def water_height(site, x, z):
    if site == "futaiwa":
        return sample(BASIN["water"], x, z)
    if site in ("estuary", "coast"):
        return np.asarray(x) * 0 + 60.
    return np.asarray(x) * 0 + np.nan


def build(site, version="new"):
    """Return editable cell quads triangulated for display, with sealed risers."""
    if site == "volcano" and version == "old":
        native = native_volcano()
        rows, columns = native["visible"].shape
        iz, ix = np.mgrid[:rows, :columns]
        vertices = np.column_stack([(12 + ix / 16).ravel(), (60 + native["visible"]).ravel(), (8 + iz / 16).ravel()]).astype("f4")
        base = (iz[:-1, :-1] * columns + ix[:-1, :-1]).ravel()
        faces = np.stack([base, base + columns, base + columns + 1, base, base + columns + 1, base + 1], axis=-1).reshape(-1, 3).astype("i4")
        return {"vertices": vertices, "faces": faces, "material": np.full(len(faces), "basalt", dtype="<U8")}
    z, x = np.mgrid[:128, :112].astype(float)
    heights = corners(site, version)
    vertices = np.stack([np.stack([x, heights[..., 0], z], axis=-1),
                         np.stack([x + 1, heights[..., 1], z], axis=-1),
                         np.stack([x, heights[..., 2], z + 1], axis=-1),
                         np.stack([x + 1, heights[..., 3], z + 1], axis=-1)], axis=2).reshape(-1, 3)
    base = np.arange(128 * 112) * 4
    faces = np.stack([base, base + 2, base + 3, base, base + 3, base + 1], axis=-1).reshape(-1, 3)
    materials = np.repeat(surface(site, version, x + .5, z + .5).ravel(), 2)
    extras, extra_material = [], []
    # Original discontinuous rock edges remain real faces wherever a contact is retained.
    east_gap = np.maximum(np.abs(heights[:, :-1, 1] - heights[:, 1:, 0]), np.abs(heights[:, :-1, 3] - heights[:, 1:, 2])) > 1e-6
    for iz, ix in zip(*np.where(east_gap)):
        a, b = (iz * 112 + ix) * 4, (iz * 112 + ix + 1) * 4
        extras.extend([[a + 1, b, a + 3], [a + 3, b, b + 2]])
        extra_material.extend(["rock", "rock"])
    south_gap = np.maximum(np.abs(heights[:-1, :, 2] - heights[1:, :, 0]), np.abs(heights[:-1, :, 3] - heights[1:, :, 1])) > 1e-6
    for iz, ix in zip(*np.where(south_gap)):
        a, b = (iz * 112 + ix) * 4, ((iz + 1) * 112 + ix) * 4
        extras.extend([[a + 2, a + 3, b], [a + 3, b + 1, b]])
        extra_material.extend(["rock", "rock"])
    if extras:
        faces = np.concatenate([faces, np.asarray(extras)])
        materials = np.concatenate([materials, extra_material])
    if version == "new":
        outer = build_adjacent(site)
        offset = len(vertices)
        vertices = np.concatenate([vertices, outer["vertices"]])
        faces = np.concatenate([faces, outer["faces"] + offset])
        materials = np.concatenate([materials, outer["material"]])
    return {"vertices": vertices, "faces": faces, "material": materials}


def build_adjacent(site):
    """Edited surrounding land continues each divide across the former survey edge."""
    z, x = np.mgrid[-48:177:4, -48:161:4].astype(float)
    keep = (x < 0) | (x > 112) | (z < 0) | (z > 128)
    ring = np.column_stack([x[keep], z[keep]])
    border = np.array([(x, z) for x in range(113) for z in [0, 128]]
                      + [(x, z) for z in range(129) for x in [0, 112]], dtype=float)
    points = np.unique(np.concatenate([ring, border]), axis=0)
    faces = Delaunay(points).simplices
    centers = points[faces].mean(axis=1)
    outside = (centers[:, 0] < 0) | (centers[:, 0] > 112) | (centers[:, 1] < 0) | (centers[:, 1] > 128)
    faces = faces[outside]
    centers = centers[outside]
    y = height(site, "new", points[:, 0], points[:, 1])
    vertices = np.column_stack([points[:, 0], y, points[:, 1]])
    material = surface(site, "new", centers[:, 0], centers[:, 1])
    return {"vertices": vertices, "faces": faces, "material": material}


@lru_cache(maxsize=1)
def native_volcano():
    """Read the saved 1/16 m fixed support and the exact current R2 visible skin."""
    output = Path(gettempdir()) / "liferp-d01-landscape-volcano-a3666fb.npz"
    if output.exists():
        return dict(np.load(output))
    archive = REPO / "docs/experience-design/phase-02-volcanic-access-source.zip"
    with ZipFile(archive) as source:
        text = source.read("volcano/study.py").decode()
    prefix, separator, _ = text.partition("def build(stage,water,filename):")
    if not separator:
        raise ValueError("Saved volcano source no longer matches the recorded field definition")
    namespace = {"__file__": str(archive.parent / "volcano/study.py")}
    exec(compile(prefix, "saved volcano/study.py", "exec"), namespace)
    study = SimpleNamespace(**namespace)
    r2_path = HERE.parents[1] / "d05-v/surface-r2/render.py"
    spec = importlib.util.spec_from_file_location("saved_volcano_r2", r2_path)
    r2 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r2)
    visible = r2.render_land(study)
    data = {"support": study.land, "visible": visible, "source_origin_xz": np.array([-44., -20.]), "step_m": np.array(.0625),
            "scene_translation_xyz": np.array([56., 60., 28.])}
    np.savez_compressed(output, **data)
    manifest = {"source_archive_sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
                "source_member": "volcano/study.py", "source_member_sha256": hashlib.sha256(text.encode()).hexdigest(),
                "visible_source": str(r2_path.relative_to(REPO)), "visible_source_sha256": hashlib.sha256(r2_path.read_bytes()).hexdigest(),
                "support_sha256": hashlib.sha256(study.land.tobytes()).hexdigest(), "visible_sha256": hashlib.sha256(visible.tobytes()).hexdigest(),
                "sample_step_m": .0625, "native_field_shape": list(study.land.shape), "scene_translation_xyz": [56, 60, 28],
                "scene_xz_domain": [12, 99.9375, 8, 95.9375], "dynamic_lava_included": False,
                "material_status": "old full-resolution shape is exact; albedo assignment awaits original R2 color registration"}
    (HERE / "volcano-native-old-source.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return data


def export():
    stats = {"source_sha256": hashlib.sha256((SOURCE / "basin.npz").read_bytes()).hexdigest(),
             "support_corners_sha256": hashlib.sha256(BASIN["corners"].tobytes()).hexdigest(), "sites": {}}
    for site, version in [("futaiwa", "old"), ("futaiwa", "new"), ("estuary", "new"), ("coast", "new"), ("volcano", "new")]:
        mesh = build(site, version)
        triangles = mesh["vertices"][mesh["faces"]]
        np.savez_compressed(HERE / f"{site}-{version}.npz", xyz=triangles.astype("f4"), material=mesh["material"], corners=corners(site, version))
        stats["sites"][f"{site}-{version}"] = {"triangle_count": len(triangles), "min_y_m": float(triangles[..., 1].min()), "max_y_m": float(triangles[..., 1].max())}
    new = corners("futaiwa", "new")
    delta = new - BASIN["corners"]
    stats["visible_surface_change"] = {"changed_corners": int(np.count_nonzero(np.abs(delta) > 1e-6)), "total_corners": int(delta.size),
                                         "max_lowering_m": float(delta.min()), "max_raising_m": float(delta.max())}
    (HERE / "terrain-check.json").write_text(json.dumps(stats, indent=2) + "\n")


if __name__ == "__main__":
    export()
