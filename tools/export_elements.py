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


def read_phases():
    phase_by_spec = {"00": "準備00"}
    for line in (DOCS.parent / "development-order.md").read_text(encoding="utf-8").splitlines():
        if match := re.match(r"^## (P\d+)　", line):
            phase = match[1]
        elif match := re.search(r'<a id="u[\d-]+"></a>\*\*([\d.]+)\*\*', line):
            phase_by_spec[match[1]] = phase
    return phase_by_spec


def render_page(path, title, phases):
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
            specs = SPEC.findall(cell)
            if not specs:
                raise ValueError(f"Missing owner for {name}")
            links = [f'<a href="{UPSTREAM}{url}" rel="noreferrer">{key}</a>'
                     for key, url in specs]
            references = "担当 " + phases[specs[0][0]] + " · " + links[0]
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


def render_sources():
    """Keep the original requirements independently searchable alongside the elements."""
    source_url = UPSTREAM + "liferp-design.md"
    lines = (DOCS.parent / "liferp-design.md").read_text(encoding="utf-8").splitlines()
    start = lines.index("## 要素から担当を引く") + 1
    end = lines.index("## 照合した設計資料", start)
    groups = {"life": {}, "addons": {}}
    heading = None
    ids = set()
    for line_number, line in enumerate(lines[start:end], start=start + 1):
        if line.startswith("### "):
            heading = line[4:]
        if not line.startswith("| ") or line.startswith("| 元ID "):
            continue
        key, title, owner, note = [s.strip() for s in line.strip("|").split("|")]
        if not heading or key in ids:
            raise ValueError(f"Unexpected source row: {key}")
        ids.add(key)
        if owner == "追加":
            shelf = "addons"
            ownership = "任意の追加MODが主担当"
        else:
            shelf = "life"
            ownership = f'<a href="{source_url}#family-{owner}">要素の種類 {owner}</a>'
        source_link = f'<a href="{source_url}?plain=1#L{line_number}">{escape(key)}</a>'
        groups[shelf].setdefault(heading, []).append(
            f'<article class="entry"><strong>{escape(title)}</strong>'
            + (f'<p>{escape(note)}</p>' if note else "")
            + f'<footer>元ID {source_link} · {ownership}</footer></article>'
        )

    options, sections = [], []
    for shelf, heading_groups in groups.items():
        slug = f"source-{shelf}"
        title = "元資料・LifeRP主担当" if shelf == "life" else "元資料・追加MOD主担当"
        options.append(f'<option value="{slug}">{title}</option>')
        parts = [f'<section class="shelf" data-s="{slug}" data-kind="source"><h2>{title}</h2>']
        for heading, records in heading_groups.items():
            parts.extend([f'<div class="group"><h3>{escape(heading)}</h3>', *records, "</div>"])
        parts.append("</section>")
        sections.append("\n".join(parts))
    return options, sections


def export(output):
    index = (DOCS / "README.md").read_text(encoding="utf-8")
    pages = re.findall(r'^\| \[([^\]]+)\]\(([a-z-]+\.md)\)（\d+）', index, re.M)
    options = []
    sections = []
    phases = read_phases()
    for title, filename in pages:
        path = DOCS / filename
        options.append(f'<option value="{path.stem}">{escape(title)}</option>')
        sections.append(render_page(path, title, phases))
    if not pages:
        raise ValueError("The catalogue index contains no pages")
    source_options, source_sections = render_sources()
    options.extend(source_options)
    sections.extend(source_sections)
    template = Path(__file__).with_name("elements-view.html").read_text(encoding="utf-8")
    html = template.replace("{{OPTIONS}}", "\n".join(options)).replace("{{SECTIONS}}", "\n".join(sections))
    output.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    export(parser.parse_args().output)
