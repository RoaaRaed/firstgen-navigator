"""The sources inventory script: builds docs/sources.md from each document's front matter."""
import datetime as dt
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("make_sources_inventory", ROOT / "scripts" / "make_sources_inventory.py")
inv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inv)

DOC = """---
title: "Test | Page"
source_url: https://www.example.edu/aid/page
layer: {layer}
audience: [all]
retrieved_date: 2026-10-01
language: en
---

## Heading

Some text.
"""


def make_institution(root: Path, name: str, layers: list[str]) -> None:
    folder = root / name
    (folder / "kb").mkdir(parents=True)
    (folder / "config.yaml").write_text("id: x\n", encoding="utf-8")
    (folder / "programs.csv").write_text("a,b\n1,2\n3,4\n", encoding="utf-8")
    for i, layer in enumerate(layers):
        (folder / "kb" / f"doc-{i}.md").write_text(DOC.format(layer=layer), encoding="utf-8")


def test_only_folders_with_config_count(tmp_path):
    make_institution(tmp_path, "one", ["federal"])
    (tmp_path / "notes").mkdir()
    assert [p.name for p in inv.institution_folders(tmp_path)] == ["one"]


def test_build_lists_documents_and_counts(tmp_path):
    make_institution(tmp_path, "one", ["institution", "federal"])
    text = inv.build(tmp_path, today=dt.date(2026, 12, 7))
    assert "Generated 2026-12-07" in text
    assert "## one" in text
    assert "2 documents (1 federal, 1 institution)" in text
    assert "`programs.csv` 2 rows" in text and "`deadlines.csv` 0 rows" in text
    assert "Folder: `institutions/one/`" in text
    assert "[example.edu](https://www.example.edu/aid/page)" in text
    assert "Test \\| Page" in text  # a pipe in a title must not break the table
    assert text.index("| doc-1 |") < text.index("| doc-0 |")  # federal before institution


def test_rights_note_is_present(tmp_path):
    make_institution(tmp_path, "one", ["federal"])
    assert "Rights note" in inv.build(tmp_path)


def test_main_writes_the_file(tmp_path):
    make_institution(tmp_path, "one", ["state"])
    out = tmp_path / "out" / "sources.md"
    out.parent.mkdir()
    assert inv.main(["--root", str(tmp_path), "--out", str(out)]) == 0
    assert out.read_text(encoding="utf-8").startswith("# Knowledge-base sources")
