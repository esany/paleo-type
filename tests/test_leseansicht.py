import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from leseansicht import REG_II_4, REG_II_5, difference, reading_table, render


class LeseansichtTests(unittest.TestCase):
    def test_reg_ii_4_ist_aktuell(self):
        diff = difference(ROOT / REG_II_4.path, render(ROOT, REG_II_4))
        if diff:
            self.fail(diff)

    def test_reg_ii_4_zeigt_auch_bei_glattem_text_die_restalternative(self):
        view = (ROOT / REG_II_4.path).read_text(encoding="utf-8")
        self.assertIn("## fol. 307r / image 668", view)
        self.assertIn("| [307r-07](../first-reading/307r.tsv#L8) | Kirchhauß zů paren, "
                      "| Arbeitslesung | paren\\|parem |", view)
        self.assertEqual(117, sum(line.startswith("| [") for line in view.splitlines()))

    def test_reg_ii_4_reagiert_auf_stand_und_alternative_im_lesetext(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            view = replace(REG_II_4, path=Path("derived/test.md"), folios=("308r",),
                           crosswalk=Path("bilder.tsv"))
            (root / view.crosswalk).write_text("archival_folio\texport_image\n308r\t670\n",
                                                encoding="utf-8")
            source = root / "first-reading/308r.tsv"
            source.parent.mkdir()
            for status, other, label in (("working", "B", "Arbeitslesung"),
                                         ("unresolved", "B", "Offen"),
                                         ("working", "C", "Arbeitslesung")):
                with self.subTest(status=status, other=other):
                    source.write_text(
                        "reading_order\tline_ref\tdiplomatic_reading\tresearch_status\talternatives\n"
                        f"1\t308r-01\tA\t{status}\tA|{other}\n", encoding="utf-8")
                    self.assertIn(f"| [308r-01](../first-reading/308r.tsv#L2) | A | {label} "
                                  f"| A\\|{other} |", render(root, view))

    def test_spur_und_wortlaut_bleiben_getrennt(self):
        row = dict(line_ref="A", diplomatic_reading="wachs", research_status="working",
                   alternatives="wachß|wachs")
        for mark, hint in (
            ("unclear_span", ""),
            ("possible_deletion_or_entry_flourish", "<br>Streichung oder Zierstrich?"),
            ("possible_cancellation_or_entry_mark", "<br>Streichung oder Markierung des Eintrags?"),
            ("overwriting_or_heavy_overlap", "<br>Überschreibung oder starke Überlagerung?"),
        ):
            with self.subTest(mark=mark):
                row["source_phenomena"] = "main_entry|" + mark
                self.assertEqual(reading_table("306v", [(20, row)])[-1],
                                 "| [A](../first-reading/306v.tsv#L20) | wachs | "
                                 f"Arbeitslesung{hint} | wachß\\|wachs |")

    def test_vergleich_uebertraegt_nur_den_belegten_anfang(self):
        lines = (ROOT / REG_II_4.path).read_text(encoding="utf-8").splitlines()
        for ref, hint in (("306v-19", "Streichung oder Zierstrich?"),
                          ("307r-04", "Streichung oder Markierung des Eintrags?")):
            matches = [line for line in lines if line.startswith(f"| [{ref}]")]
            self.assertEqual(len(matches), 1)
            self.assertIn(f"| Arbeitslesung<br>{hint} |", matches[0])
        target, = (line for line in lines if line.startswith("| [307v-16]"))
        self.assertIn("(../first-reading/307v.tsv#L17)", target)
        self.assertIn("⟦unclear: p…⟧", target)
        self.assertIn("| Offen |", target)
        self.assertNotIn("paren", target)
        self.assertNotIn("parem", target)

    def test_vergleichswoerter_und_grenze_des_hinweises(self):
        note = REG_II_4.folio_notes["307r"]
        self.assertIn("(../first-reading/307v.tsv#L21-L22)", note)
        source = (ROOT / REG_II_4.path).parents[1] / "first-reading/307v.tsv"
        rows = [line.split("\t") for line in source.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(["307v-20", "307v-21"], [row[2] for row in rows[20:22]])
        self.assertIn("dem", rows[20][1].split())
        self.assertIn("knawen", rows[21][1].replace(",", "").split())
        self.assertIn("reicht der Befund nicht", note)
        self.assertNotRegex(note.casefold(), r"\bpare[nm]\b")

    def test_readme_fuehrt_zu_beiden_abschnitten_des_blattwechsels(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        view = (ROOT / REG_II_5.path).read_text(encoding="utf-8").splitlines()
        for folio, start, first in (("62r", 61, 19), ("62v", 73, 1)):
            label = f"Blatt {folio}, Zeilen {first}–{first + 6}"
            target = f"{REG_II_5.path.as_posix()}#L{start}-L{start + 6}"
            self.assertEqual(readme.count(f"[{label}]({target})"), 1)
            for offset in range(7):
                self.assertTrue(view[start - 1 + offset].startswith(
                    f"| [{folio}-L{first + offset:02d}]("))

    def test_reg_ii_5_ist_aktuell(self):
        diff = difference(ROOT / REG_II_5.path, render(ROOT, REG_II_5))
        if diff:
            self.fail(diff)

    def test_geaenderte_tsv_zeile_macht_ansicht_wieder_veraltet(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            view = replace(REG_II_5, path=Path("derived/test.md"), folios=("61v",))
            source = root / "first-reading/61v.tsv"
            source.parent.mkdir()
            rows = ("reading_order\tline_ref\tdiplomatic_reading\tresearch_status\talternatives\n"
                    "2\tB\tzwei\tworking\tzwei|zwo\n"
                    "1\tA\t⟦unclear⟧\tunresolved\t\n")
            source.write_text(rows, encoding="utf-8")
            output = root / view.path
            output.parent.mkdir()
            expected = render(root, view)
            self.assertIn("| [A](../first-reading/61v.tsv#L3) | ⟦unclear⟧ | Offen |  |\n"
                          "| [B](../first-reading/61v.tsv#L2) | zwei | Arbeitslesung | zwei\\|zwo |",
                          expected)
            output.write_text(expected, encoding="utf-8")
            self.assertEqual("", difference(output, render(root, view)))

            source.write_text(rows.replace("⟦unclear⟧", "⟦unclear: a?⟧"), encoding="utf-8")
            diff = difference(output, render(root, view))
            self.assertIn("-| [A](../first-reading/61v.tsv#L3) | ⟦unclear⟧", diff)
            self.assertIn("+| [A](../first-reading/61v.tsv#L3) | ⟦unclear: a?⟧", diff)

            source.write_text(rows.replace("working", "observed"), encoding="utf-8")
            self.assertIn("| zwei | Beobachtet |", difference(output, render(root, view)))
            source.write_text(rows.replace("working", "unknown"), encoding="utf-8")
            with self.assertRaises(KeyError):
                render(root, view)
