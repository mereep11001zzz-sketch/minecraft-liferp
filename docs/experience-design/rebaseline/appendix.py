"""Typeset the assigned original acceptance rows into the responsible book."""
import html
import math
import os
import re
from pathlib import Path

from lxml import html as markup


def conditions(directory):
    reg = directory.parents[1] / "coverage" / (directory.name.lower() + ".md")
    if not reg.is_file():
        return []
    result = []
    for line in reg.read_text().splitlines():
        match = re.match(r'^\| \[([^\]]+)\]\(([^)]+)#([^)]+)\) (.+?) \|', line)
        if not match:
            continue
        identifier, path, anchor, name = match.groups()
        source = (reg.parent / path).resolve()
        rows = [row for row in source.read_text().splitlines() if f'id="{anchor}"' in row]
        if len(rows) != 1:
            raise ValueError(f"Expected one source row for {identifier}")
        columns = rows[0].strip().strip('|').split('|')
        results = [part.strip() for part in columns[-3:]]
        label = html.escape(name)
        url = html.escape(os.path.relpath(source, directory) + "#" + anchor)
        result.append((identifier, label, url, results))
    return result


def review_appendix(directory):
    rows = conditions(directory)
    sections = []
    pages = math.ceil(len(rows) / 6)
    for number in range(pages):
        i = number * len(rows) // pages
        end = (number + 1) * len(rows) // pages
        table = []
        for identifier, label, url, results in rows[i:end]:
            values = []
            for field in results:
                field = re.sub(r'\[([^\]]*)\]\([^)]+\)', r'\1', field)
                values.append(html.escape(field.replace('**','').replace(chr(96),'')))
            table.append(f'<tr><th colspan="3"><a href="{url}">{identifier}</a>　{label}</th></tr>'
                         + '<tr>' + ''.join(f'<td>{v}</td>' for v in values) + '</tr>')
        body = ('<section><h1>引き継ぐ要素の判定条件</h1>'
                + f'<p>{directory.name} 主担当　{i+1}–{end} / {len(rows)} 件。'
                + '比較の前に同じ対象・初期状態を用意し、各行の通常・失敗・復帰を照合する。元IDから担当者・前提・出典を開ける。</p>'
                + '<table style="table-layout:fixed"><thead><tr><th>通常</th><th>失敗・取消</th><th>復帰・再入場</th></tr></thead><tbody>'
                + ''.join(table) + '</tbody></table>'
                + '<p class="caption">条件は継承した試験設計。各要素の採用・実機記録は対応する証拠の範囲で読む。</p></section>')
        sections.append(markup.fromstring(body))
    return sections
