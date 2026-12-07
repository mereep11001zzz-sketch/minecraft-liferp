"""Bind the replay's fixed material programs to Minecraft's projection and texture bindings."""
from PIL import Image

TRANSFORMS = "#moj_import <minecraft:dynamictransforms.glsl>\n"
ATLAS = """
uniform sampler2D Sheet;
uniform sampler2D Oak;
vec4 tileGrad(vec3 p, vec2 dx, vec2 dy) {
    if (int(p.z) == 8) return textureGrad(Oak, p.xy * 4., dx * 4., dy * 4.);
    vec2 scale = vec2(1., 1. / 19.);
    return textureGrad(Sheet, (fract(p.xy) + vec2(0., p.z)) * scale, dx * scale, dy * scale);
}
vec4 tile(vec3 p) { return tileGrad(p, dFdx(p.xy), dFdy(p.xy)); }
"""


def export(root, layers, shaders, vertex, land):
    path = root / "shaders/core"
    path.mkdir(parents=True, exist_ok=True)
    textures = root / "textures"
    textures.mkdir(exist_ok=True)
    Image.fromarray(layers.reshape(-1, 64, 4)).save(textures / "basin.png")
    header = "#version 330\n" + TRANSFORMS
    vertex = vertex.replace(shaders.HEAD, header + "#moj_import <minecraft:projection.glsl>\n")
    vertex = vertex.replace("uniform mat4 VP,L;", "#define L TextureMat\n")
    vertex = vertex.replace("gl_Position=VP*vec4(P,1);", """
#ifdef SHADOW_PASS
gl_Position = lightp;
#else
gl_Position = ProjMat * ModelViewMat * vec4(P - ModelOffset, 1.);
#endif
""")
    (path / "basin.vsh").write_text(vertex, encoding="utf-8")
    for name, frag in (("land", land), ("water", shaders.WATER), ("shadow", shaders.DEPTH)):
        frag = frag.replace(shaders.HEAD, header)
        frag = frag.replace("textureGrad(atlas,", "tileGrad(").replace("texture(atlas,", "tile(")
        frag = frag.replace("uniform sampler2DArray atlas;", ATLAS)
        frag = frag.replace("uniform vec3 eye;", "\n#define eye ModelOffset\n")
        frag = frag.replace("uniform int cut;", "const int cut=0;")
        frag = frag.replace("uniform vec3 size;", "const vec3 size=vec3(112.,0.,128.);")
        frag = frag.replace("uniform vec3 sunDir;", "const vec3 sunDir=vec3(-.49386328,.78390997,-.37627679);")
        (path / (name + ".fsh")).write_text(frag, encoding="utf-8")
