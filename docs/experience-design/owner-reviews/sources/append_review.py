"""Append a design comparison and bookmark its first page.

Usage: python append_review.py BASE.pdf ADDITION.pdf OUTPUT.pdf FIRST_PAGE TITLE
The original book's folios and links are preserved. FIRST_PAGE is the printed
number of the first new page. Use the previous checkpoint as BASE.
"""
import argparse
from io import BytesIO
from pathlib import Path
from shutil import copyfile

import fitz


def compact_cjk_fonts(book):
    """Keep the CID of every drawing glyph, including glyphs without Unicode."""
    from fontTools import subset
    from fontTools.ttLib import TTFont

    # Imported archival pages carry their own subset fonts. Keep those intact.
    streams = set()
    for descriptor in range(1, book.xref_length()):
        if book.xref_get_key(descriptor, "Type")[1] != "/FontDescriptor":
            continue
        name = book.xref_get_key(descriptor, "FontName")[1]
        kind, ref = book.xref_get_key(descriptor, "FontFile3")
        if name in ("/Noto Sans CJK JP Bold", "/Noto Sans CJK JP Regular") and kind == "xref":
            streams.add(int(ref.split()[0]))
    for xref in sorted(streams):
        if book.xref_get_key(xref, "Subtype")[1] != "/OpenType":
            continue
        font = TTFont(BytesIO(book.xref_stream(xref)), recalcTimestamp=False)
        if "CFF " not in font or font["name"].getDebugName(1) != "Noto Sans CJK JP":
            continue
        face = font["CFF "].cff.topDictIndex[0]
        if not hasattr(face, "ROS"):
            continue
        glyphs = face.CharStrings
        # Content streams refer to CIDs. CFF keeps those in its charset even
        # after empty slots in the OpenType glyph array are removed.
        keep = [name for name in glyphs.keys()
                if bytes(glyphs[name].bytecode or []) not in (b"", bytes([14]))]
        selector = subset.Subsetter()
        selector.populate(glyphs=keep)
        selector.subset(font)
        cff = font.getTableData("CFF ")
        book.update_stream(xref, cff)
        book.xref_set_key(xref, "Subtype", "/CIDFontType0C")
        book.xref_set_key(xref, "Length1", str(len(cff)))


def append(base, addition, output, first_page, title, compact_fonts=False):
    if output.resolve() in (base.resolve(), addition.resolve()):
        raise ValueError("Choose a new output file.")
    with fitz.open(base) as original, fitz.open(addition) as extra:
        if len(original) + 1 != first_page or not len(extra):
            raise ValueError("The first page must follow the base book.")
        if not compact_fonts:
            copyfile(base, output)
        with fitz.open(base if compact_fonts else output) as book:
            outline = book.get_toc(simple=False)
            book.insert_pdf(extra, links=True)
            book.set_toc(outline + [[1, title, first_page]], collapse=0)
            if compact_fonts:
                compact_cjk_fonts(book)
                book.save(output, garbage=4, deflate=True, use_objstms=1)
            else:
                book.saveIncr()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("addition", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("first_page", type=int)
    parser.add_argument("title")
    parser.add_argument("--compact-fonts", action="store_true",
                        help="Store embedded Noto CFF outlines directly for the GitHub viewer.")
    args = parser.parse_args()
    append(args.base, args.addition, args.output, args.first_page, args.title, args.compact_fonts)
