"""Reopen published LifeRP books from immutable GitHub URLs and emit a JSON report.

Run in the repository with PyMuPDF and lxml installed. By default every design
ID is checked; select a subset by ID. Usage:
    python docs/experience-design/rebaseline/verify_publication.py D02 --output /tmp/d02.json
    python docs/experience-design/rebaseline/verify_publication.py --ref HEAD --output /tmp/all.json

--cache is a private local directory for previously verified fixed URL responses.
--renders retains every remotely downloaded PDF page as PNG for visual inspection.
The JSON records render digests and link evidence. Human visual approval is separate.
"""
import argparse
import collections
import concurrent.futures
import functools
import hashlib
import json
import os
import posixpath
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlsplit
from urllib.request import Request, urlopen

import fitz
from lxml import etree, html

ROOT = Path(__file__).resolve().parents[3]
BOOKS = "docs/experience-design/rebaseline/books"
REPO = "mereep11001zzz-sketch/minecraft-liferp"
GITHUB = "https://github.com/" + REPO
RAW = "https://raw.githubusercontent.com/" + REPO
API = "https://api.github.com/repos/" + REPO
PHASES = [f"D{i:02d}" for i in range(1, 30)]
PHASES.insert(5, "D05-V")
SHA = r"[0-9a-f]{40}"


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True).strip()


def digest_stream(stream):
    return hashlib.file_digest(stream, "sha256").hexdigest()


@functools.lru_cache(maxsize=4096)
def expected_hash(blob):
    with subprocess.Popen(["git", "-C", str(ROOT), "cat-file", "blob", blob],
                          stdout=subprocess.PIPE) as proc:
        digest = digest_stream(proc.stdout)
    if proc.returncode:
        raise ValueError("cannot read Git blob " + blob)
    return digest


def download(url, cache_path, expected=None):
    if cache_path.is_file():
        with cache_path.open("rb") as stream:
            if expected and digest_stream(stream) == expected:
                return "cached"
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    request = Request(url, headers={"User-Agent": "LifeRP-design-PDF-review/1.0",
                                   "Accept": "application/vnd.github.raw+json"})
    with tempfile.NamedTemporaryFile(dir=cache_path.parent, delete=False) as output:
        staging = Path(output.name)
    try:
        with urlopen(request, timeout=60) as response, staging.open("wb") as stream:
            for chunk in iter(lambda: response.read(1024 * 256), b""):
                stream.write(chunk)
        if expected:
            with staging.open("rb") as stream:
                if digest_stream(stream) != expected:
                    raise ValueError("downloaded bytes differ from fixed Git blob")
        os.replace(staging, cache_path)
    finally:
        staging.unlink(missing_ok=True)
    return "downloaded"


class Archive:
    def __init__(self, cache):
        self.cache = cache
        self.files = {}

    def fetch(self, ref, path):
        key = (ref, path)
        if key in self.files:
            return self.files[key]
        obj = git("rev-parse", "--verify", f"{ref}:{path}")
        kind = git("cat-file", "-t", obj)
        encoded = quote(path)
        view = f"{GITHUB}/{kind}/{ref}/{encoded}"
        name = hashlib.sha256(view.encode()).hexdigest()
        cache_path = self.cache / name
        if kind == "blob":
            expected = expected_hash(obj)
            url = f"{RAW}/{ref}/{encoded}"
            try:
                outcome = download(url, cache_path, expected)
            except (HTTPError, URLError, TimeoutError, ValueError):
                url = f"{API}/contents/{encoded}?ref={ref}"
                outcome = download(url, cache_path, expected)
            data = {"url": view, "retrieval_url": url, "git_blob": obj,
                    "sha256": expected, "bytes": cache_path.stat().st_size, "retrieval": outcome}
        elif kind == "tree":
            url = f"{API}/git/trees/{obj}"
            download(url, cache_path)
            tree = json.loads(cache_path.read_text())
            if tree.get("sha") != obj or tree.get("truncated"):
                raise ValueError("incomplete GitHub tree " + view)
            data = {"url": view, "retrieval_url": url, "git_tree": obj, "children": len(tree["tree"])}
        else:
            raise ValueError(f"unsupported target {view}")
        self.files[key] = (cache_path, data)
        return cache_path, data


def repo_link(uri):
    parsed = urlsplit(uri)
    pathname = unquote(parsed.path)
    if parsed.hostname != "github.com" or not pathname.startswith("/" + REPO + "/"):
        return None
    rest = pathname[len(REPO) + 2:]
    match = re.fullmatch(r"(blob|tree)/(" + SHA + r")/(.+?)/*", rest)
    if not match:
        raise ValueError("repository link without a fixed file or tree revision: " + uri)
    if ".." in match[3].split("/"):
        raise ValueError("invalid repository path: " + uri)
    return match[2], match[3], unquote(parsed.fragment)


def markdown_anchors(text):
    found = set(re.findall(r'<(?:a|span|h[1-6])\b[^>]*?(?:id|name)=["\']([^"\']+)', text, re.I))
    assigned = set()
    for heading in re.findall(r"^#{1,6}\s+(.+)$", text, re.M):
        heading = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading)
        heading = re.sub(r"<[^>]+>|[*`]", "", heading).strip().lower()
        slug = "".join(c for c in heading if c in "-_ " or unicodedata.category(c)[0] not in {"P", "S", "C"})
        slug = slug.replace(" ", "-")
        unique = slug
        counter = 0
        while unique in assigned:
            counter += 1
            unique = f"{slug}-{counter}"
        assigned.add(unique)
    return found | assigned


def check_fragment(file, path, fragment):
    if not fragment:
        return
    if path.endswith(".pdf"):
        match = re.fullmatch(r"page=(\d+)", fragment)
        if match:
            with fitz.open(file) as pdf:
                if 1 <= int(match[1]) <= len(pdf):
                    return
    elif path.endswith(".md") and fragment in markdown_anchors(file.read_text()):
        return
    elif path.endswith((".html", ".svg")):
        tree = html.fromstring(file.read_bytes())
        if tree.xpath('//*[@id=$anchor or @name=$anchor]', anchor=fragment):
            return
    raise ValueError(f"unresolved fragment: {path}#{fragment}")


def read_pdf(file, directory):
    pages, links = [], collections.defaultdict(set)
    if directory:
        directory.mkdir(parents=True, exist_ok=True)
    with fitz.open(file) as pdf:
        for page in pdf:
            number = page.number + 1
            words = page.get_text()
            if not re.search(r"[ぁ-んァ-ヶ一-龠]", words) or f"{number} / {len(pdf)}" not in words:
                raise ValueError(f"p{number}: missing Japanese text or page number")
            pix = page.get_pixmap(dpi=96, colorspace=fitz.csRGB, alpha=False)
            if pix.is_unicolor:
                raise ValueError(f"p{number}: blank render")
            if directory:
                pix.save(directory / f"p{number:02d}.png")
            pages.append({"page": number, "size_px": [pix.width, pix.height],
                          "rgb_sha256": hashlib.sha256(pix.samples_mv).hexdigest()})
            for annotation in page.get_links():
                uri = annotation.get("uri")
                if uri:
                    links[uri].add(number)
                elif annotation["kind"] != fitz.LINK_GOTO or not 0 <= annotation.get("page", -1) < len(pdf):
                    raise ValueError(f"p{number}: unsupported or unresolved PDF link")
    return pages, links


def inspect_book(archive, tip, phase, renders, jobs):
    result = {"phase": phase, "errors": []}
    errors = result["errors"]
    directory = f"{BOOKS}/{phase}"
    path = directory + "/review.pdf"
    ref = git("log", "-1", "--format=%H", tip, "--", path)
    if not ref:
        raise ValueError("no published PDF commit for " + path)
    if git("rev-parse", f"{tip}:{path}") != git("rev-parse", f"{ref}:{path}"):
        raise ValueError("last PDF revision differs from the requested snapshot")
    file, evidence = archive.fetch(ref, path)
    result.update(pdf_commit=ref, pdf=evidence)
    pages, links = read_pdf(file, renders / phase if renders else None)
    result["pages"] = pages
    targets = collections.defaultdict(lambda: {"locations": set(), "fragments": set()})
    originals = set()
    external = []
    for uri, numbers in sorted(links.items()):
        where = "PDF p" + ",".join(map(str, sorted(numbers)))
        try:
            parsed = repo_link(uri)
            if parsed is None:
                if urlsplit(uri).scheme not in ("https", "http", "mailto"):
                    raise ValueError("unexpected URI scheme " + uri)
                external.append({"uri": uri, "source": where})
                continue
            revision, filename, fragment = parsed
            target = targets[revision, filename]
            target["locations"].add(where)
            if fragment:
                target["fragments"].add(fragment)
            if filename == directory + "/book.html":
                originals.add(revision)
        except ValueError as exc:
            errors.append(str(exc))
    if len(originals) != 1:
        raise ValueError(f"expected one linked editorial source revision, found {sorted(originals)}")
    original = originals.pop()
    result["source_commit"] = original
    source_file, _ = archive.fetch(original, directory + "/book.html")
    source = html.fragment_fromstring(source_file.read_text(), create_parent=True)
    for src in source.xpath(".//img/@src | .//source/@src"):
        parsed = urlsplit(src)
        if parsed.scheme or parsed.netloc:
            raise ValueError("expected a saved image, found " + src)
        filename = posixpath.normpath(posixpath.join(directory, unquote(parsed.path)))
        targets[original, filename]["locations"].add("figure in book.html")
    for filename in git("ls-tree", "-r", "--name-only", original, "--", directory).splitlines():
        if filename != path:
            targets[original, filename]["locations"].add("editorial source directory")
    register = f"docs/experience-design/rebaseline/coverage/{phase.lower()}.md"
    headings = [section.xpath("string(.//h1)") for section in source.xpath("./section")]
    if not headings:
        raise ValueError("editorial source contains no page sections")
    expected_ids = set()
    if git("ls-tree", "--name-only", original, "--", register):
        targets[original, register]["locations"].add("element appendix register")
        register_file, _ = archive.fetch(original, register)
        expected_ids = set(re.findall(r"^\| \[((?:e-[0-9a-f]{10}|NEW-[A-Z]\d{2}))\]", register_file.read_text(), re.M))
    appendix_counts = collections.Counter()
    with fitz.open(file) as pdf:
        if len(pdf) < len(headings):
            raise ValueError("fewer PDF pages than source sections")
        for i, page in enumerate(pdf):
            compact = re.sub(r"\s+", "", page.get_text())
            if i < len(headings):
                title = re.sub(r"\s+", "", headings[i])
                if title not in compact:
                    errors.append(f"p{i+1}: missing editorial heading {headings[i]}")
                continue
            if "引き継ぐ要素の判定条件" not in compact:
                errors.append(f"p{i+1}: unexpected appendix heading")
            for uri, numbers in links.items():
                if i + 1 not in numbers:
                    continue
                anchor = unquote(urlsplit(uri).fragment)
                if not re.fullmatch(r"(?:e-[0-9a-f]{10}|new-[a-z]\d{2})", anchor):
                    continue
                identifier = anchor.upper() if anchor.startswith("new-") else anchor
                appendix_counts[identifier] += 1
                if identifier not in compact:
                    errors.append(f"p{i+1}: missing visible appendix ID {identifier}")
    missing = expected_ids - appendix_counts.keys()
    extra = appendix_counts.keys() - expected_ids
    duplicate = [k for k, count in appendix_counts.items() if count != 1]
    if missing or extra or duplicate:
        errors.append(f"appendix ID mismatch: missing={sorted(missing)}, extra={sorted(extra)}, duplicate={duplicate}")
    result["editorial_pages"] = len(headings)
    result["appendix_ids"] = sorted(appendix_counts)
    result["external_citations"] = external

    def inspect(item):
        (revision, filename), uses = item
        fields = {"path": filename, "commit": revision, "locations": sorted(uses["locations"]),
                  "fragments": sorted(uses["fragments"])}
        try:
            saved, details = archive.fetch(revision, filename)
            fields.update(details)
            for fragment in fields["fragments"]:
                check_fragment(saved, filename, fragment)
            if filename.endswith(".bbmodel"):
                model = json.loads(saved.read_bytes())
                if not model.get("meta") or not isinstance(model.get("elements"), list):
                    raise ValueError("missing Blockbench model metadata or elements array")
                fields["model_elements"] = len(model["elements"])
            elif filename.endswith(".svg"):
                svg = etree.parse(str(saved), etree.XMLParser(no_network=True, resolve_entities=False))
                if etree.QName(svg.getroot()).localname != "svg":
                    raise ValueError("invalid SVG document")
        except Exception as exc:
            fields["error"] = str(exc)
        return fields

    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as pool:
        result["targets"] = list(pool.map(inspect, sorted(targets.items())))
    errors.extend(t["path"] + ": " + t["error"] for t in result["targets"] if "error" in t)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--output", type=Path, help="write JSON here, otherwise stdout")
    parser.add_argument("--cache", type=Path, help="reuse a directory of verified URL responses")
    parser.add_argument("--renders", type=Path)
    parser.add_argument("--jobs", type=int, default=6)
    args = parser.parse_args()
    ids = list(dict.fromkeys(args.ids or PHASES))
    if set(ids) - set(PHASES) or args.jobs < 1:
        parser.error("invalid design ID or job count")
    tip = git("rev-parse", "--verify", args.ref + "^{commit}")
    report = {"repository": REPO, "snapshot": tip, "render_dpi": 96, "books": []}
    with tempfile.TemporaryDirectory() as tmp:
        archive = Archive(args.cache or Path(tmp))
        for phase in ids:
            try:
                result = inspect_book(archive, tip, phase, args.renders, args.jobs)
            except Exception as exc:
                result = {"phase": phase, "errors": [str(exc)]}
            report["books"].append(result)
            print(f"{phase}: {len(result.get('pages', []))} pages; {len(result['errors'])} errors", file=sys.stderr)
    report["ok"] = all(not book["errors"] for book in report["books"])
    payload = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(payload)
    else:
        sys.stdout.write(payload)
    return int(not report["ok"])


if __name__ == "__main__":
    sys.exit(main())
