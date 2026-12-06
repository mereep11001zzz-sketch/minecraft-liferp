"""Export the element catalogue as one searchable HTML file. No external packages."""
import argparse
from html import escape
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs" / "elements"
UPSTREAM = "https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/main/docs/"
ROW = re.compile(r'^\| <a id="[^"]+"></a>\*\*(.+?)\*\* \| (.*?) \| (.+?) \|$')
SPEC = re.compile(r'\[([\d.]+)\]\(\.\./(bootstrap\.md|development-order\.md#u[\d-]+)\)')


def render_page(path, title):
    result = [f'<section class="shelf" data-s="{escape(path.stem)}"><h2>{escape(title)}</h2>']
    group_open = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            if group_open:
                result.append("</div>")
            result.append(f'<div class="group"><h3>{escape(line[3:])}</h3>')
            group_open = True
        elif line.startswith("| <a "):
            row = ROW.fullmatch(line)
            if not group_open or not row:
                raise ValueError(f"Malformed catalogue row in {path.name}: {line}")
            name, note, cell = row.groups()
            links = [f'<a href="{UPSTREAM}{url}" rel="noreferrer">{key}</a>'
                     for key, url in SPEC.findall(cell)]
            if not links:
                raise ValueError(f"Missing owner for {name}")
            references = "担当 " + links[0]
            if len(links) > 1:
                references += "　組み合わせ " + " ".join(links[1:])
            result.append(
                f'<article class="entry"><strong>{escape(name)}</strong>'
                f'<p>{escape(note)}</p><footer>{references}</footer></article>'
            )
    if group_open:
        result.append("</div>")
    result.append("</section>")
    return "\n".join(result)


def export(output):
    index = (DOCS / "README.md").read_text(encoding="utf-8")
    pages = re.findall(r'^\| \[([^\]]+)\]\(([a-z-]+\.md)\)（\d+）', index, re.M)
    options = []
    sections = []
    for title, filename in pages:
        path = DOCS / filename
        options.append(f'<option value="{path.stem}">{escape(title)}</option>')
        sections.append(render_page(path, title))
    if not pages:
        raise ValueError("The catalogue index contains no pages")
    template = Path(__file__).with_name("elements-view.html").read_text(encoding="utf-8")
    html = template.replace("{{OPTIONS}}", "\n".join(options)).replace("{{SECTIONS}}", "\n".join(sections))
    output.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    export(parser.parse_args().output)
