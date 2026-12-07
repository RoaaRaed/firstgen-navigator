"""Write docs/sources.md: an inventory of every knowledge-base document, read from each file's front matter.

Run it again after documents change (the Admin page keeps its uploads on the server; to keep a document,
add the file to institutions/<slug>/kb/ in the repository):

    python scripts/make_sources_inventory.py
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core.kb import load_kb  # noqa: E402

LAYER_ORDER = {"federal": 0, "state": 1, "institution": 2}


def _cell(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def _host(url: str) -> str:
    return urlparse(url).netloc.removeprefix("www.") or url


def _rows(path: Path) -> int:
    if not path.exists():
        return 0
    with path.open(encoding="utf-8", newline="") as f:
        return sum(1 for _ in csv.DictReader(f))


def institution_folders(root: Path) -> list[Path]:
    """Folders under institutions/ that are real institutions (they have a config.yaml)."""
    return sorted(p for p in root.iterdir() if p.is_dir() and (p / "config.yaml").exists())


def build(root: Path, today: dt.date | None = None) -> str:
    today = today or dt.date.today()
    out = [
        "# Knowledge-base sources",
        "",
        f"Inventory of every document the advisor can cite, one table per institution. Generated {today.isoformat()} "
        "by `python scripts/make_sources_inventory.py` from each file's front matter. Run it again after documents change.",
        "",
        "## Rights note",
        "",
        "The MIT license in this repository covers the **code**. The documents under `institutions/*/kb/` are copies of public "
        "web pages (federal, Illinois state and college sites). They belong to their publishers, and every file records "
        "its `source_url`. Check a publisher's terms before redistributing a document outside this project, and never add "
        "student records or anything that is not public.",
        "",
        "## How to read the tables",
        "",
        "- **id** is the file name without `.md`. Citations in answers use this id.",
        "- **layer**: `federal`, `state` or `institution`. A newer document wins when two disagree.",
        "- **retrieved** is the day the page was copied. The Coverage Report lists documents that are getting old.",
        "- **term** is the aid or academic year the page describes, when it states one.",
        "",
    ]
    for folder in institution_folders(root):
        docs = load_kb(folder / "kb")
        docs.sort(key=lambda d: (LAYER_ORDER.get(d.meta.layer, 9), Path(d.path).stem))
        layers = {}
        for d in docs:
            layers[d.meta.layer] = layers.get(d.meta.layer, 0) + 1
        counts = ", ".join(f"{n} {layer}" for layer, n in sorted(layers.items(), key=lambda kv: LAYER_ORDER.get(kv[0], 9)))
        out += [f"## {folder.name}", "",
                f"{len(docs)} documents ({counts}). Tables: `programs.csv` {_rows(folder / 'programs.csv')} rows, "
                f"`deadlines.csv` {_rows(folder / 'deadlines.csv')} rows. Folder: `institutions/{folder.name}/`.",
                "",
                "| id | title | layer | lang | retrieved | term | source |",
                "|---|---|---|---|---|---|---|"]
        for d in docs:
            m = d.meta
            out.append(f"| {_cell(Path(d.path).stem)} | {_cell(m.title)} | {m.layer} | {m.language} | "
                       f"{m.retrieved_date.isoformat()} | {_cell(m.effective_term or '')} | [{_host(m.source_url)}]({m.source_url}) |")
        out.append("")
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=str(ROOT / "institutions"))
    ap.add_argument("--out", default=str(ROOT / "docs" / "sources.md"))
    args = ap.parse_args(argv)
    text = build(Path(args.root))
    Path(args.out).write_text(text + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
