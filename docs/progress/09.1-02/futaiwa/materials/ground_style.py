"""Futaiwa material proof. RGB-only; ground layers share a 4 m / 64 texel tile."""
from random import Random

import numpy as np
from PIL import ImageColor

N = 64

# Fine shadow, filled depression, average face, broad light, small upper edge.
COLORS = {
    0: ('#68523f', '#785d45', '#8b6c4e', '#987953', '#a48761'),
    1: ('#627341', '#74844a', '#839450', '#8d9d57', '#99a660'),
    2: ('#986b51', '#ae7d5b', '#bb8963', '#c3956f', '#cf9f7b'),
    3: ('#684e3f', '#795e49', '#886d53', '#967a5d', '#a38768'),
    4: ('#827d70', '#938c7c', '#a7a08f', '#b5ad9b', '#c1baa8'),
    6: ('#575648', '#656151', '#76715d', '#807e68', '#99917a'),
    7: ('#687146', '#7c824c', '#8b9052', '#979b5d', '#a1a165'),
}

# X is a texel, period is a full four metres. Ramps in a single stamp use
# 1=shadow, 2=dark face, 3=field value, 4=light face, 5=small upper edge.
CLODS = [
    ['..44..', '.4444.', '44322.', '.222..'],
    ['.444.', '44442', '.4222'],
    ['..4.', '.442', '4222', '.22.'],
]
SEDIMENT = [
    ['.3333..', '3322222', '.2222..'],
    ['..3333', '332222', '.222..'],
    ['.333.', '33222'],
]
TUFT = [
    ['....4.', '..4444', '.44422', '44222.', '.22...'],
    ['.44.', '4444', '4422', '.22.'],
    ['....44', '..444.', '4442..', '222...'],
]
TRACK = [
    ['..444..', '.444442', '...332.'],
    ['.444.', '44432'],
    ['..444.', '.44444', '.33322'],
]
CHIPS = [
    ['.44.', '4442', '.222'],
    ['.44..', '44442', '34222', '.222.'],
    ['.4.', '442', '.22'],
    ['.44', '442', '22.'],
]


def stamp(index, shape, x, y, ramp, flip, turn):
    for j, row in enumerate(shape):
        for i, value in enumerate(row):
            if value == '.':
                continue
            u, v = (-i if flip else i), j
            if turn:
                u, v = v, u
            index[(y + v) % N, (x + u) % N] = ramp[int(value) - 1]


def gravel_field():
    # Keep adjacent cobbles distinct. A few touching stones look natural, but
    # overlapping highlights must not connect into long streaks at low eye angles.
    r = Random(44901)
    field = np.full((N, N), 2, dtype=np.uint8)
    stamps = [
        ['..44.', '.4444', '33222', '.222.'],
        ['.444', '4444', '3322'],
        ['.44.', '4442', '.32.'],
        ['.444..', '444442', '.3322.'],
        ['..44', '.443', '4422', '.2..'],
        ['.44', '442', '.2.'],
    ]
    centers = []
    for attempt in range(3800):
        x, y = r.randrange(N), r.randrange(N)
        separation = r.choice((3.7, 4.1, 4.8, 5.2))
        if any(min(abs(x-u), N-abs(x-u)) ** 2 + min(abs(y-v), N-abs(y-v)) ** 2 <
               separation ** 2 for u, v in centers):
            continue
        centers.append((x, y))
        ramp = r.choices([(0, 1, 2, 3, 4), (1, 2, 3, 3, 4), (0, 1, 1, 2, 3),
                          (0, 1, 2, 4, 4)], [39, 24, 32, 5])[0]
        stamp(field, r.choice(stamps), x, y, ramp, r.random() < .5, r.random() < .48)
    return field


def painted(layer):
    r = Random(58221 + 137 * layer)
    field = np.full((N, N), 2, dtype=np.uint8)
    if layer in (1, 7):
        # Connected grassy tips overlap soil-visible, shorter, dry sward.
        # A sparse second value remains readable between single-plant silhouettes.
        primary, n = TUFT, 151 if layer == 1 else 121
    elif layer in (0, 3):
        primary, n = CLODS, 151
    elif layer == 2:
        primary, n = TRACK, 91
    elif layer == 4:
        palette = np.array([ImageColor.getrgb(color) for color in COLORS[layer]], np.uint8)
        return palette[gravel_field()]
    else:
        primary, n = SEDIMENT, 126
    for k in range(n):
        if layer == 6:
            ramp = r.choice([(0, 1, 2, 3, 4), (1, 2, 3, 3, 4), (1, 2, 3, 3, 4)])
        elif layer == 2:
            ramp = r.choice([(0, 1, 2, 3, 4), (1, 2, 3, 3, 4), (0, 1, 1, 2, 4)])
        else:
            ramp = r.choice([(0, 1, 2, 3, 4), (1, 2, 3, 3, 4), (0, 0, 1, 2, 4)])
        stamp(field, r.choice(primary), r.randrange(N), r.randrange(N), ramp,
              r.random() < .5, r.random() < (.38 if layer == 2 else .48))
    if layer in (0, 3, 6):
        count = {0: 20, 3: 25, 6: 14}[layer]
        for i in range(count):
            ramp = (0, 1, 3, 4, 4) if i % 5 == 0 else (0, 1, 2, 3, 4)
            stamp(field, r.choice(CHIPS), r.randrange(N), r.randrange(N), ramp,
                  r.random() < .5, r.random() < .5)
    palette = np.array([ImageColor.getrgb(color) for color in COLORS[layer]], np.uint8)
    return palette[field]


def apply_layers(layers):
    """Replace seven ground RGB tiles; leave UVs, IDs, alpha, geometry and light untouched."""
    if layers.shape[1:] != (N, N, 4):
        raise ValueError('Expected the archived RGBA 64 × 64 tile atlas')
    result = layers.copy()
    for layer in COLORS:
        result[layer, :, :, :3] = painted(layer)
    return result


def apply_fragment(source):
    """Darken the moist part of the existing gravel bank only, using the archived water profile."""
    hook = 'float lit=dot(n,sunDir);'
    if source.count(hook) != 1 or 'float treadCover=' not in source:
        raise ValueError('Start with the saved 0a7a89c wash-shelf shader')
    # Mask uses the same two relief triangles and linear water surface as the
    # saved wash apron. Above-water gravel only; the riverbed/water is never recoloured here.
    detail = """
 if (mat==4 && n.y>.45 && pos.x>61. && pos.x<69. && pos.z>79.5 && pos.z<92.) {
    float waterY=64.625-(pos.z-86.)/16.;
    float gap=pos.y-waterY;
    if (gap>.001 && gap<.24) {
       vec2 cell=floor(pos.xz*16.);
       float grains=grain(floor(cell/vec2(3.,2.)));
       float coverage=1.-smoothstep(.025,.21,gap);
       // Pebbles near the edge carry damp fines between the crowns. Use
       // the existing two protected deposits, with no new plants or water.
       float deposit=step(grains,coverage);
       vec3 fine=texture(atlas,vec3(uv,6.)).rgb;
       surface.rgb=mix(surface.rgb,fine,.44*deposit*coverage);
    }
 }
 """
    return source.replace(hook, detail + hook)
