import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from leseansicht import REG_II_4, REG_II_5, difference, render


class LeseansichtTests(unittest.TestCase):
    def test_reg_ii_4_ist_aktuell(self):
        diff = difference(ROOT / REG_II_4.path, render(ROOT, REG_II_4))
        if diff:
            self.fail(diff)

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
