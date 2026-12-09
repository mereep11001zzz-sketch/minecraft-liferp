"""Append a design comparison and bookmark its first page.

Usage: python append_review.py BASE.pdf ADDITION.pdf OUTPUT.pdf FIRST_PAGE TITLE
The original book's folios and links are preserved. FIRST_PAGE is the printed
number of the first new page. Use the previous checkpoint as BASE.
"""
import argparse
from pathlib import Path
from shutil import copyfile

import fitz


def append(base, addition, output, first_page, title):
    if output.resolve() in (base.resolve(), addition.resolve()):
        raise ValueError("Choose a new output file.")
    with fitz.open(base) as original, fitz.open(addition) as extra:
        if len(original) + 1 != first_page or not len(extra):
            raise ValueError("The first page must follow the base book.")
        copyfile(base, output)
        with fitz.open(output) as book:
            outline = book.get_toc(simple=False)
            book.insert_pdf(extra, links=True)
            book.set_toc(outline + [[1, title, first_page]], collapse=0)
            book.saveIncr()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("addition", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("first_page", type=int)
    parser.add_argument("title")
    args = parser.parse_args()
    append(args.base, args.addition, args.output, args.first_page, args.title)
