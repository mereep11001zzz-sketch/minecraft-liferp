"""Check LifeRP's order, scope index and phase ranges against each other."""
from collections import Counter
from pathlib import Path
import re

from check_element_phases import check_element_phases
from export_phase_register import export as export_phase_register


DOCS = Path(__file__).resolve().parent.parent / "docs"


def read(name):
    return (DOCS / name).read_text(encoding="utf-8")


def check():
    order = read("development-order.md")
    index = read("liferp-design.md")
    plan = read("plan.md")
    seen = set()
    units = {}
    ranges = {}
    edges = 0
    phase = None
    for line in order.splitlines():
        if line.startswith("## P"):
            phase = line.split()[1]
            if phase in ranges:
                raise ValueError(f"Repeated phase {phase}")
            ranges[phase] = []
        if not re.match(r"^\| \d{3} ·", line):
            continue
        seq, unit, direct = re.match(
            r'^\| (\d{3}) · <a id="[^"]+"></a>\*\*([\d.]+)\*\* \| [^·]+ · ([^|]+) \|',
            line,
        ).groups()
        if phase is None or int(seq) != len(units) + 1 or unit in seen:
            raise ValueError(f"Phase, sequence or ID conflict at {seq}: {unit}")
        if f'id="u{unit.replace(".", "-")}"' not in line:
            raise ValueError(f"Missing anchor for {unit}")
        required = re.findall(r"\[([\d.]+)\]", direct)
        first = not units
        if first and (unit != "09.1" or phase != "P0" or required):
            raise ValueError("The first specification must be terrain, with no prerequisite")
        if (not first and not required) or set(required) - seen or len(set(required)) != len(required):
            raise ValueError(f"Missing, repeated or later prerequisite of {unit}: {required}")
        seen.add(unit)
        units[unit] = phase
        edges += len(required)
        ranges[phase].append(int(seq))

    indexed = re.findall(r"^- \[([\d.]+) [^\]]+\]\(development-order.md#u([\d-]+)\)", index, re.M)
    if Counter(key for key, _ in indexed) != Counter(units.keys()):
        raise ValueError("Items differ between the order and the type index")
    if any(key.replace(".", "-") != anchor for key, anchor in indexed):
        raise ValueError("An index entry links to the wrong item")
    expected = [(phase, values[0], values[-1]) for phase, values in ranges.items()]
    shown = [(p, int(a), int(b)) for p, a, b in re.findall(
        r"^\| \[(P\d+)　[^\]]+\]\(development-order.md#p\d+\)（(\d+)–(\d+)）", plan, re.M)]
    if expected != shown:
        raise ValueError("The overview's phase ranges differ from the development order")
    print(f"{len(units)} items, {len(ranges)} phases, {edges} dependencies verified")


if __name__ == "__main__":
    check()
    check_element_phases()
    export_phase_register(check=True)
