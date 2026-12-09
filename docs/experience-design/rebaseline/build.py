"""Build and check review PDFs. Run from any directory in the checkout."""
import argparse
import html
import mimetypes
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import fitz
from lxml import etree
from lxml import html as markup
from playwright.sync_api import sync_playwright

from appendix import review_appendix

HERE = Path(__file__).resolve().parent
BOOKS = HERE / "books"
ROOT = Path(subprocess.check_output(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"], text=True).strip())
REPO = "https://github.com/mereep11001zzz-sketch/minecraft-liferp"
BASE = "5f0ae5c6333bb037b732c5a8e1639aa65bc10656"


def fixed_link(directory, href, revision, draft):
    parsed = urlsplit(href)
    if parsed.scheme in ("https", "http", "mailto") or href.startswith("#"):
        return href
    target = (directory / unquote(parsed.path)).resolve()
    rel = target.relative_to(ROOT).as_posix()
    if not target.exists():
        raise ValueError(f"Missing link: {directory.name} {href}")
    version = revision
    if not draft:
        subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", f"{version}:{rel}"], check=True)
    return f"{REPO}/{'tree' if target.is_dir() else 'blob'}/{version}/{quote(rel)}" + ("#" + parsed.fragment if parsed.fragment else "")


def build(browser, directory, revision, output, draft):
    doc = markup.fragment_fromstring((directory / "book.html").read_text(), create_parent=True)
    sections = doc.xpath("./section")
    if not sections or len(doc.xpath(".//section")) != len(sections):
        raise ValueError(f"{directory.name}: use one top-level section per page")
    for section in review_appendix(directory):
        doc.append(section)
        sections.append(section)
    for node in doc.xpath(".//a[@href]"):
        node.set("href", fixed_link(directory, node.get("href"), revision, draft))
    source = fixed_link(directory, "book.html", revision, draft)
    articles = []
    for number, section in enumerate(sections, 1):
        title = section.xpath("string(.//h1)").strip()
        if not title:
            raise ValueError(f"{directory.name} p{number}: no title")
        articles.append(f'<article><header><span>LifeRP　体験設計</span><b>{directory.name}</b></header>'
                        + etree.tostring(section, method="html", encoding="unicode")
                        + f'<footer><a href="{html.escape(source)}">編集正本　{directory.name}</a>'
                        + f'<span>{number} / {len(sections)}</span></footer></article>')
    page = browser.new_page()
    try:
        def supply_asset(route):
            asset = (ROOT / unquote(urlsplit(route.request.url).path.lstrip("/"))).resolve()
            if asset.is_relative_to(ROOT) and asset.is_file() and ".git" not in asset.parts:
                route.fulfill(body=asset.read_bytes(), content_type=mimetypes.guess_type(asset.name)[0] or "application/octet-stream")
            else:
                route.abort()
        page.route("https://liferp.invalid/**", supply_asset)
        page.goto("https://liferp.invalid/" + quote((directory / "book.html").relative_to(ROOT).as_posix()))
        page.set_content('<!doctype html><html lang="ja"><meta charset="utf-8"><title>LifeRP '
                         + directory.name + '</title><style>' + (HERE / "layout.css").read_text()
                         + '</style><body>' + ''.join(articles) + '</body></html>', wait_until="load")
        page.emulate_media(media="print")
        page.evaluate("document.fonts.ready")
        problems = page.evaluate("""() => Array.from(document.querySelectorAll('article')).flatMap((a,i) => {
          const s = a.querySelector('section'), f = a.querySelector('footer'), r = a.getBoundingClientRect();
          const errors = [];
          for (const n of s.querySelectorAll('img')) if (!n.complete || !n.naturalWidth) errors.push(n.src);
          if (f.getBoundingClientRect().bottom > r.bottom - 14 || s.getBoundingClientRect().bottom > f.getBoundingClientRect().top + 1)
            errors.push('vertical overflow');
          if (s.scrollWidth > s.clientWidth + 2) errors.push('horizontal overflow');
          return errors.map(m => 'p'+(i+1)+' '+m);
        })""")
        if problems:
            raise ValueError(f"{directory.name}: {problems}")
        output.mkdir(parents=True, exist_ok=True)
        path = output / "review.pdf"
        page.pdf(path=str(path), print_background=True, prefer_css_page_size=True)
        with fitz.open(path) as pdf:
            if len(pdf) != len(sections):
                raise ValueError(f"{directory.name}: {len(pdf)} rendered pages for {len(sections)} sections")
            for i, pdf_page in enumerate(pdf, 1):
                page_text = pdf_page.get_text()
                if f"{i} / {len(pdf)}" not in page_text or not re.search("[ぁ-んァ-ヶ一-龥]",page_text):
                    raise ValueError(f"{directory.name} p{i}: missing Japanese text or folio")
                if not pdf_page.get_links():
                    raise ValueError(f"{directory.name} p{i}: no source link")
        print(directory.name, len(sections), path, flush=True)
    finally:
        page.close()


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument("ids", nargs="+", help="design IDs such as D01 D05-V")
    parser.add_argument("--ref", default="HEAD", help="commit containing the book originals")
    parser.add_argument("--draft", action="store_true", help="write proof PDFs outside the books without commit checks")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    revision = subprocess.check_output(["git","-C",str(ROOT),"rev-parse",args.ref+"^{commit}"],text=True).strip()
    if args.draft and not args.out:
        parser.error("Supply --out for draft proofs")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=shutil.which("chromium"), args=["--no-sandbox","--allow-file-access-from-files"])
        for identifier in args.ids:
            if not re.fullmatch(r"D[0-9]{2}(?:-V)?", identifier):
                parser.error(f"Invalid ID {identifier}")
            directory = BOOKS / identifier
            build(browser, directory, revision, (args.out / identifier) if args.out else directory, args.draft)
        browser.close()


if __name__ == "__main__":
    main()
