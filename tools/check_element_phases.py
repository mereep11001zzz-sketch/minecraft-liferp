"""Verify that each element is assigned to one implementation step of its owning specification."""
from collections import Counter
import re

from export_elements import DOCS, read_phases
from export_phase_elements import collect_elements

DIRECTORY = DOCS.parent / "element-phases"
OWNER = re.compile(r'^<a id="unit-([\d-]+)"></a>$')
STEP = re.compile(r'^\| <a id="step-([\d-]+)"></a>\*\*([\d.]+)-(\d+)　([^*|]+)\*\*（(基本|条件付き|内部確認)） \| ([^|]+) \| ([^|]+) \|$')
LINK = re.compile(r'\[([^\]]+)\]\(\.\./elements/([\w-]+\.md#e-[\w-]+)\)')

def check_element_phases():
    expected = collect_elements(read_phases())
    seen_owners = set()
    seen_steps = set()
    assigned = Counter()
    counts = Counter()
    owners_with_steps = set()
    for file in sorted(DIRECTORY.glob("[0-9][0-9].md")):
        owner = None
        for line in file.read_text(encoding="utf-8").splitlines():
            if match := OWNER.fullmatch(line):
                owner = match[1].replace("-", ".")
                if owner in seen_owners or owner.split(".")[0] != file.stem:
                    raise ValueError(f"Unexpected specification in {file.name}: {owner}")
                seen_owners.add(owner)
                last_number = 0
            if not line.startswith('| <a id="step-'):
                continue
            match = STEP.fullmatch(line)
            if not match:
                raise ValueError(f"Malformed implementation step in {file.name}: {line}")
            anchor, spec, number, _, mode, criterion, cell = match.groups()
            if spec != owner or anchor != f"{spec.replace('.', '-')}-{number}" or anchor in seen_steps:
                raise ValueError(f"Step ID or specification mismatch: {anchor}")
            if int(number) <= last_number:
                raise ValueError(f"Step out of order: {anchor}")
            last_number = int(number)
            seen_steps.add(anchor)
            if (mode == "内部確認") != (spec == "00"):
                raise ValueError(f"Misclassified internal check: {anchor}")
            counts[mode] += 1
            owners_with_steps.add(spec)
            if not criterion.strip():
                raise ValueError(f"Missing acceptance condition: {anchor}")
            elements = LINK.findall(cell)
            if not elements and cell != "仕様の操作・統合確認":
                raise ValueError(f"Missing elements or integration check: {anchor}")
            for name, target in elements:
                assigned[(owner, f"[{name}]({target})")] += 1
    reference = Counter((owner, link) for owner, links in expected.items() for link in links)
    if seen_owners != set(read_phases()) or owners_with_steps != seen_owners or reference != assigned:
        raise ValueError(f"Assignments differ: missing {reference - assigned}, extra {assigned - reference}")
    index = (DIRECTORY / "README.md").read_text(encoding="utf-8")
    for expected_text in [f"全{sum(assigned.values())}要素", f"基本{counts['基本']}段階", f"条件付き{counts['条件付き']}段階"]:
        if expected_text not in index:
            raise ValueError(f"Update element-phases/README.md to include {expected_text}")
    print(f"{counts['基本'] + counts['条件付き']} implementation steps, {counts['内部確認']} embedded checks; "
          f"{sum(assigned.values())} elements verified")

if __name__ == "__main__":
    check_element_phases()
