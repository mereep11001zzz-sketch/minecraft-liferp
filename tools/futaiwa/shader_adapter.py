"""Bind the replay's fixed material programs to Minecraft's projection and texture bindings."""
from PIL import Image

TRANSFORMS = "#moj_import <minecraft:dynamictransforms.glsl>\n"
ATLAS = """
uniform sampler2D Sheet;
ivec2 tileOrigin(int layer) {
    return 64 * ivec2(layer % 12, layer / 12);
}
vec4 tileFetch(ivec3 p, int lod) {
    return texelFetch(Sheet, tileOrigin(p.z) + p.xy, lod);
}
vec4 tileGrad(vec3 p, vec2 dx, vec2 dy) {
    vec2 dims = vec2(textureSize(Sheet, 0));
    vec2 t = (vec2(tileOrigin(int(p.z))) + fract(p.xy) * 64.) / dims;
    return textureGrad(Sheet, t, dx * 64. / dims, dy * 64. / dims);
}
vec4 tile(vec3 p) { return tileGrad(p, dFdx(p.xy), dFdy(p.xy)); }
"""


def export(root, layers, shaders, vertex, land, depth):
    path = root / "shaders/core"
    path.mkdir(parents=True, exist_ok=True)
    textures = root / "textures"
    textures.mkdir(exist_ok=True)
    # Pack the 216 complete layers into a 12 x 18 grid, including the spatial masks.
    sheet = layers.reshape(18, 12, 64, 64, 4).transpose(0, 2, 1, 3, 4)
    Image.fromarray(sheet.reshape(18 * 64, 12 * 64, 4)).save(textures / "basin.png")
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
    for name, frag in (("land", land), ("water", shaders.WATER), ("shadow", depth)):
        frag = frag.replace(shaders.HEAD, header)
        frag = frag.replace("textureGrad(atlas,", "tileGrad(").replace("texture(atlas,", "tile(")
        frag = frag.replace("texelFetch(atlas,", "tileFetch(")
        frag = frag.replace("uniform sampler2DArray atlas;", ATLAS)
        frag = frag.replace("uniform vec3 eye;", "\n#define eye ModelOffset\n")
        frag = frag.replace("uniform int cut;", "const int cut=0;")
        frag = frag.replace("uniform vec3 size;", "const vec3 size=vec3(112.,0.,128.);")
        frag = frag.replace("uniform vec3 sunDir;", "const vec3 sunDir=vec3(-.49386328,.78390997,-.37627679);")
        (path / (name + ".fsh")).write_text(frag, encoding="utf-8")
