"""WK-1: local reading checks, no reclassification or research-state writes.

Contract: https://github.com/esany/Zettelkasten/blob/768d1e872a758792ebcdae24538c26512749bb4b/PLAN.md#wk-1-gemeinsamer-wissensvertrag
Only this report is inspected. GitHub binds both checks to the consumer commit.
Any change to the source requires an independent review of the local expectations.
"""
import hashlib
from pathlib import Path
import unittest

SOURCE = {
    "repo": "esany/paleo-type",
    "ref": "4f03c7bb53a18090faf81f58095dd7edbfd4460c",
    "path": "projects/ssta-20578-nr-632/research/direct-transcription-iterations-03-04-2026-10-30.md",
    "blob": "741b930eb45996b622afa2d2df3a92a0ae505fd7",
}
REPORT = Path(__file__).resolve().parents[1] / SOURCE["path"]


def project(raw):
    """Report-local projection. The pinned revision denotes historical evidence."""
    blob = hashlib.sha1(b"blob %d\0" % len(raw) + raw, usedforsecurity=False).hexdigest()
    if blob != SOURCE["blob"]:
        raise ValueError("review changed evidence before refreshing the binding")
    lines = raw.decode("utf-8").splitlines()
    common = dict(version=1, source=SOURCE.copy(), instance=SOURCE["path"],
                  alternatives=[], supersedes=None)
    if "function** of K01 was still open" not in lines[21]:
        raise ValueError("iteration 3")
    before = dict(common, id="P3", lines=[9, 22], status="open",
                  claim={"function": "offen"}, scope="102R-K01",
                  limits=["missing adjacent view"])
    if "catchword candidate" not in lines[33] or "103L-A04" not in lines[33]:
        raise ValueError("iteration 4")
    count = sum("supplicat" in line.lower() for line in lines[16:19] + lines[27:31])
    after = dict(common, id="P4", lines=[9, 34], supersedes="P3", status="hypothesis",
                 claim={"function": "Kustode als Hypothese", "main_text_occurrences": count,
                        "specialist_validated": False}, scope="102R-K01 / 103L-A04",
                 limits=["A03 and A04 uncertain", "report only"])
    if "attesting clause" not in lines[35] or "1760" not in lines[30]:
        raise ValueError("date")
    date = dict(common, id="PD", lines=[28, 42], status="reported",
                claim={"date_scope": "Attestationsklausel", "carrier_date_established": False},
                scope="16 April 1760", limits=["carrier and exemplar undated by this clause"])
    return before, after, date


class Positive(unittest.TestCase):
    def test_scoped_readings(self):
        a, b, c = project(REPORT.read_bytes())
        self.assertEqual(a["status"], "open")
        self.assertEqual(b["supersedes"], a["id"])
        self.assertEqual(b["status"], "hypothesis")
        self.assertEqual(b["claim"]["main_text_occurrences"], 1)
        self.assertFalse(b["claim"]["specialist_validated"])
        self.assertEqual(c["claim"]["date_scope"], "Attestationsklausel")

    def test_wk1_shape(self):
        for result in project(REPORT.read_bytes()):
            self.assertEqual(set(result), set("version id source lines instance status claim scope limits alternatives supersedes".split()))
            self.assertEqual(result["source"], SOURCE)
            self.assertTrue(result["limits"] and result["scope"])


class Negative(unittest.TestCase):
    def test_stale_report(self):
        with self.assertRaises(ValueError):
            project(REPORT.read_bytes() + b"\n")

    def test_no_promotion(self):
        a, b, c = project(REPORT.read_bytes())
        self.assertNotEqual(a["status"], "hypothesis")
        self.assertNotEqual(b["claim"]["main_text_occurrences"], 2)
        self.assertIs(c["claim"]["carrier_date_established"], False)


if __name__ == "__main__":
    unittest.main()
