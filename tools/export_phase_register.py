"""Build the chronological LifeRP schedule from the approved structure and element catalogue."""
import argparse
import csv
from collections import Counter, defaultdict
import re

from check_element_phases import DIRECTORY, LINK, STEP
from export_elements import read_phases

DOCS = DIRECTORY.parent
OUT = DOCS / "phase-register"
PLAN_ROW = re.compile(r"^\| \[(P\d+)　([^\]]+)\]\([^)]+\)(?:（[\d–]+）)? \| ([^|]+) \| ([^|]+) \|$")
# Ownership stays in technical specification 00; execution belongs to these two terrain steps.
TERRAIN_CHECKS = {"00-01": "09.1-01", "00-02": "09.1-07"}
ADDON_GUIDES = {
    "Robot RP": "一機を立たせ、一品をつかんで置く。操縦を交代しても同じ機体と品物が残るところを確かめる。",
    "SF RP": "一つの港で一隻に乗降する。旅客と一荷の所在を保存・再開してから船内生活へ進む。",
    "Fantasy RP": "一つの地域で作用の発生条件と限界を決める。一種の植物か一個体で、域を越えて戻った際の変化を試す。",
    "共通・複合": "組み合わせる機能と担当を決めた回に一場面を選ぶ。宇宙作業機なら、船体に固定して作業し、機体と工具を回収する。",
}


def table_rows(name):
    with (OUT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def filename(phase):
    return "addons.md" if phase == "ADD" else phase.lower() + ".md"


def spec_link(spec):
    target = "../bootstrap.md" if spec == "00" else "../development-order.md#u" + spec.replace(".", "-")
    return f"[{spec}]({target})"


def read_register():
    phases = {}
    for line in (DOCS / "plan.md").read_text().splitlines():
        if match := PLAN_ROW.fullmatch(line):
            phase, name, acceptance, handoff = match.groups()
            phases[phase] = dict(name=name, acceptance=acceptance, handoff=handoff, steps=[], sources=[])
    phases["ADD"] = dict(name="任意の追加Mod", acceptance="選んだ追加Modで最初の一場面を通し、保存・再開できる。",
                         handoff="対応するLifeRP版、追加Modの版、選んだ機能の実機記録。", steps=[], sources=[])
    owners = read_phases()
    if list(phases) != list(dict.fromkeys(owners.values())) + ["ADD"]:
        raise ValueError("Phase overview and development order disagree")

    by_spec = defaultdict(list)
    steps = {}
    for path in sorted(DIRECTORY.glob("[0-9][0-9].md")):
        for line in path.read_text().splitlines():
            if match := STEP.fullmatch(line):
                _, spec, part, title, mode, criterion, cell = match.groups()
                uid = f"{spec}-{part}"
                if uid in steps:
                    raise ValueError(f"Repeated step {uid}")
                steps[uid] = dict(uid=uid, spec=spec, title=title, mode=mode, criterion=criterion,
                                  element_md=cell, elements=LINK.findall(cell), reason="")
                by_spec[spec].append(uid)
    if set(by_spec) != set(owners):
        raise ValueError("Missing or extra specifications in step tables")
    if set(by_spec.pop("00")) != set(TERRAIN_CHECKS):
        raise ValueError("Assign each technical check to a terrain step")
    for check, uid in TERRAIN_CHECKS.items():
        technical = steps.pop(check)
        terrain = steps[uid]
        terrain["elements"].extend(technical["elements"])
        terrain["element_md"] = "、".join(f"[{name}](../elements/{target})" for name, target in terrain["elements"])
    order = [uid for spec in owners if spec != "00" for uid in by_spec[spec]]
    rank = {uid: i for i, uid in enumerate(order)}
    insertions = defaultdict(list)
    moved = set()
    for row in table_rows("timing.tsv"):
        uid, anchor, side = row["step"], row["anchor"], row["position"]
        if uid in moved or steps[uid]["mode"] != "条件付き" or rank[uid] >= rank[anchor]:
            raise ValueError(f"Invalid conditional placement for {uid}")
        if side not in {"before", "after"} or not row["reason"].strip():
            raise ValueError(f"Missing position or reason for {uid}")
        steps[uid]["reason"] = row["reason"]
        insertions[anchor, side].append(uid)
        moved.add(uid)
    if any(anchor in moved for anchor, _ in insertions):
        raise ValueError("An insertion uses a moving anchor")
    number = 0
    for anchor in order:
        if anchor in moved:
            continue
        phase = owners[steps[anchor]["spec"]]
        for uid in [*insertions[anchor, "before"], anchor, *insertions[anchor, "after"]]:
            number += 1
            steps[uid]["no"] = number
            phases[phase]["steps"].append(steps[uid])
    if number != len(steps):
        raise ValueError("Incomplete implementation schedule")

    records = table_rows("source-map.tsv")
    mapping = {r["source_id"]: (r["review_spec"], r["addon_group"]) for r in records}
    if len(records) != len(mapping):
        raise ValueError("Repeated source ID in source-map.tsv")
    source = (DOCS / "liferp-design.md").read_text().splitlines()
    start = source.index("## 要素から担当を引く") + 1
    end = source.index("## 照合した設計資料", start)
    for line_number, line in enumerate(source[start:end], start=start + 1):
        if not line.startswith("| ") or line.startswith("| 元ID "):
            continue
        key, title, owner, note = (value.strip() for value in line.strip("|").split("|"))
        spec, group = mapping.pop(key)
        if owner == "追加":
            if group not in ADDON_GUIDES or (spec != "-" and spec not in owners):
                raise ValueError(f"Invalid add-on classification for {key}")
            phase = "ADD"
        else:
            if group != "-":
                raise ValueError(f"Unexpected add-on assignment for {key}")
            phase = owners[spec]
        phases[phase]["sources"].append(dict(key=key, title=title, owner=owner, note=note, spec=spec,
                                              line=line_number, group=group))
    if mapping:
        raise ValueError(f"Source mapping contains unknown IDs: {list(mapping)}")
    return phases


def counts(data):
    return (Counter(s["mode"] for s in data["steps"]), sum(len(s["elements"]) for s in data["steps"]))


def source_table(rows):
    lines = ["| 元ID・原文 | 設計記録 | 照合する本体仕様 |", "|---|---|---|"]
    for r in rows:
        key, title, spec = r["key"], r["title"], r["spec"]
        if r["note"]:
            title += "　" + r["note"]
        if key == "CORE-033":
            title += "　現行順はP0の流域09.1、P1の素体01.0、上着01.1。"
        target = f"../liferp-design.md?plain=1#L{r['line']}"
        lines.append(f"| [{key}]({target}) | {title} | {spec_link(spec) if spec != '-' else '追加側で設計'} |")
    return lines


def overview(phases):
    all_steps = [s for data in phases.values() for s in data["steps"]]
    modes = Counter(s["mode"] for s in all_steps)
    n = sum(len(s["elements"]) for s in all_steps)
    source_count = sum(len(data["sources"]) for data in phases.values())
    addons = len(phases["ADD"]["sources"])
    lines = ["# LifeRP　全要素のフェーズ別開発順", "",
             "最初のゲーム内容は一つの自然な流域。その地形を初めて歩くときに起動を、雨の途中で流域に戻るときに保存・再開を開発側で確認する。次に、同じ土地で一人の身体と一着の上着を仕上げる。"
             "各リンクを開くと、そのフェーズで作る全工程、対象の要素名、実機の合格条件、照合する元の設計記録を順に読める。", "",
             f"**{n}の制作要素を{len(all_steps)}工程に配置。** 基本{modes['基本']}工程、条件付き{modes['条件付き']}工程。"
             f"元の設計記録は{source_count}件で、本体が主担当の{source_count-addons}件と追加Modが主担当の{addons}件を主担当の表に一度ずつ掲載した。両者が分担する記録は関係するフェーズからも参照できる。"
             "元記録は設計の出典。一つの記録が複数の遊びに関わる場合は、最初に詳しく照合する代表仕様を記した。", "",
             "| フェーズを開く | 工程の通番 | 基本 | 条件付き | 制作要素 | 元記録 |", "|---|---:|---:|---:|---:|---:|"]
    for key, data in phases.items():
        modes, elements = counts(data)
        steps = data["steps"]
        span = f"{steps[0]['no']:03}–{steps[-1]['no']:03}" if steps else "個別に選択"
        lines.append(f"| [{key}　{data['name']}]({filename(key)}) | {span} | {modes['基本'] or '—'} | "
                     f"{modes['条件付き'] or '—'} | {elements or '—'} | {len(data['sources'])} |")
    lines.extend(["", "## Codexに渡す一件", "",
                  "この表は実際に着手する順番を示す。[主担当別の索引](../elements/by-phase.md)は仕様を管理する分野で引ける。P0の7工程には自然環境8要素と、同じ試験で使う技術確認2要素が含まれる。自然環境の残りは街路・栽培・航路・給水など対応する遊びで扱う。", "",
                  "1. 現在のフェーズを開き、上から一行を選ぶ。通番はこの計画での順番、枝番号は仕様・受入記録に残す固定ID。条件付きの行は、その地形・設備・遊びを今回採用した場合に開く。",
                  "2. 枝番号から担当仕様を開き、プレイヤーの操作、見比べる現物と条件、失敗・取消・再開の結果を決める。モデル・テクスチャはMinecraftのスタイルガイドに沿って通常の距離と同じ光でバニラ素材の隣に置く。動作は接触する瞬間と元に戻るまでを見る。",
                  "3. 設計と見本を採用した一行をCodexが実装する。同じ場面で今回の変化と直前の合格例を確かめ、ビルド・セーブ・比較記録を残す。けーくんがその版を遊んで採用したら次へ進む。",
                  "4. フェーズの基本工程がそろったら、出口にある一連の遊びを通す。物理・外気・所有・感情の状態は担当仕様が更新し、後の場面は同じ値と現物を使う。通信停止中の伝言など、選んだ試験に必要な機能は、その試験の前に採用する。",
                  "", "物理は最初の流域の水、持った物と棚、荷物で止まる戸、自作椅子の支持、車と積荷の順に実物で確かめる。"
                  "品質は毎回の造形・操作の合格に加え、素材のでき、部品の摩耗、旧型との適合をそれぞれ追う。"
                  "各行は開発計画。実装やプレイ採用は対応するビルドの記録で確認する。",
                  "", "[設計と採用の手順](../workflow.md) · [Minecraftスタイルの比較見本](../specs/01.1-character-jacket.md) · [固定仕様と直接前提](../development-order.md) · [要素名・分野から探す](../elements/README.md)",
                  "", "## 表を更新するとき", "",
                  "要素名と受入条件は[分野別の工程](../element-phases/README.md)、条件付き工程を後で使う位置は[timing.tsv](timing.tsv)、原本の代表仕様と追加Modの担当案は[source-map.tsv](source-map.tsv)で更新する。"
                  "リポジトリ直下で `python tools/export_phase_register.py` を実行してから `python tools/check_plan.py` で確認する。"])
    return lines


def phase_page(key, data, phases):
    keys = list(phases)
    i = keys.index(key)
    nav = ["[全フェーズ](README.md)"]
    if i:
        nav.append(f"[前の段階 {keys[i-1]}]({filename(keys[i-1])})")
    if i < keys.index("P10"):
        nav.append(f"[次の段階 {keys[i+1]}]({filename(keys[i+1])})")
    steps = data["steps"]
    modes, elements = counts(data)
    lines = [f"# {key}　{data['name']}", "", " · ".join(nav), "",
             f"**実機で採用する場面**　{data['acceptance']}", "", f"**次に渡すもの**　{data['handoff']}", "",
             f"## 開発順　基本{modes['基本']}・条件付き{modes['条件付き']}／制作要素{elements}", "",
             "上から一行ずつ、設計・見本採用・実装・実機確認・プレイ採用へ進む。条件付きの行は、記載の使い道を選んだ場合に試す。枝番号は担当仕様、要素名は見比べる現物にリンクする。", "",
             "| 順・工程 | 今回作る要素 | 実機での合格条件 |", "|---|---|---|"]
    for s in steps:
        uid = s["uid"]
        path = "../element-phases/" + s["spec"].split(".")[0] + ".md#step-" + uid.replace(".", "-")
        cell = s["element_md"] if s["elements"] else "組み合わせた状態・操作の確認"
        reason = "　**この位置で見る理由**　" + s["reason"] if s["reason"] else ""
        lines.append(f"| {s['no']:03} · [{uid}]({path})　**{s['title']}**（{s['mode']}） | {cell} | {s['criterion']}{reason} |")
    lines += ["", f"## この段階で照合する元の設計記録　{len(data['sources'])}件", "",
              "元IDは原文の行、右列はこの段階で最初に照合する仕様を開く。各記録の細部は該当する工程の詳細設計で採否を決める。", "",
              *source_table(data["sources"])]
    specs = {s["spec"] for s in steps if s["mode"] == "基本"}
    mixed = [r for r in phases["ADD"]["sources"] if r["spec"] in specs]
    if mixed:
        lines += ["", "## 追加Modと共有する本体の部分", "",
                  "次の追加Mod主担当の記録には、この段階で扱う本体側の範囲もある。件数は[追加Modの表](addons.md)に含めた。", "",
                  *[f"- [{r['key']}](../liferp-design.md?plain=1#L{r['line']})　{r['note']}　{spec_link(r['spec'])}" for r in mixed]]
    return lines


def addon_page(phases):
    data = phases["ADD"]
    lines = ["# ADD　任意の追加Mod", "", "[全フェーズ](README.md) · [LifeRP単体の配布条件](p10.md)", "",
             "LifeRPだけで起動・保存し、単体で暮らせることをP0からP10まで通す。Robot RP・SF RP・Fantasy RPは遊びたいものだけを追加する。"
             "各追加Modの設計では使う本体機能と対応版を確定し、配布時に18.4の接続条件と合わせる。"
             "各グループの最初の場面は開発順の案。共通・複合の項目は扱う追加Modを選び、組み合わせが必要な場面で併用して試す。", "",
             f"**追加Mod主担当の元記録は{len(data['sources'])}件。** 本体側を共有する項目には、原文の分担と本体の代表仕様を示す。"]
    for group, guide in ADDON_GUIDES.items():
        rows = [r for r in data["sources"] if r["group"] == group]
        lines += ["", f"## {group}　{len(rows)}件", "", guide, "", *source_table(rows)]
    shared = [(phase, r) for phase, d in phases.items() if phase != "ADD" for r in d["sources"] if "追加側" in r["note"]]
    lines += ["", "## 本体が主担当で追加Modにも関わる記録", "",
              "現代の船、動物、地域などは本体で先に扱う。以下は本体の各フェーズに計上済みで、追加側の担当範囲を確認するための参照。", "",
              *[f"- [{phase}・{r['key']}]({filename(phase)})　{r['note']}" for phase, r in shared]]
    return lines


def export(check=False):
    phases = read_register()
    pages = {
        "README.md": overview(phases),
        "addons.md": addon_page(phases),
        "00.md": ["# 起動・保存を確認する場面", "",
                  "最初の制作フェーズは[P0・自然環境](p0.md)。高台から川岸まで歩く工程で起動を、"
                  "同じ流域に戻って雨の観測を再開する工程で保存を確認する。", "",
                  "[フェーズ別の開発順](README.md) · [開発側の確認手順](../bootstrap.md)"],
    }
    pages.update({filename(k): phase_page(k, data, phases) for k, data in phases.items() if k != "ADD"})
    for name, lines in pages.items():
        path = OUT / name
        content = "\n".join(lines) + "\n"
        if check:
            if not path.is_file() or path.read_text() != content:
                raise ValueError(f"Outdated {path}; run tools/export_phase_register.py")
        else:
            path.write_text(content)
    print(f"{len(pages)} phase register files {'verified' if check else 'generated'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the committed pages without rewriting them.")
    export(parser.parse_args().check)
