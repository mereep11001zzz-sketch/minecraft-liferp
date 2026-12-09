"""Check the published coverage against the pinned pre-rebaseline Git tree."""
import csv
import hashlib
import re
import subprocess
from collections import Counter
from functools import lru_cache
from graphlib import TopologicalSorter
from pathlib import Path
from urllib.parse import unquote

BASE = "5f0ae5c6333bb037b732c5a8e1639aa65bc10656"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DESIGN = "docs/experience-design/"
ELEMENT = r"(?:e-[a-f0-9]{10}|NEW-[A-Z]\d{2})"

@lru_cache(None)
def source(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=ROOT)

def unique(rows, length):
    assert len(rows) == len(set(rows)) == length, (len(rows), len(set(rows)), length)
    return set(rows)

def edge_check(graph, expected, edges):
    assert set(graph) == expected
    assert set().union(*graph.values()) <= expected
    assert set(TopologicalSorter(graph).static_order()) == expected
    assert sum(map(len, graph.values())) == edges

def match_anchors(path, fragment):
    if not fragment:
        return
    if fragment.startswith("page="):
        return
    contents = path.read_text()
    assert f'id="{fragment}"' in contents, (path, fragment)

def main():
    old = source(DESIGN + "old-id-map.md").decode()
    expected = unique(re.findall(rf"^\| \[({ELEMENT})\]", old, re.M), 411)
    original = []
    for name in ("craft", "culture", "daily", "experience", "nature", "person",
                 "runtime", "town", "trade", "vehicles"):
        contents = source("docs/elements/" + name + ".md").decode()
        original.extend(re.findall(r'<a id="(e-[a-f0-9]{10})">', contents))
    assert unique(original, 334) == {i for i in expected if i.startswith("e-")}
    graph = {}
    expected_owners = dict(re.findall(rf"^\| \[({ELEMENT})\].+? \| \[(D\d\d)\]", old, re.M))
    for filename in HERE.glob("d??.md"):
        for line in filename.read_text().splitlines():
            key = re.match(rf"^\| \[({ELEMENT})\]", line)
            if key:
                element = key[1]
                assert element not in graph
                assert expected_owners[element] == filename.stem.upper()
                dependencies = line.strip("|").split("|")[4]
                graph[element] = set(re.findall(rf"\[({ELEMENT})\]", dependencies))
    edge_check(graph, expected, 402)

    parents = (HERE / "parents.md").read_text()
    expected_parents = unique(re.findall(r"^\| \[(\d\d\.\d+)\]", old, re.M), 107)
    seen_parents = re.findall(r'\| <a id="p-[^"]+"></a>\[(\d\d\.\d+)\]', parents)
    assert unique(seen_parents, 107) == expected_parents
    graph = {}
    for line in source(DESIGN + "parent-deps.md").decode().splitlines():
        if line.startswith('| <a id="p-'):
            identifier = re.search(r"\[(\d\d\.\d+)\]", line)[1]
            graph[identifier] = set(re.findall(r"\b\d\d\.\d+\b", line.strip("|").split("|")[1]))
    edge_check(graph, expected_parents, 89)
    assert sum(not parents for parents in graph.values()) == 28
    branches = (HERE / "branches.md").read_text().splitlines()
    rows = [row.strip("|").split("|") for row in branches if row.startswith('| <a id="b-')]
    assert unique([int(row[1]) for row in rows], 272) == set(range(1, 273))
    assert Counter(row[2].strip() for row in rows) == {"基本": 226, "条件付き": 46}
    assert sum("親で統合" in row[4] for row in rows) == 8
    basis = source(DESIGN + "legacy/parents.md").decode()
    branch_map = set(re.findall(r"\[([\d.]+-\d+)・(\d{3})\]", basis))
    actual = {(re.search(r"\[([\d.]+-\d+)\]", row[0])[1], row[1].strip()) for row in rows}
    assert branch_map == actual
    with (HERE / "baseline-pdfs.tsv").open() as stream:
        pdfs = list(csv.reader(stream, delimiter="\t"))[1:]
    unique([row[0] for row in pdfs], 29)
    for phase, path, pages, images, checksum in pdfs:
        assert 0 <= int(images) <= int(pages)
        assert hashlib.sha256(source(DESIGN + path)).hexdigest() == checksum, phase
    for page in HERE.glob("*.md"):
        for url in re.findall(r"\[[^\]]+\]\(([^)]+)\)", page.read_text()):
            if url.startswith("https://"):
                marker = "/blob/" + BASE + "/"
                if marker in url:
                    source(unquote(url.split(marker)[1].partition("#")[0]))
                continue
            relative, _, anchor = url.partition("#")
            destination = (page.parent / unquote(relative)).resolve()
            assert destination.exists(), (page, url)
            match_anchors(destination, anchor)
    print("411要素・402直接前提、107親・89必須前提、272旧枝・基本226／条件付き46。")
    print("要素／親の各前提グラフは非循環。基準旧PDF29ファイルのSHA256と監査表のリンク先が一致。")

if __name__ == "__main__":
    main()
