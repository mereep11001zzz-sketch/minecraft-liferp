"""Offline albedo changes for Futaiwa. All UVs, alpha and shaders stay as saved."""
import hashlib
import random
from pathlib import Path

import numpy as np
from PIL import Image

OAK_RGBA_SHA256 = "8e54912e87d9df3e55c7a57268e6c0ea4022dc8a38781141eefbef1f4cf0fc26"


def rgb(color):
    return tuple(bytes.fromhex(color.strip("#")))


def oak_side(block_dir):
    with Image.open(Path(block_dir) / "oak_log.png") as source:
        pixels = np.asarray(source.convert("RGBA"))
    if pixels.shape != (16, 16, 4) or hashlib.sha256(pixels.tobytes()).hexdigest() != OAK_RGBA_SHA256:
        raise ValueError("Use the saved Java 26.1.2 oak_log side texture")
    return np.tile(pixels, (4, 4, 1))


def reduced_bedding(tile):
    # Follow the saved joints and bedding; reserve the darkest colour for the
    # deepest incisions. A warm upper face picks up the hue of trapped gravel.
    luma = tile[..., :3] @ np.array([.2126, .7152, .0722])
    bounds = (114., 123., 135., 148., 160.)
    colors = ["626b68", "717a75", "7c837e", "878b84", "92968b", "a1a395"]
    return np.asarray([rgb(c) for c in colors], dtype=np.uint8)[np.digitize(luma, bounds)]


def ink_patch(tile, x, y, pattern, color):
    size = tile.shape[0]
    for offset_x, offset_y, width, height in pattern:
        xx = (x + offset_x + np.arange(width)) % size
        yy = (y + offset_y + np.arange(height)) % size
        tile[np.ix_(yy, xx)] = color


def canopy(original, kind):
    # The holes are read from the reference after painting. Nothing below changes
    # the length, silhouette or cast shadow of a leaf panel.
    settings = {
        "ridge": ("60764b", "526740", "748651", "82915a",
                  [(0, 1, 5, 2), (2, 0, 4, 2), (4, -1, 3, 1)],
                  [(0, 1, 3, 1), (2, 0, 3, 1)]),
        "slope": ("4b6554", "40594a", "5c755a", "708367",
                  [(0, 0, 2, 3), (1, 2, 3, 3), (3, 4, 2, 3)],
                  [(1, 0, 1, 3), (2, 2, 2, 2)]),
        "bank":  ("5c7955", "4e694c", "72885b", "839365",
                  [(0, 1, 4, 2), (1, 0, 3, 1), (3, 2, 3, 2), (3, 4, 2, 1)],
                  [(0, 0, 3, 1), (2, 1, 2, 1)]),
    }
    seed = {"ridge": 253, "slope": 389, "bank": 517}[kind]
    base, shadow, middle, high, cluster, small = settings[kind]
    rng = random.Random(seed)
    painted = np.full((64, 64, 3), rgb(base), dtype=np.uint8)
    for i in range(65):
        x, y = rng.randrange(64), rng.randrange(64)
        ink_patch(painted, x, y, cluster, rgb(shadow if i % 3 == 0 else middle))
        if i % 4 == 1:
            ink_patch(painted, x + 1, y, small, rgb(high))
    painted[original[..., 3] == 0] = 0
    return painted


def companion_bark(original, colors):
    # Use the two existing species' grain maps. Rank by the original lightness.
    shades, inv = np.unique(original[..., :3].reshape(-1, 3), axis=0, return_inverse=True)
    if len(shades) != 4:
        raise ValueError("Expected the saved custom four-value bark tile")
    rank = np.argsort(shades @ np.array([.2126, .7152, .0722]))
    lookup = np.empty_like(shades)
    lookup[rank] = [rgb(c) for c in colors]
    return lookup[inv].reshape(64, 64, 3)


def apply_layers(layers, block_dir):
    """Replace only rock and tree RGB in a four-metre atlas (16 texels/m)."""
    result = layers.copy()
    result[5, ..., :3] = reduced_bedding(layers[5])
    result[8] = oak_side(block_dir)
    result[9, ..., :3] = companion_bark(layers[9], ["534d40", "6d604e", "7d6f57", "8b7e60"])
    result[10, ..., :3] = companion_bark(layers[10], ["5b564a", "776d59", "847962", "91866c"])
    for i, kind in [(11, "ridge"), (12, "slope"), (13, "bank")]:
        result[i, ..., :3] = canopy(layers[i], kind)
    assert np.array_equal(layers[..., 3], result[..., 3])
    return result


def apply_fragment(source):
    return source
