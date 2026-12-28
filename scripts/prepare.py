#!/usr/bin/env python3
"""Prepare the Markdown sources for Pandoc.

The chapters are written for GitHub: they link to each other as
`04-custom-firmware.md#step-0-identify-your-hardware` and to repo files
such as `chirp/profiles/cfg-m-vancouver_bc_full.csv`. Those links break once the chapters are
merged into one PDF or EPUB, so this script copies the sources into a
build directory and rewrites them:

* every heading gets an explicit ID, `<chapter>--<github-slug>`, so IDs
  are unique across chapters and match the anchors GitHub generates;
* links to another chapter (or a heading in one) point to that ID;
* links to other repo files point to the file on GitHub.

Usage:
    prepare.py book  <out_dir>   # README + all chapters, for the full guide
    prepare.py sheet <out_file>  # only the "Local: Vancouver" section of ch 11
    prepare.py doc <source.md> <out_file>  # a standalone document, e.g.
                                           # vancouver-monitoring.md
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/rodneyshupe/quansheng-uv-k5-guide/blob/main/"
CHAPTERS = sorted(p.name for p in ROOT.glob("[0-9][0-9]-*.md"))
SHEET_SOURCE = "11-frequency-reference.md"
SHEET_HEADING = "## Local: Vancouver"

HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
INLINE_LINK = re.compile(r"\]\(([^)\s]+)\)")


def github_slug(text):
    """Return the anchor GitHub generates for a heading."""
    text = re.sub(r"[*_`]", "", text)  # drop inline formatting
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # links -> their text
    text = text.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)  # punctuation goes, hyphens stay
    return text.replace(" ", "-")


def chapter_key(filename):
    return filename[:-3] if filename.endswith(".md") else filename


def rewrite_link(target, current, mode):
    """Map one link target to its new form."""
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):  # http:, mailto:, ...
        return target
    path, _, anchor = target.partition("#")
    if not path:  # same-file anchor
        path = current
    if mode == "doc" and path == current:
        return "#" + chapter_key(path) + ("--" + anchor if anchor else "")
    if path == "README.md" or path in CHAPTERS:
        if mode == "doc" or (mode == "sheet" and path != SHEET_SOURCE):
            return REPO_URL + path + ("#" + anchor if anchor else "")
        key = chapter_key(path)
        return "#" + key + ("--" + anchor if anchor else "")
    return REPO_URL + path + ("#" + anchor if anchor else "")


def process(text, filename, mode, title=None):
    """Add heading IDs and rewrite links in one Markdown file."""
    key = chapter_key(filename)
    out = []
    in_code = False
    first_h1 = True
    for line in text.split("\n"):
        if line.startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue
        m = HEADING.match(line)
        if m:
            hashes, body = m.groups()
            if len(hashes) == 1 and first_h1:
                first_h1 = False
                if title:
                    body = title
                line = f"{hashes} {body} {{#{key}}}"
            else:
                line = f"{hashes} {body} {{#{key}--{github_slug(m.group(2))}}}"
        line = INLINE_LINK.sub(
            lambda lm: "](" + rewrite_link(lm.group(1), filename, mode) + ")", line
        )
        out.append(line)
    return "\n".join(out)


def build_book(out_dir):
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    readme = (ROOT / "README.md").read_text()
    (out_dir / "00-README.md").write_text(
        process(readme, "README.md", "book", title="Introduction")
    )
    for name in CHAPTERS:
        (out_dir / name).write_text(process((ROOT / name).read_text(), name, "book"))


def build_sheet(out_file):
    lines = (ROOT / SHEET_SOURCE).read_text().split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith(SHEET_HEADING))
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
        len(lines),
    )
    section = lines[start:end]
    # The sheet is for reading at a glance: drop the starter-set CSV block
    # and its lead-in. The full CSV is linked from the sheet instead.
    kept, in_code = [], False
    for line in section:
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.strip() == "Below is a shorter starter set.":
            continue
        kept.append(line)
    # The sheet's title replaces the section heading.
    kept[0] = ""
    text = "\n".join(kept)
    text = process(text, SHEET_SOURCE, "sheet")
    pathlib.Path(out_file).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(out_file).write_text(text + "\n")


def build_doc(source, out_file):
    """A standalone document: its H1 is replaced by the title in the
    metadata file, and links to chapters point to GitHub."""
    name = pathlib.Path(source).name
    lines = (ROOT / name).read_text().split("\n")
    h1 = next(i for i, l in enumerate(lines) if l.startswith("# "))
    lines[h1] = ""
    text = process("\n".join(lines), name, "doc")
    pathlib.Path(out_file).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(out_file).write_text(text + "\n")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["doc"] and len(args) == 3:
        build_doc(args[1], args[2])
    elif len(args) == 2 and args[0] in ("book", "sheet"):
        (build_book if args[0] == "book" else build_sheet)(args[1])
    else:
        sys.exit(__doc__)
