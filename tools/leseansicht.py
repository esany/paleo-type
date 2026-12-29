"""Die beiden Knauer Leseansichten prüfen oder mit --schreiben aus den TSVs erzeugen."""

import argparse
import csv
import hashlib
import io
from dataclasses import dataclass, field
from difflib import unified_diff
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class View:
    path: Path
    folios: tuple[str, ...]
    intro: str
    line_format: str | None
    crosswalk: Path | None = None
    folio_notes: dict[str, str] = field(default_factory=dict)


REG_II_4 = View(
    Path("projects/ega-reg-ii-4-bd-ii/transcription/derived/knau-fol306v-309r-first-reading.md"),
    ("306v", "307r", "307v", "308r", "308v", "309r"),
    """# Knau · Reg. Ii 4, Band II

Landesarchiv Thüringen – Hauptstaatsarchiv Weimar, Ernestinisches Gesamtarchiv, **Reg. Ii 4, Bd. II, Bl. 306v–309r** · [Projektstand](../../STATUS.md) · [Quellennachweis](../../source-uses.tsv)

Die Zeilennummer führt zur [Transkription](../README.md), aus der diese Ansicht entsteht. **Beobachtet** gibt den erfassten Befund wieder. Eine **Arbeitslesung** bleibt vorläufig. **Offen** kann schon eine einzelne Stelle betreffen. Auch ein flüssig lesbarer Name kann mehrere Schreibweisen zulassen. Der senkrechte Strich trennt Alternativen. Ein leeres Feld bedeutet keine Gewissheit.

Die Schreibung bleibt erhalten. `⟦unclear⟧` kennzeichnet unklare Schrift. Fragezeichen unter dem Lesestatus betreffen Spuren in der Handschrift. Ob ein Eintrag gestrichen wurde, kann offen sein, auch wenn man das Wort lesen kann. Weitere Hinweise stehen in der verlinkten Zeile. Beim Vergleich mit einer zweiten Handschrift gilt jede Lesung nur für ihren eigenen Textzeugen.
""",
    None,
    Path("corpus/source-data/THHSTAW-EGA-REG-II-4-BD-II-STAT-VIS-00000089/crosswalk.tsv"),
    folio_notes={"307r": """**Wie weit hilft der Vergleich?** In Zeile 7 geht es um den letzten Buchstaben. Der [Vergleich vom 6. September](https://github.com/esany/paleo-type/blob/0b7dd175047632f94643b2bb40ff2ec23cf9cfd4/projects/ega-reg-ii-4-bd-ii/research/knau-fol306v-309r-g3-adjudication.tsv#L18) spricht für einen einzelnen Schlussbogen wie bei „knawen“. Das „m“ in „dem“ ist breiter und hat mehrere Striche. Beide [Vergleichswörter stehen auf der Rückseite](../first-reading/307v.tsv#L21-L22). Die zweite Lesemöglichkeit bleibt in der Tabelle sichtbar.

Auf der Rückseite war in [Zeile 16 zunächst p oder b unsicher](https://github.com/esany/paleo-type/blob/cb06de080d4df0c79ac0cde358b07947277684c1/projects/ega-reg-ii-4-bd-ii/transcription/first-reading/307v.tsv#L17). Die Schlinge unter der Zeile spricht laut [Nachprüfung](https://github.com/esany/paleo-type/blob/0b7dd175047632f94643b2bb40ff2ec23cf9cfd4/projects/ega-reg-ii-4-bd-ii/research/knau-fol306v-309r-g3-adjudication.tsv#L25) für ein p wie hier in Zeile 7, 11 und 15. Das hilft beim Anfang. Für den [übrigen Namen](#fol-307v--image-669) reicht der Befund nicht."""},
)
REG_II_5 = View(
    Path("projects/ega-reg-ii-5-knau/transcription/derived/61v-63r-first-reading.md"),
    ("61v", "62r", "62v", "63r"),
    """# Knau · Visitation im Amt Ziegenrück

Landesarchiv Thüringen – Hauptstaatsarchiv Weimar, Ernestinisches Gesamtarchiv, **Reg. Ii 5, Bl. 61v–63r** · [Projektstand](../../STATUS.md) · [Quellennachweis](../../source-uses.tsv)

Die Zeilennummer führt zur Transkription mit Begründung. **Beobachtet** gibt den erfassten Befund wieder. **Arbeitslesung** ist vorläufig. **Offen** kann schon eine einzelne Stelle der Zeile betreffen. Das Alternativenfeld kann die Lesung wiederholen. Ein leeres Feld bedeutet keine Gewissheit.

Die Schreibweise bleibt erhalten. `⟦unclear⟧` markiert unklare Schrift, `⟦illegible⟧` unleserliche Stellen und `⟦deletion: …⟧` gestrichenen Text. Änderungen erfolgen in den [Transkriptionen](../README.md). Diese Ansicht wird daraus erzeugt.
""",
    None,
    folio_notes={"62r": """Was sollen die Bauern dem Pfarrer jährlich geben? In den Zeilen 12 bis 18 steht eine Regelung für den Fall, dass Land an Bauern überlassen wird. Zwei Stellen zeigen, wie weit sich der Wortlaut lesen lässt.

- **Zeile 12** · Die Schreibweise des Namens nach „wolff von“ bleibt [auch nach dem Vergleich von sechs Stellen offen](../../research/internal-comparanda-relecture-61v-63r.md#L94-L128).
- **Zeile 18** · Das Wort nach „zu“ ist gestrichen (`deletion`). [Der Vergleich der Buchstaben](../../research/internal-comparanda-relecture-61v-63r.md#L381-L404) stützt die vorläufige Lesung „Knawe“. Die Streichung bleibt sichtbar."""},
)


STATUS = {
    "observed": "Beobachtet", "working": "Arbeitslesung", "unresolved": "Offen",
    "variant": "Variante", "rejected": "Verworfen",
}


EINGRIFFE = {
    "possible_deletion_or_entry_flourish": "Streichung oder Zierstrich?",
    "possible_cancellation_or_entry_mark": "Streichung oder Markierung des Eintrags?",
    "overwriting_or_heavy_overlap": "Überschreibung oder starke Überlagerung?",
}


def table_cell(text: str) -> str:
    return text.replace("\\", "\\\\").replace("|", "\\|")


def reading_table(folio: str, ordered) -> list[str]:
    lines = ["| Zeile | Diplomatische Lesung | Stand | Alternativenfeld |", "|---|---|---|---|"]
    for number, row in ordered:
        ref = row["line_ref"]
        reading = table_cell(row["diplomatic_reading"])
        status = STATUS[row["research_status"]]
        # Der Befund gehört weder in den Wortlaut noch in die Lesungsvarianten.
        for mark in row.get("source_phenomena", "").split("|"):
            if mark in EINGRIFFE:
                status += "<br>" + EINGRIFFE[mark]
        alternatives = table_cell(row["alternatives"])
        link = f"[{ref}](../first-reading/{folio}.tsv#L{number})"
        lines.append(f"| {link} | {reading} | {status} | {alternatives} |")
    return lines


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
        # Die Belegzeile folgt der Datei, auch wenn reading_order davon abweicht.
        numbered = ((rows.line_num, row) for row in rows)
        ordered = sorted(numbered, key=lambda entry: int(entry[1]["reading_order"]))
        heading = f"## fol. {folio}"
        if view.crosswalk:
            heading += f" / image {images[folio]}"
            header = f"blob {len(data)}\0".encode("ascii")
            oid = hashlib.sha1(header + data, usedforsecurity=False).hexdigest()
            blobs.append(f"- `{path.name}` — `{oid}`")
        if view.line_format is None:
            lines = reading_table(folio, ordered)
        else:
            lines = [view.line_format.format_map(row) for _, row in ordered]
        if folio in view.folio_notes:
            lines = [view.folio_notes[folio], "", *lines]
        sections.append("\n".join([heading, "", *lines]))

    if blobs:
        sections.insert(0, "\n".join(["Dateistände der Transkriptionen (Git-Blobs)", *blobs]))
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
