from __future__ import annotations

import csv
import io
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SOURCE_PROJECT_OWNER_ADMISSION = (
    REPO
    / "engineering"
    / "evidence"
    / "decisions"
    / "source-project-owner-admission-2026-09-02.md"
)


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def evidence_links(line: str):
    """Accept only flat prose, simple code spans and standalone evidence links."""
    # Fail closed on other markup, including nested image labels and HTML.
    token = re.compile(
        r"`[^`]+`|(?<!\S)\[([^\[\]<>\\]+)\]\(([^()\s<>\\]+)\)"
        r"|[^`\[\]<>!\\|]+"
    )
    links = []
    pos = 0
    while pos < len(line):
        match = token.match(line, pos)
        if not match:
            return []
        if match[1] is not None:
            links.append((match[1], match[2]))
        pos = match.end()
    return links


def physical_rows(text: str):
    """Count every physical line before skipping blank rows."""
    reader = csv.reader(io.StringIO(text, newline=""), delimiter="\t", quoting=csv.QUOTE_NONE)
    header = next(reader)
    for number, fields in enumerate(reader, 2):
        if fields:
            yield number, dict(zip(header, fields, strict=True))


class G4008PropagationTests(unittest.TestCase):
    """Compare reported addresses, without treating a transcription as an image check."""

    project = REPO / "projects" / "ega-reg-ii-5-knau"

    def setUp(self) -> None:
        self.reg4 = REPO / "projects" / "ega-reg-ii-4-bd-ii"
        self.owner = self.reg4 / "research/knau-fol306v-309r-controlled-collation.md"
        rows = [line.split("|") for line in self.owner.read_text(encoding="utf-8").splitlines()
                if line.startswith("| G4-008 |")]
        self.assertEqual(len(rows), 1, "Expected one G4-008 comparison row")

        def addresses(cell):
            parts = cell.replace("`", "").split(" **and** ")
            self.assertEqual(len(parts), 2, "Reassess the two-pair scope of #166")
            result = []
            for part in parts:
                match = re.fullmatch(r"(\d+[rv])-L(\d+)–\1-L(\d+)", part.strip())
                self.assertIsNotNone(match, part)
                folio, first, last = match.groups()
                self.assertLessEqual(int(first), int(last))
                result.append(f"{folio}-L{first}–L{last}")
            return result

        self.expected = list(zip(addresses(rows[0][2]), addresses(rows[0][3])))
        self.assertEqual(self.expected, [
            ("308r-L19–L25", "62r-L19–L25"), ("308v-L01–L06", "62v-L01–L07")
        ], "If comparison and consumers change together, reassess #166")
        self.assertNotIn("resegmentation", rows[0][4])
        control = [line.split("|")[4] for line in self.owner.read_text(encoding="utf-8").splitlines()
                   if line.startswith("| G4-006 |")]
        self.assertEqual(len(control), 1)
        self.assertIn("resegmentation", control[0])
        uses = [row for row in read_tsv(self.project / "source-uses.tsv")
                if row["use_id"] == "USE-REGII4-00000089-TEXTUAL-COMPARISON"]
        self.assertEqual(len(uses), 1)
        self.notes = uses[0]["notes"]

    def check_pairs(self, text: str, consumer: str) -> None:
        pairs = re.findall(
            r"Reg\. Ii 4 (\d+[rv]-L\d+–L\d+)(?: \(decree_\w+\))? ↔ "
            r"Reg\. Ii 5 (\d+[rv]-L\d+–L\d+)(?= and Reg\. Ii 4 |[.;](?:\s|$)|$)", text.replace("`", "")
        )
        self.assertEqual(text.count("↔"), len(pairs), f"Unparsed pairing in {consumer}")
        self.assertEqual(self.expected, pairs, f"G4-008 mismatch in {consumer}")

    def test_consumers_follow_comparison(self) -> None:
        self.assertIn("G4-008", self.notes)
        self.check_pairs(self.notes, "source-uses.tsv")
        status = (self.project / "STATUS.md").read_text(encoding="utf-8")
        heading = "#166 refined G4-008 after source-side inspection:"
        self.assertEqual(status.count(heading), 1)
        section = status.split(heading, 1)[1].strip().split("\n\n", 1)[0]
        self.check_pairs(section, "STATUS.md")

    def check_target(self, link, project, span, region, text):
        folio, first, last = re.fullmatch(r"(\d+[rv])-L(\d+)–L(\d+)", span).groups()
        start, stop = int(first), int(last)
        prefix = "-" if project == self.reg4 else "-L"
        refs = [f"{folio}{prefix}{n:02d}" for n in range(start, stop + 1)]
        label, link = link
        self.assertEqual(label.strip("`"), f"{refs[0]}–{prefix[1:]}{last}")
        path, fragment = link.split("#")
        expected = project / "transcription/first-reading" / f"{folio}.tsv"
        self.assertEqual((self.owner.parent / path).resolve(), expected.resolve())
        lo, hi = map(int, re.fullmatch(r"L(\d+)-L(\d+)", fragment).groups())
        # TSV starts with a header. Every physical row in this region must be linked.
        actual = [(i, row["line_ref"]) for i, row in physical_rows(text)
                  if row["region"] == region]
        self.assertEqual(actual, list(zip(range(lo, hi + 1), refs)))
        self.assertEqual(hi - lo + 1, len(refs))

    def test_inactive_evidence_links(self):
        for label in ("62r-L18", "`62v-L01–L07`", "308r-19–25"):
            with self.subTest(label=label):
                link = f"[{label}](leaf.tsv#L19)"
                self.assertEqual(evidence_links("see " + link), [(label, "leaf.tsv#L19")])
                for inactive in ("\\" + link, "!" + link, f"`{link}`",
                                 f"`` {link} ``", f"<!-- {link} -->", f"![ {link} ](x.png)"):
                    self.assertEqual(evidence_links("see " + inactive), [])

    def test_comparison_reaches_both_witnesses(self):
        text = self.owner.read_text(encoding="utf-8").split("### 2026-09-13 #166", 1)[1]
        section = text.split("\n### ", 1)[0].splitlines()
        for pair, regions in zip(self.expected, [("decree_h", "prose_3"), ("decree_i", "prose_1")]):
            for project, span, region in zip([self.reg4, self.project], pair, regions):
                with self.subTest(span=span):
                    bullets = [line for line in section if f"`{span}`" in line]
                    self.assertEqual(len(bullets), 1)
                    self.assertTrue(bullets[0].startswith(
                        "- Reg. Ii 4 " if project == self.reg4 else "- Reg. Ii 5 "))
                    links = evidence_links(bullets[0])
                    self.assertEqual(len(links), 1)
                    folio = span.split("-")[0]
                    path = project / "transcription/first-reading" / f"{folio}.tsv"
                    data = path.read_text(encoding="utf-8")
                    self.check_target(links[0], project, span, region, data)
                    block = [(i, row["line_ref"]) for i, row in physical_rows(data)
                             if row["region"] == region]
                    # The end addresses alone miss a duplicated inner row.
                    changed = data.replace(f"\t{block[1][1]}\t", f"\t{block[0][1]}\t", 1)
                    with self.assertRaises(AssertionError):
                        self.check_target(links[0], project, span, region, changed)
                    # An empty line shifts the GitHub target without changing any record.
                    for position, _ in block:
                        lines = data.split("\n")
                        lines.insert(position - 1, "")
                        with self.subTest(blank_before=position), self.assertRaises(AssertionError):
                            self.check_target(links[0], project, span, region, "\n".join(lines))

    def test_invalid_range_suffix_is_not_ignored(self) -> None:
        self.check_pairs(self.notes, "source-uses.tsv")
        address = self.expected[1][1]
        malformed = self.notes.replace(address, address + "–L08")
        with self.assertRaisesRegex(AssertionError, "Unparsed pairing"):
            self.check_pairs(malformed, "isolated control")

    def test_changed_endpoint_with_unchanged_summary_is_detected(self) -> None:
        self.check_pairs(self.notes, "source-uses.tsv")
        address = self.expected[1][1]
        self.assertEqual(self.notes.count(address), 1)
        start, end = address.rsplit("L", 1)
        changed = self.notes.replace(address, f"{start}L{int(end) + 1:02d}")
        self.assertIn("two aligned adjacent decree pairs", changed)
        self.assertIn("former boundary-level `resegmentation` label is superseded", changed)
        with self.assertRaisesRegex(AssertionError, "G4-008 mismatch"):
            self.check_pairs(changed, "isolated control")


class KnauReadingTests(unittest.TestCase):
    """#123 updated the witness. The earlier G4 comparison is a different question."""

    def test_dated_comparison_points_to_later_readings(self):
        base = REPO / "projects" / "ega-reg-ii-4-bd-ii"
        comparison = base / "research/knau-fol306v-309r-controlled-collation.md"
        link = "ega-reg-ii-5-knau/transcription/first-reading/63r.tsv#L5-L11"
        for path, marker in [(base / "STATUS.md", "The lower-boundary correction"),
                             (comparison, "| G4-012 |")]:
            with self.subTest(path=path):
                lines = path.read_text(encoding="utf-8").splitlines()
                selected = [line for line in lines if line.startswith(marker)]
                self.assertEqual(len(selected), 1)
                self.assertIn("2026-09-08", selected[0])
                self.assertIn(link, selected[0])
                for line in lines:
                    self.assertNotRegex(line, r"currently[^.]*Zulage\?")

        closing = [row["line_ref"] for row in read_tsv(base / "transcription/first-reading/309r.tsv")]
        boundary = f"`{closing[0]}`–`{closing[-1]}`"
        for path in (comparison, base / "STATUS.md"):
            text = path.read_text(encoding="utf-8")
            self.assertIn(boundary, text)
            self.assertNotIn("`309r-L05`", text)

    def test_one_correction_does_not_promote_its_neighbour(self):
        base = REPO / "projects" / "ega-reg-ii-5-knau"
        rows = read_tsv(base / "transcription/first-reading/62r.tsv")
        for ref, status, token in (
            ("62r-L12", "unresolved", "⟦unclear: grevendorff?⟧"),
            ("62r-L18", "working", "⟦deletion: Knawe⟧"),
        ):
            matches = [row for row in rows if row["line_ref"] == ref]
            self.assertEqual(len(matches), 1)
            self.assertEqual(matches[0]["research_status"], status)
            self.assertIn(token, matches[0]["diplomatic_reading"])
        comparison = (REPO / "projects/ega-reg-ii-4-bd-ii/research"
                      / "knau-fol306v-309r-controlled-collation.md")
        lines = comparison.read_text(encoding="utf-8").splitlines()
        pair = [line for line in lines if line.startswith("| G4-007 |")]
        self.assertEqual(len(pair), 1)
        self.assertIn("2026-09-08", pair[0])
        witness = REPO / "projects/ega-reg-ii-4-bd-ii/transcription/first-reading/308r.tsv"
        reg4 = [row["line_ref"] for row in read_tsv(witness) if row["region"] == "decree_g"]
        reg5 = [row["line_ref"] for row in rows if row["region"] == "prose_2"]
        self.assertEqual(reg4, [f"308r-{i:02d}" for i in range(11, 19)])
        self.assertEqual(reg5, [f"62r-L{i:02d}" for i in range(12, 19)])

        def comparison_cell(line):
            cells = line.split("|")
            self.assertEqual(len(cells), 7)
            self.assertEqual((cells[0], cells[-1]), ("", ""))
            for column, refs in ((2, reg4), (3, reg5)):
                self.assertEqual(cells[column].strip(), f"`{refs[0]}`–`{refs[-1]}`")
            return cells[5]

        note = comparison_cell(pair[0])
        for before, after in (("308r-18", "308r-17"), ("62r-L18", "62r-L17")):
            # Leave the individual link intact while shortening the comparison range.
            with self.subTest(end=before), self.assertRaises(AssertionError):
                comparison_cell(pair[0].replace(f"`{before}`", f"`{after}`", 1))
        with self.assertRaises(AssertionError):
            comparison_cell(pair[0].replace("[62r-L18]", "|[62r-L18]", 1))
        targets = [url for label, url in evidence_links(note) if label == "62r-L18"]
        self.assertEqual(len(targets), 1)
        target = re.fullmatch(r"([^#]+)#L(\d+)", targets[0])
        self.assertIsNotNone(target)
        path, number = target.groups()
        self.assertEqual((comparison.parent / path).resolve(),
                         (base / "transcription/first-reading/62r.tsv").resolve())
        source = (comparison.parent / path).read_text(encoding="utf-8")
        self.assertEqual([i for i, row in physical_rows(source) if row["line_ref"] == "62r-L18"],
                         [int(number)])
        self.assertNotIn("deleted word at `62r-L18` remain unresolved", pair[0])

    def test_later_working_readings_reach_the_reader(self):
        base = REPO / "projects" / "ega-reg-ii-5-knau"
        rows = read_tsv(base / "transcription/first-reading/63r.tsv")
        view = (base / "transcription/derived/61v-63r-first-reading.md").read_text(
            encoding="utf-8").splitlines()
        for ref, text in [("63r-L04", "Zulage"), ("63r-L10", "agustini / des xxxij Jhars damit")]:
            with self.subTest(ref=ref):
                source = [r for r in rows if r["line_ref"] == ref]
                self.assertEqual(len(source), 1)
                self.assertEqual(source[0]["research_status"], "working")
                self.assertEqual(source[0]["diplomatic_reading"], text)
                matches = [line for line in view if line.startswith(f"| [{ref}](")]
                self.assertEqual(len(matches), 1)
                self.assertIn(f"| {text} | Arbeitslesung |", matches[0])


class HistoricalRecoveryAssuranceTests(unittest.TestCase):
    def test_current_owner_authority_is_separate_from_retrospective_d017_claim(self) -> None:
        decisions = (REPO / "DECISIONS.md").read_text(encoding="utf-8")
        admission = SOURCE_PROJECT_OWNER_ADMISSION.read_text(encoding="utf-8")

        self.assertIn("D-017 — Project materialization and boundary are human-owner decisions", decisions)
        self.assertIn("historical decision record under authority audit", decisions)
        self.assertIn("does **not** independently prove", decisions)
        self.assertIn("D-018 — Projects are purpose-established", decisions)
        self.assertIn("accepted by explicit human owner decision on 2026-09-02", decisions)
        self.assertIn("RETROSPECTIVE AUTHORITY", admission)
        self.assertIn("CURRENT OWNER INTENT / AUTHORITY", admission)
        self.assertIn("certify historical d-017 authority retroactively", admission.lower())
        self.assertIn("must not be rewritten as proof", admission.lower())

    def test_current_project_scopes_require_owner_selection_and_do_not_promote_legacy_knau(self) -> None:
        li3 = (REPO / "projects" / "ega-reg-ii-3" / "project.yml").read_text(encoding="utf-8")
        li4 = (REPO / "projects" / "ega-reg-ii-4-bd-ii" / "project.yml").read_text(encoding="utf-8")
        li5 = (REPO / "projects" / "ega-reg-ii-5-knau" / "project.yml").read_text(encoding="utf-8")

        self.assertIn("No owner-selected active scholarly scope is currently recorded", li3)
        self.assertIn("previously inspected Knau-related sections", li3)
        self.assertIn("Owner-selected 2026-09-03", li4)
        self.assertIn("THHSTAW-EGA-REG-II-4-BD-II-STAT-VIS-00000089", li4)
        self.assertIn("fol. 306v–309r / export images 667–672", li4)
        self.assertIn("completed through #96–#99 on 2026-09-06", li4)
        self.assertIn("No owner-selected active scholarly scope is currently recorded", li4)
        self.assertIn("historical principal/comparison uses remain preserved", li4)
        self.assertIn("No owner-selected active scholarly scope is currently recorded", li5)
        self.assertIn("#166 was completed on 2026-09-13", li5)
        self.assertIn("two distinct adjacent rules", li5)
        self.assertIn("temporary parish-wood substitution/compensation", li5)
        self.assertIn("temporary use/return arrangement", li5)
        self.assertIn("former G4-008 boundary-level resegmentation framing was corrected", li5)
        self.assertIn("two written Arabic 80 occurrences remain written-sign facts", li5)
        self.assertIn("No diplomatic TSV row", li5)
        self.assertIn("No 62v-L08–L25 follow-up", li5)
        self.assertNotIn("completed and working Knau locus research remains preserved", li5)

    def test_reg_ii_3_4_5_source_hierarchy_stays_explicit(self) -> None:
        relationships = read_tsv(REPO / "corpus" / "relationships.tsv")
        part_of = {(row["subject_id"], row["object_id"]) for row in relationships if row["predicate"] == "part_of"}
        self.assertIn(("THHSTAW-EGA-REG-II-3-PROT-NEUSTADT-41R-63V", "ACT-THHSTAW-EGA-REG-II-3"), part_of)
        self.assertIn(("THHSTAW-EGA-REG-II-3-STAT-VIS-00000235", "ACT-THHSTAW-EGA-REG-II-3"), part_of)
        self.assertIn(("THHSTAW-EGA-REG-II-4-BD-II-STAT-VIS-00000089", "ACT-THHSTAW-EGA-REG-II-4-BD-II"), part_of)
        self.assertIn(("THHSTAW-EGA-REG-II-5-STAT-VIS-00000129", "ACT-THHSTAW-EGA-REG-II-5"), part_of)

        readme = (REPO / "projects" / "README.md").read_text(encoding="utf-8")
        self.assertIn("separate material Sources/witnesses", readme)
        self.assertIn("fol. 306v–309r / export images 667–672", readme)
        self.assertIn("fol. 55v–66v", readme)

    def test_legacy_diplomatic_material_is_quarantined_from_current_li5_truth(self) -> None:
        li5 = (REPO / "projects" / "ega-reg-ii-5-knau" / "STATUS.md").read_text(encoding="utf-8")
        project = (REPO / "projects" / "ega-reg-ii-5-knau" / "project.yml").read_text(encoding="utf-8")
        projects_readme = (REPO / "projects" / "README.md").read_text(encoding="utf-8")
        provenance = read_tsv(REPO / "projects" / "ega-reg-ii-5-knau" / "research" / "legacy-witness-provenance.tsv")

        self.assertIn("Legacy diplomatic material — verification/recovery only", li5)
        self.assertIn("not canonical current Reg. Ii 5 diplomatic transcription state", li5)
        self.assertIn("witness attribution unresolved or potentially mixed", li5)
        self.assertIn("Current Reg. Ii 5 diplomatic truth is owned by `transcription/first-reading/*.tsv`", li5)
        self.assertIn("Later exact-source `research/g2-*` artifacts retain only the bounded direct authority", li5)
        self.assertIn("legacy verification/recovery evidence", project)
        self.assertIn("not canonical current transcription state", project)
        self.assertIn("legacy verification/recovery evidence", projects_readme)
        self.assertIn("witness-specific scientific use requires fresh Source/File/locus verification", projects_readme)

        by_path = {row["legacy_path"]: row for row in provenance}
        self.assertNotIn("research/g2-*", by_path)
        self.assertEqual("direct-source-provenance-evidence", by_path["research/g2-baseline-provenance.md"]["current_classification"])
        self.assertEqual("direct-source-observation-evidence", by_path["research/g2-checkpoint-a-physical-inventory.md"]["current_classification"])
        self.assertEqual("source-bound-semantic-loss-evidence", by_path["research/g2-checkpoint-b-semantic-loss.md"]["current_classification"])
        self.assertEqual("source-bound-domain-review-evidence", by_path["research/g2-domain-review-checkpoint-b.md"]["current_classification"])
        self.assertTrue(all("legacy reading" not in row["allowed_use"].lower() for path, row in by_path.items() if path.startswith("research/g2-")))

    def test_method_and_migration_do_not_repromote_legacy_g2_as_li5_witness_truth(self) -> None:
        lifecycle = (REPO / "methodology" / "project-lifecycle.md").read_text(encoding="utf-8")
        self.assertIn("verification/recovery evidence and a systems/methodology falsification fixture", lifecycle)
        self.assertIn("must each be re-established from their own canonical Source/File/locus", lifecycle)
        self.assertNotIn("The preserved Reg. Ii 5/Knau work remains valid project work", lifecycle)

        migration = read_tsv(REPO / "projects" / "ega-reg-ii-5-knau" / "research" / "project-source-migration.tsv")
        by_id = {row["fixture_id"]: row for row in migration}
        ambiguous_ids = {
            "TRANS-132", "TRANS-133", "TRANS-134", "TRANS-135",
            "APPARATUS-001", "LEXICON-001", "NUM-IJ", "NUM-1", "NUM-80",
            "NUM-VIERTEL", "NUM-GROSCH", "NUM-PFENNIG",
            "NUM-W1", "NUM-W2", "NUM-W3", "NUM-W4", "NUM-W5", "NUM-W6",
        }
        for fixture_id in ambiguous_ids:
            row = by_id[fixture_id]
            self.assertIn("legacy-witness-provenance.tsv", row["target_location"])
            self.assertEqual("reclassified-2026-09-02", row["status"])
            self.assertNotIn("Reg. Ii 5 internal source-specific scholarly work", row["target_location"])

        c2 = by_id["NUM-C2"]
        self.assertIn("USE-REGII3-00000235-NOTATION-CONTROL", c2["target_location"])
        self.assertEqual("preserved-linked-2026-09-02", c2["status"])

        inspection = by_id["INSPECTION-STATUS-001"]
        self.assertEqual("corrected-2026-09-02", inspection["status"])
        self.assertIn("partially-transcribed to images-inspected", inspection["loss_test"])

        sources = read_tsv(REPO / "corpus" / "sources.tsv")
        li5_source = next(row for row in sources if row["source_id"] == "THHSTAW-EGA-REG-II-5-STAT-VIS-00000129")
        self.assertEqual("images-inspected", li5_source["inspection_status"])

    def test_removed_source_unit_work_state_remains_visible_without_restoring_wrappers(self) -> None:
        li3 = (REPO / "projects" / "ega-reg-ii-3" / "STATUS.md").read_text(encoding="utf-8")
        li4 = (REPO / "projects" / "ega-reg-ii-4-bd-ii" / "STATUS.md").read_text(encoding="utf-8")
        li5 = (REPO / "projects" / "ega-reg-ii-5-knau" / "STATUS.md").read_text(encoding="utf-8")
        projects_readme = (REPO / "projects" / "README.md").read_text(encoding="utf-8")

        self.assertIn("699fa6eada61db483dfca950193412715d9603a5", li3)
        self.assertIn("not activated for full diplomatic transcription", li3)
        self.assertIn("no detailed page/folio crosswalk", li3)
        self.assertIn("Knaw Kirch Einkommen", li3)
        self.assertIn("fol. 304r / export image 625", li3)

        self.assertIn("699fa6eada61db483dfca950193412715d9603a5", li4)
        self.assertIn("not activated for source-wide work", li4)
        self.assertIn("independent reading", li4)

        self.assertIn("251ce9ed39e04bb852e0232dbcce21c68bd4c3a7", li5)
        self.assertIn("08c08bd6f90635210fbeff3f2d19cd0a485cc0b9", li5)
        self.assertIn("699fa6eada61db483dfca950193412715d9603a5", li5)
        self.assertIn("Current Reg. Ii 5 diplomatic truth is owned by `transcription/first-reading/*.tsv`", li5)
        self.assertIn("xxxij", li5)
        self.assertIn("#165 — analysis-unit reconciliation", li5)
        self.assertIn("#166 — relation/function adjudication", li5)
        self.assertIn("complete at current evidence level", li5)
        self.assertIn("two separately initialled adjacent paragraphs/decrees", li5)
        self.assertIn("SCHOLARLY DELTA", li5)
        self.assertIn("BOUNDED SCHOLARLY EVIDENCE CEILING", li5)
        self.assertIn("No owner-selected next scholarly action is currently recorded", li5)
        self.assertIn("former G4-008 boundary-level `resegmentation` label is superseded", li5)
        self.assertIn("research/source-understanding-synthesis-61v-63r.md", li5)

        self.assertIn("source-unit", projects_readme.lower())
        self.assertIn("STATUS", projects_readme)

    def test_recovery_checkpoint_is_compare_boundary_not_rollback_truth(self) -> None:
        admission = SOURCE_PROJECT_OWNER_ADMISSION.read_text(encoding="utf-8")
        self.assertIn("e8a7235bff875bf2c191c96c41638c4095f7ec76", admission)
        self.assertIn("not a baseline-truth or rollback anchor", admission)

    def test_reg_ii_5_file_coverage_and_source_crosswalk_boundary_remain_distinct(self) -> None:
        files = read_tsv(REPO / "corpus" / "files.tsv")
        parent = next(row for row in files if row["file_id"] == "FILE-REG-II-5-00000129-EXCERPT")
        self.assertIn("120-143", parent["filename"])

        crosswalk = read_tsv(
            REPO / "corpus" / "source-data" / "THHSTAW-EGA-REG-II-5-STAT-VIS-00000129" / "crosswalk.tsv"
        )
        export_images = [int(row["export_image"]) for row in crosswalk if row.get("export_image", "").isdigit()]
        self.assertEqual(120, min(export_images))
        self.assertEqual(142, max(export_images))
        self.assertNotIn(143, export_images)

        admission = SOURCE_PROJECT_OWNER_ADMISSION.read_text(encoding="utf-8")
        self.assertIn("File covers export images 120–143", admission)
        self.assertIn("canonical Source crosswalk maps 120–142", admission)
        self.assertIn("image 143 / fol. 67r is adjacent File context outside the Source boundary", admission)

    def test_role_and_relevance_cleanup_occurs_only_with_loss_checked_target_mapping(self) -> None:
        self.assertFalse((REPO / "projects" / "ega-reg-ii-5-knau" / "sources" / "sources.tsv").exists())

        uses = read_tsv(REPO / "projects" / "ega-reg-ii-5-knau" / "source-uses.tsv")
        self.assertEqual(
            {"principal", "textual-comparison", "notation-control", "historical-context"},
            {row["research_function"] for row in uses},
        )
        by_function = {row["research_function"]: row for row in uses}
        self.assertEqual("historical", by_function["principal"]["status"])
        self.assertEqual("fol. 61v–63r", by_function["principal"]["relevant_locus"])
        self.assertIn("#123 completed 2026-09-12", by_function["principal"]["evidence_basis"])
        self.assertIn("Human Owner selected bounded relation/function research #166", by_function["principal"]["evidence_basis"])
        self.assertIn("#166 completed 2026-09-13", by_function["principal"]["evidence_basis"])
        self.assertIn("two distinct adjacent rules", by_function["principal"]["notes"])
        self.assertIn("temporary parish-wood substitution/compensation", by_function["principal"]["notes"])
        self.assertIn("No owner-selected active scholarly scope is currently recorded", by_function["principal"]["notes"])
        self.assertEqual("historical", by_function["textual-comparison"]["status"])
        self.assertIn("two aligned adjacent decree pairs", by_function["textual-comparison"]["notes"])
        self.assertIn("former boundary-level `resegmentation` label is superseded", by_function["textual-comparison"]["notes"])
        self.assertEqual("historical", by_function["notation-control"]["status"])
        self.assertEqual("historical", by_function["historical-context"]["status"])
        self.assertTrue(all("loss-checked migration 2026-09-02" in row["evidence_basis"] for row in uses))

        evidence = read_tsv(REPO / "projects" / "ega-reg-ii-5-knau" / "research" / "use-evidence.tsv")
        self.assertEqual(4, len(evidence))
        by_evidence = {row["evidence_id"]: row for row in evidence}
        principal_evidence = by_evidence["EVID-REGII5-00000129-PRINCIPAL"]
        self.assertEqual("historical", principal_evidence["status"])
        self.assertIn("#123 completed 2026-09-12", principal_evidence["evidence_basis"])
        self.assertIn("reactivated for Human-Owner-selected #166", principal_evidence["evidence_basis"])
        self.assertIn("#166 completed 2026-09-13", principal_evidence["evidence_basis"])
        self.assertIn("matched canonical SHA-256", principal_evidence["notes"])
        self.assertIn("two distinct adjacent rules/decrees", principal_evidence["notes"])
        self.assertIn("No diplomatic TSV row changed", principal_evidence["notes"])
        self.assertEqual("historical", by_evidence["EVID-REGII4-00000089-TEXTUAL-COMPARISON"]["status"])
        self.assertIn("two aligned decree pairs", by_evidence["EVID-REGII4-00000089-TEXTUAL-COMPARISON"]["notes"])
        self.assertEqual("historical", by_evidence["EVID-REGII3-00000235-NOTATION-CONTROL"]["status"])
        self.assertEqual("historical", by_evidence["EVID-REGII3-NEUSTADT-HISTORICAL-CONTEXT"]["status"])

        sources = read_tsv(REPO / "corpus" / "sources.tsv")
        self.assertTrue(all(not row.get("relevance") for row in sources))
        self.assertTrue(all(row.get("inspection_status") for row in sources))

        migration = read_tsv(REPO / "projects" / "ega-reg-ii-5-knau" / "research" / "project-source-migration.tsv")
        relevance = [row for row in migration if row["fixture_id"].startswith("CORPUS-REL-")]
        self.assertEqual(7, len(relevance))
        self.assertTrue(all(row["transformation"] == "remove-after-loss-checked-migration" for row in relevance))


if __name__ == "__main__":
    unittest.main()
