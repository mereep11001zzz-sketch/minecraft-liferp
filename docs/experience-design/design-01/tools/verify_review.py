"""Render every saved PDF page and check its map, links, labels and bounds.

The image files are proof copies in scratch, not replacement source figures.
Manual reading and a remote reopen are recorded separately after this check.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
from datetime import datetime
from zoneinfo import ZoneInfo

import fitz

OUT = Path(__file__).resolve().parent.parent


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def normalized(text):
    return re.sub(r"\s+", "", text)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", type=Path, default=OUT / "review.pdf")
    parser.add_argument("--render-dir", type=Path, required=True)
    parser.add_argument("--report", type=Path, default=OUT / "pdf-render-check.json")
    args = parser.parse_args()
    args.render_dir.mkdir(parents=True, exist_ok=True)
    page_map = json.loads((OUT / "page-map.json").read_text())
    document = fitz.open(args.pdf)
    if len(document) != len(page_map["pages"]):
        raise ValueError("Page count differs from the editable layout")
    rows = []
    for number, (page, expected) in enumerate(zip(document, page_map["pages"]), 1):
        path = args.render_dir / f"page-{number:02d}.png"
        pixmap = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
        pixmap.save(path)
        text = page.get_text()
        bbox_errors = []
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    box = fitz.Rect(span["bbox"])
                    if box.x0 < -0.1 or box.y0 < -0.1 or box.x1 > page.rect.width + 0.1 or box.y1 > page.rect.height + 0.1:
                        bbox_errors.append({"text": span["text"], "bbox": list(box)})
        current_source_links = [link["uri"] for link in page.get_links()
                                if link.get("uri", "").startswith("https://github.com/mereep11001zzz-sketch/minecraft-liferp/blob/")]
        wrong_source_links = [url for url in current_source_links
                              if "/" + page_map["source_commit"] + "/" not in url]
        footer = f"{number:02d}/{len(document)}"
        rows.append({
            "page": number, "key": expected["key"], "title": expected["title"],
            "render": path.name, "render_sha256": sha(path), "render_pixels": [pixmap.width, pixmap.height],
            "render_dpi": 144, "text_characters": len(text),
            "title_present": normalized(expected["title"]) in normalized(text),
            "page_label_present": footer in normalized(text),
            "drawn_images": len(page.get_image_info()), "expected_images": len(expected["images"]),
            "replacement_character": "\ufffd" in text,
            "out_of_page_text": bbox_errors, "wrong_source_commit_links": wrong_source_links,
            "r2_revision_label_present": "P01-R2-20261210" in text,
        })
    errors = [row["page"] for row in rows if not row["title_present"] or not row["page_label_present"]
              or row["drawn_images"] != row["expected_images"] or row["replacement_character"]
              or row["out_of_page_text"] or row["wrong_source_commit_links"] or not row["r2_revision_label_present"]]
    report = {
        "version": page_map["version"], "checked_at_jst": datetime.now(ZoneInfo("Asia/Tokyo")).isoformat(),
        "pdf_sha256": sha(args.pdf), "pdf_bytes": args.pdf.stat().st_size,
        "source_commit": page_map["source_commit"], "page_map_sha256": sha(OUT / "page-map.json"),
        "page_count": len(document), "rendered_page_count": len(rows),
        "total_image_placements": sum(row["drawn_images"] for row in rows),
        "flagged_pages": errors, "pages": rows,
        "manual_visual_review": "pending; rendering and mechanical checks are not a visual-review pass",
        "source_images_modified": False, "models_regenerated": False,
    }
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"pages": len(document), "rendered": len(rows), "flagged_pages": errors,
                      "pdf_sha256": report["pdf_sha256"]}))
    if errors:
        raise ValueError(f"PDF proof checks flagged pages {errors}")


if __name__ == "__main__":
    main()
