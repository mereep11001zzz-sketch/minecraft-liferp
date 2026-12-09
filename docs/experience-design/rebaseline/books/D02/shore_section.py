"""Draw the same eight sole samples at two review water levels."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[2] / "owner-reviews/supplement/d02-landing/footsteps.csv"
with DATA.open() as source:
    steps = list(csv.DictReader(source))
assert len(steps) == 8

def label(x, y, string, color="#1a3538", size=14, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{string}</text>'

parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 415" font-family="Noto Sans CJK JP,sans-serif"><rect width="880" height="415" fill="#fbfbf6"/>']
for index, level in enumerate((0, 0.05)):
    x0 = 35 + index * 435
    y = lambda height: 109 + (.16 - height) * 392
    parts.append(label(x0, 32, "A　水位 ±0 mm" if index == 0 else "B　水位 ＋50 mm", size=20))
    base = y(level)
    parts.append(f'<rect x="{x0+25}" y="{base:.1f}" width="360" height="{y(-.3)-base:.1f}" fill="#d3e8e9"/>')
    for tick in (.1, 0, -.1, -.2):
        yt = y(tick)
        parts.append(f'<path d="M{x0+25} {yt:.1f}h360" fill="none" stroke="#b7c4be" stroke-width="1"/>')
        parts.append(label(x0+19, yt+5, str(round(tick*1000)), size=12, anchor="end"))
    parts.append(f'<path d="M{x0+25} {base:.1f}h360" stroke="#177885" stroke-width="2"/>')
    for step in steps:
        i = int(step["order"])
        x = x0 + 42 + (i-1)*46
        low = float(step["lowest_sample_y_m"])
        high = float(step["highest_sample_y_m"])
        center = float(step["centre_y_m"])
        dry = low > level
        ink = "#9a501c" if dry else "#216377"
        parts.append(f'<line x1="{x}" x2="{x}" y1="{y(high):.2f}" y2="{y(low):.2f}" stroke="{ink}" stroke-width="8"/>')
        parts.append(f'<circle cx="{x}" cy="{y(center):.2f}" r="3" fill="#16272d"/>')
        parts.append(label(x,310, str(i),size=14,anchor="middle"))
        parts.append(label(x,334,"水上" if dry else "水中",color=ink,size=12,anchor="middle"))
    parts.append(label(x0+20,74,'地盤高 mm（帯＝靴底45点の最低–最高）',size=14))
    parts.append(label(x0+18,385,'歩順　右・左の交互。横軸は距離を表さない。',size=14))
parts.append('</svg>')
(HERE/'shore-section.svg').write_text('\n'.join(parts)+'\n')
