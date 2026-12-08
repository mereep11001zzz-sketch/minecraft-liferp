"""Check texture preparation and binding in the shipped BasinRenderer bytecode."""

import argparse
import re
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jar")
    parser.add_argument("--javap", default="javap")
    args = parser.parse_args()
    listing = subprocess.check_output(
        [args.javap, "-c", "-p", "-classpath", args.jar, "dev.liferp.client.BasinRenderer"],
        text=True,
    )
    method = re.search(r"^  private static void render\(.*?(?=^\s*$)", listing, re.M | re.S)
    if not method or method[0].count("CommandEncoder.createRenderPass:") != 1:
        raise SystemExit("FAIL: expected a single render pass in BasinRenderer.render")
    before, after = method[0].split("CommandEncoder.createRenderPass:")
    for resource in ("SHEET", "FINISH"):
        resolve = rf"Field {resource}:.*\n[^\n]*TextureManager\.getTexture:.*\n[^\n]*AbstractTexture\.getTextureView:"
        if not re.search(resolve, before):
            raise SystemExit(f"FAIL: {resource} texture view is not resolved before the pass")
    for operation in ("getTexture:", "getTextureView:", "getDepthTextureView:", "getClampToEdge:"):
        if operation in after:
            raise SystemExit(f"FAIL: unexpected resource lookup after opening the pass: {operation}")
    bindings = re.findall(
        r"// String (\w+)\n(?:[^\n]*\baload(?:_\d|\s+\d+)[^\n]*\n){2}[^\n]*RenderPass\.bindTexture:",
        after.split("RenderPass.draw:", 1)[0],
    )
    if bindings != ["Sheet", "Finish", "shadows"] or "RenderPass.draw:" not in after:
        raise SystemExit("FAIL: expected prepared Sheet, Finish and shadows bindings before draw")
    print("PASS: texture views and sampler prepared before pass; Sheet, Finish and shadows bound before draw")


if __name__ == "__main__":
    main()
