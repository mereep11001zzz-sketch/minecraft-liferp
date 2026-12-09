"""Render the two-second D13 and D16 design studies. Requires Pillow and Noto Sans CJK JP."""
from pathlib import Path
from math import pi, sin

from PIL import Image, ImageDraw, ImageFont

BOOKS = Path(__file__).resolve().parent.parent / "books"
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONTS = {size: ImageFont.truetype(FONT, size, index=0) for size in (14, 15, 16, 18, 20)}
INK = "#183c39"


def caption(draw, xy, content, size=16):
    draw.text(xy, content, font=FONTS[size], fill=INK)


def ball_frame(draw, seconds):
    caption(draw, (15, 7), "球の後端と線　　同じ速度・同じ視点", 20)
    edge = 372
    pixels_per_metre = 340
    radius = 0.11 * pixels_per_metre
    for label, y, end_position in (("A　線上", 92, 0.05), ("B　全体通過", 197, 0.15)):
        centre = min(-0.22 + 0.28 * seconds, end_position)
        x = round(edge + centre * pixels_per_metre)
        draw.rectangle((139, y - 42, 607, y + 42), fill="#deebe0")
        draw.rectangle((edge - 7, y - 42, edge, y + 42), fill="#bf965f")
        draw.line((edge, y - 42, edge, y + 42), fill=INK)
        draw.ellipse((x - radius, y - radius, x + radius, y + radius),
                     fill="#c29869", outline="#665541", width=2)
        draw.line((x - radius, y - 11, x - radius, y + 11), fill="#984421", width=3)
        caption(draw, (15, y - 27), label)
        caption(draw, (472, y - 16), "1点・受理済" if centre > 0.11 else "継続")
    caption(draw, (16, 248), f"設計用　t = {seconds:.2f} s　　基準は帯の右端。音声なし。", 15)


def ladle_frame(draw, seconds):
    caption(draw, (15, 5), "お玉の受面と皿　　同じ軌道・受皿の空きだけを変える", 18)
    fraction = max(0.0, min(1.0, (seconds - 0.45) / 0.85))
    x = 196 + (410 - 196) * fraction
    for space_available, y in ((True, 90), (False, 190)):
        height = y - 20 - 13 * sin(pi * fraction)
        amount_in_ladle = 60 if seconds >= 0.40 and (seconds < 1.35 or not space_available) else 0
        added_to_plate = 60 if space_available and seconds >= 1.35 else 0
        amount_in_pot = 960 if seconds < 0.40 else 900

        draw.rectangle((151, y - 10, 234, y + 25), fill="#546967")
        draw.rectangle((155, y - 15, 230, y - 5), fill="#b79b67")
        draw.line((x, height - 3, x + 22, height - 27), fill="#825f3c", width=5)
        draw.pieslice((x - 13, height - 12, x + 13, height + 6), 0, 180, fill="#4e6663")
        if amount_in_ladle:
            draw.ellipse((x - 4, height - 5, x + 4, height + 3), fill="#dfae59")
        draw.polygon([(378, y), (442, y), (433, y + 20), (389, y + 20)], fill="#688b82")
        if added_to_plate or not space_available:
            draw.rectangle((383, y, 437, y + 4), fill="#b49364")
        caption(draw, (15, y - 16), "A　空き" if space_available else "B　満杯")
        caption(draw, (469, y - 21), f"鍋　{amount_in_pot} g", 14)
        caption(draw, (469, y), f"お玉 {amount_in_ladle} ／ 皿 +{added_to_plate}", 14)
    caption(draw, (15, 249), f"設計用　t = {seconds:.2f} s　　皿は移送した分だけ表示。音声なし。", 15)


def write_movie(phase, render):
    frames = []
    for number in range(40):
        frame = Image.new("RGB", (640, 288), "#f6f5ee")
        render(ImageDraw.Draw(frame), number / 20)
        frames.append(frame)
    frames[0].save(BOOKS / phase / "motion.gif", save_all=True, append_images=frames[1:],
                   duration=50, loop=0, optimize=True, disposal=2)


if __name__ == "__main__":
    write_movie("D13", ball_frame)
    write_movie("D16", ladle_frame)
