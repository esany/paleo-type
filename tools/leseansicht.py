"""Die beiden Knauer Leseansichten prüfen oder mit --schreiben aus den TSVs erzeugen."""

import argparse
import csv
import hashlib
import io
from dataclasses import dataclass
from difflib import unified_diff
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class View:
    path: Path
    folios: tuple[str, ...]
    intro: str
    line_format: str
    crosswalk: Path | None = None


REG_II_4 = View(
    Path("projects/ega-reg-ii-4-bd-ii/transcription/derived/knau-fol306v-309r-first-reading.md"),
    ("306v", "307r", "307v", "308r", "308v", "309r"),
    (
        "# Derived diplomatic witness view — Reg. Ii 4 Knau, fol. 306v–309r\n"
        "\n"
        "> **Derived / non-canonical presentation.** Do not edit as transcription truth. The "
        "canonical changing first-reading data are the six folio-local TSV files under "
        "`transcription/first-reading/`; Project state remains in `STATUS.md`. This view is "
        "generated deterministically by traversing the folio files in source order and emitting "
        "only `line_ref` + `diplomatic_reading` in `reading_order`.\n"
    ),
    "**{line_ref}**  {diplomatic_reading}",
    Path("corpus/source-data/THHSTAW-EGA-REG-II-4-BD-II-STAT-VIS-00000089/crosswalk.tsv"),
)
REG_II_5 = View(
    Path("projects/ega-reg-ii-5-knau/transcription/derived/61v-63r-first-reading.md"),
    ("61v", "62r", "62v", "63r"),
    (
        "# Reg. Ii 5 fol. 61v–63r — derived diplomatic first-reading view\n"
        "\n"
        "> **Derived/rebuildable view — not a canonical text owner.** Canonical changing "
        "diplomatic observations live in `../first-reading/61v.tsv`, `62r.tsv`, `62v.tsv`, and "
        "`63r.tsv`. Rebuild this view by ordering those folio partitions as 61v → 62r → 62v → 63r, "
        "sorting each by `reading_order`, and emitting `line_ref` + `diplomatic_reading`. Do not "
        "edit this file to change a manuscript reading, research status, source phenomenon, "
        "alternative, abbreviation layer, supply, or evidence note.\n"
        "\n"
        "This view exists only so a human reviewer can traverse the current bounded Reg. Ii 5 "
        "witness basis in source order. Uncertainty/deletion/illegibility markers are carried "
        "through from the canonical TSV readings. For research status and full evidential detail, "
        "inspect the corresponding TSV row.\n"
    ),
    "- `{line_ref}` {diplomatic_reading}",
)


def render(root: Path, view: View) -> str:
    directory = (root / view.path).parents[1] / "first-reading"
    images = {}
    if view.crosswalk:
        with (root / view.crosswalk).open(encoding="utf-8", newline="") as stream:
            images = {
                row["archival_folio"]: row["export_image"]
                for row in csv.DictReader(stream, delimiter="\t")
            }

    sections = []
    blobs = []
    for folio in view.folios:
        path = directory / f"{folio}.tsv"
        data = path.read_bytes()
        stream = io.StringIO(data.decode("utf-8"), newline="")
        rows = csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)
        ordered = sorted(rows, key=lambda row: int(row["reading_order"]))
        heading = f"## fol. {folio}"
        if view.crosswalk:
            heading += f" / image {images[folio]}"
            header = f"blob {len(data)}\0".encode("ascii")
            oid = hashlib.sha1(header + data, usedforsecurity=False).hexdigest()
            blobs.append(f"- `{path.name}` — `{oid}`")
        lines = [view.line_format.format_map(row) for row in ordered]
        sections.append("\n".join([heading, "", *lines]))

    if blobs:
        sections.insert(0, "\n".join(["Source blobs used for this generation:", *blobs]))
    return view.intro + "\n" + "\n\n".join(sections) + "\n"


def difference(path: Path, expected: str) -> str:
    actual = path.read_bytes().decode("utf-8") if path.exists() else ""
    return "".join(unified_diff(
        actual.splitlines(keepends=True), expected.splitlines(keepends=True),
        fromfile=path.name, tofile="aus TSVs abgeleitet", n=0,
    ))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true", help="veraltete Leseansichten ersetzen")
    args = parser.parse_args()
    stale = False
    for view in (REG_II_4, REG_II_5):
        path = ROOT / view.path
        expected = render(ROOT, view)
        diff = difference(path, expected)
        if diff and args.schreiben:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(expected.encode("utf-8"))
            print(f"{view.path}: aktualisiert")
        elif diff:
            print(diff, end="")
            stale = True
        else:
            print(f"{view.path}: aktuell")
    return int(stale)


if __name__ == "__main__":
    raise SystemExit(main())
