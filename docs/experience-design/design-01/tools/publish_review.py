"""Print the saved review HTML and expose layout risks before visual inspection.

This tool does not set a visual-review pass. PDF pages must subsequently be
rendered and read; the saved output must also be reopened from GitHub.
"""
from pathlib import Path
import hashlib
import json
import re
from datetime import datetime
from zoneinfo import ZoneInfo

from weasyprint import HTML
import fitz

OUT = Path(__file__).resolve().parent.parent


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    source = OUT / "review.html"
    page_map = json.loads((OUT / "page-map.json").read_text())
    html = source.read_text()
    image_paths = sorted(set(re.findall(r'<img[^>]+src="([^"]+)"', html)))
    missing = [p for p in image_paths if not (OUT / p).is_file()]
    if missing:
        raise ValueError(f"Missing review images: {missing}")
    document = HTML(filename=str(source)).render()
    expected = len(page_map["pages"])
    if len(document.pages) != expected:
        raise ValueError(f"Expected {expected} pages, got {len(document.pages)}")
    page_metrics = []
    for number, page in enumerate(document.pages, 1):
        text_rows, image_rows, footer_boxes = [], [], []

        def walk(box, in_footer=False, in_running=False):
            element = getattr(box, "element", None)
            classes = element.get("class", "").split() if element is not None else []
            footer = in_footer or "footer" in classes
            running = in_running or "running" in classes
            if "footer" in classes:
                footer_boxes.append(float(box.position_y))
            if getattr(box, "text", None) and not footer and not running:
                text_rows.append({"text": box.text, "x": float(box.position_x), "y": float(box.position_y),
                                  "bottom": float(box.position_y + box.height),
                                  "font_px": float(box.style["font_size"])})
            if getattr(box, "element_tag", None) == "img" and not footer:
                image_rows.append({"y": float(box.position_y), "bottom": float(box.position_y + box.height),
                                   "width": float(box.width), "height": float(box.height)})
            for child in getattr(box, "children", ()):
                walk(child, footer, running)

        walk(page._page_box)
        footer_y = min(footer_boxes) if footer_boxes else page.height - 40
        overlap = [row for row in text_rows + image_rows if row["bottom"] > footer_y - 4]
        page_metrics.append({"page": number, "key": page_map["pages"][number - 1]["key"],
                             "expected_drawn_images": len(page_map["pages"][number - 1]["images"]),
                             "text_runs": len(text_rows), "image_boxes": len(image_rows),
                             "min_body_font_pt": min((x["font_px"] * .75 for x in text_rows), default=0),
                             "footer_y_px": footer_y,
                             "max_body_bottom_px": max((x["bottom"] for x in text_rows + image_rows), default=0),
                             "possible_footer_overlap": overlap})
    pdf_path = OUT / "review.pdf"
    document.write_pdf(str(pdf_path))
    reopened = fitz.open(pdf_path)
    for row, page in zip(page_metrics, reopened):
        row["extracted_text_characters"] = len(page.get_text())
        # The PDF shares one resource dictionary across pages. get_images()
        # therefore reports available resources, including images not painted
        # on this page. Count actual image drawing operations instead.
        drawn_images = page.get_image_info()
        row["drawn_image_count"] = len(drawn_images)
        row["drawn_image_count_matches_page_map"] = len(drawn_images) == row["expected_drawn_images"]
        row["drawn_image_boxes_pt"] = [list(info["bbox"]) for info in drawn_images]
        row["shared_image_resource_count"] = len(page.get_images(full=True))
        row["page_size_pt"] = list(page.rect)[2:]
        row["replacement_character_present"] = "\ufffd" in page.get_text()
    result = {"version": "P01-R2-20261210", "checked_at_jst": datetime.now(ZoneInfo("Asia/Tokyo")).isoformat(),
              "source_commit": page_map["source_commit"], "html_sha256": sha(source),
              "pdf_sha256": sha(pdf_path), "pages": len(reopened), "expected_pages": expected,
              "unique_source_images": len(image_paths), "missing_source_images": missing,
              "drawn_image_counts_match_all_pages": all(r["drawn_image_count_matches_page_map"] for r in page_metrics),
              "page_metrics": page_metrics,
              "visual_review": "pending; mechanical checks do not replace reading rendered pages",
              "remote_reopen": "pending; local output only"}
    (OUT / "pdf-layout-check.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    flagged = [r["page"] for r in page_metrics if r["possible_footer_overlap"]]
    missing_draws = [r["page"] for r in page_metrics if not r["drawn_image_count_matches_page_map"]]
    print(json.dumps({"pages": len(reopened), "images": len(image_paths), "pdf_bytes": pdf_path.stat().st_size,
                      "possible_footer_overlap_pages": flagged, "drawn_image_mismatch_pages": missing_draws,
                      "sha256": result["pdf_sha256"]}))
    if missing_draws:
        raise ValueError(f"Image drawing count differs from page map on pages: {missing_draws}")


if __name__ == "__main__":
    main()
