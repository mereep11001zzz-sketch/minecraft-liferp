"""Regenerate docs/elements/by-phase.md from the development order and element catalogue."""
from collections import defaultdict
import re

from export_elements import DOCS, ROW, SPEC, read_phases


def collect_elements(phase_by_spec):
    index = (DOCS / "README.md").read_text(encoding="utf-8")
    pages = re.findall(r'^\| \[[^\]]+\]\(([a-z-]+\.md)\)（(\d+)）', index, re.M)
    if not pages or len({page for page, _ in pages}) != len(pages):
        raise ValueError("Expected a unique list of element pages")

    elements = defaultdict(list)
    names, anchors = set(), set()
    for page, expected_count in pages:
        count = 0
        for line in (DOCS / page).read_text(encoding="utf-8").splitlines():
            if not line.startswith("| <a "):
                continue
            row = ROW.fullmatch(line)
            anchor = re.match(r'^\| <a id="(e-[\w-]+)">', line)
            if not row or not anchor:
                raise ValueError(f"Malformed element in {page}: {line}")
            name, _, cell = row.groups()
            if name in names or anchor[1] in anchors:
                raise ValueError(f"Repeated element name or anchor in {page}: {name}")
            names.add(name)
            anchors.add(anchor[1])

            primary, _, related = cell.partition(" ／ ")
            references = [primary] + (related.split("・") if related else [])
            for reference in references:
                link = SPEC.fullmatch(reference)
                if not link or link[1] not in phase_by_spec:
                    raise ValueError(f"Invalid specification for {name}: {reference}")
                if link[1] == "00":
                    target = "bootstrap.md"
                else:
                    target = "development-order.md#u" + link[1].replace(".", "-")
                if link[2] != target:
                    raise ValueError(f"Mismatched specification link for {name}: {reference}")
            owner = SPEC.fullmatch(primary)[1]
            elements[owner].append(f"[{name}]({page}#{anchor[1]})")
            count += 1
        if count != int(expected_count):
            raise ValueError(f"{page} contains {count} entries; index lists {expected_count}")
    return elements


def render():
    order = (DOCS.parent / "development-order.md").read_text(encoding="utf-8")
    bootstrap = (DOCS.parent / "bootstrap.md").read_text(encoding="utf-8")
    phase_by_spec = read_phases()
    elements = collect_elements(phase_by_spec)
    bootstrap_title = bootstrap.splitlines()[0].removeprefix("# 00　")
    phases = {}
    for anchor, phase, title in re.findall(r'<a id="(p\d+)"></a>\n## (P\d+)　(.+)', order):
        if anchor != phase.lower():
            raise ValueError(f"Incorrect phase anchor for {phase}")
        phases[phase] = ("phase-" + phase[1:], title)

    units = {"00": ("../bootstrap.md", bootstrap_title)}
    for anchor, spec, title in re.findall(
        r'^\| \d+ · <a id="(u[\d-]+)"></a>\*\*([\d.]+)\*\* \| [^|]+ \| \*\*(.+?)\*\*',
        order, re.M,
    ):
        if spec in units or anchor != "u" + spec.replace(".", "-"):
            raise ValueError(f"Repeated ID or incorrect anchor for {spec}")
        units[spec] = (f"../development-order.md#{anchor}", title)
    if units.keys() != phase_by_spec.keys() or set(phase_by_spec.values()) != phases.keys():
        raise ValueError("Unresolved phase or specification in development order")

    count = sum(len(items) for items in elements.values())
    head = [
        "# 制作要素の主担当索引", "",
        "[フェーズ別の開発台帳](../phase-register/README.md) · [要素の種類から探す](README.md) · [発注順と直接前提](../development-order.md)", "",
        f"{count}要素を、各要素を受け持つ親仕様の発注順に並べた。たとえば海岸の潮位は自然環境09.1に属するのでP0欄に載る。実際にどのフェーズで扱うか、どの場面で試すかは開発台帳で確認する。各要素名からは確認方法・組み合わせる仕様・追加設計案を引ける。",
        "",
    ]
    body = []
    for phase, (anchor, title) in phases.items():
        specs = [spec for spec, owner_phase in phase_by_spec.items() if owner_phase == phase]
        if "00" in specs:
            specs.remove("00")
            specs.append("00")
        phase_count = sum(len(elements[spec]) for spec in specs)
        head.append(f"- [{phase}　{title}](#{anchor})（{phase_count}要素）")
        body.extend(["", f'<a id="{anchor}"></a>', f"## {phase}　{title}", ""])
        for spec in specs:
            target, unit_title = units[spec]
            links = "、".join(elements[spec]) or "個別の制作要素は未登録"
            stage_page = spec.split(".")[0]
            stages = f"../element-phases/{stage_page}.md#unit-{spec.replace('.', '-')}"
            label = "P0の内部確認" if spec == "00" else "実装する順番"
            if spec == "00":
                body.append('<a id="phase-00"></a>')
            body.append(f"- **[{spec}　{unit_title}]({target})** · [{label}]({stages})　{links}")
    return "\n".join(head + body) + "\n"


if __name__ == "__main__":
    (DOCS / "by-phase.md").write_text(render(), encoding="utf-8")
