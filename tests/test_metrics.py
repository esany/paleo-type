"""S0 (#353): label-only evidence freeze and honest derived measures."""
import os
import unittest
from unittest.mock import call, patch

from tools import metrics


class EvidenceFreezeTests(unittest.TestCase):
    def setUp(self):
        self.path = "engineering/evidence/research/forbidden-test.md"

    def test_new_path_fails_without_label(self):
        added = metrics.new_evidence_files({"README.md"}, {"README.md", self.path})
        self.assertEqual(added, [self.path])
        with self.assertRaisesRegex(metrics.GuardFailure, "ohne Label"):
            metrics.guard_evidence(added, set())

    def test_label_alone_passes_without_body_or_reason(self):
        metrics.guard_evidence([self.path], {metrics.LABEL})

    def test_existing_file_changes_are_not_new(self):
        self.assertEqual(metrics.new_evidence_files({self.path}, {self.path}), [])
        metrics.guard_evidence([], set())

    def test_archive_move_without_label_is_allowed(self):
        old = "engineering/evidence/audits/existing.md"
        new = "engineering/archive/existing.md"
        added = metrics.new_evidence_files({old}, {new})
        self.assertEqual(added, [])
        metrics.guard_evidence(added, set())

    def test_renamed_path_into_evidence_is_new(self):
        self.assertEqual(
            metrics.new_evidence_files({"somewhere/old.md"}, {self.path}),
            [self.path],
        )

    def test_label_spelling_must_match(self):
        with self.assertRaises(metrics.GuardFailure):
            metrics.guard_evidence([self.path], {"Verfahren-Ausnahme"})

    def test_growth_has_no_guard(self):
        self.assertFalse(hasattr(metrics, "guard_growth"))

    def test_unclassified_issues_not_guessed_from_title(self):
        issues = [
            {"title": "[AUDIT] ambiguous", "labels": []},
            {"title": "A", "labels": [{"name": "Forschung"}]},
            {"title": "B", "labels": [{"name": "bereich:Technik"}]},
            {"title": "C", "labels": [{"name": "Technik"}, {"name": "Forschung"}]},
            {"title": "PR", "pull_request": {"url": "somewhere"}, "labels": []},
        ]
        self.assertEqual(
            metrics.issue_counts(issues),
            {"Forschung": 1, "Technik": 1, "Verfahren": 0, "Unklassifiziert": 2},
        )

    def test_owner_rescue_label_counts_open_and_closed_issues_and_prs(self):
        tagged = [{"name": metrics.RESCUE_LABEL}]
        items = [
            {"state": "open", "labels": tagged},                     # issue
            {"state": "closed", "labels": tagged},                   # issue
            {"state": "open", "pull_request": {"url": "pr/1"}, "labels": tagged},
            {"state": "closed", "pull_request": {"url": "pr/2"}, "labels": tagged},
            {"state": "open", "pull_request": {"url": "pr/3"}, "labels": []},
            {"state": "closed", "labels": []},
        ]
        self.assertEqual(metrics.rescue_counts(items), {"Issues": 2, "Pull Requests": 2})

    def test_rescue_label_is_not_inferred_from_title(self):
        items = [
            {"title": "[RETTUNG] eingegriffen", "labels": []},
            {"title": "normale Arbeit", "labels": [{"name": "andere"}]},
        ]
        self.assertEqual(metrics.rescue_counts(items), {"Issues": 0, "Pull Requests": 0})

    def test_one_history_read_per_report_and_no_cross_event_reuse(self):
        labels = [{"name": "Technik"}, {"name": metrics.RESCUE_LABEL}]
        rows = [
            {"state": "open", "labels": labels},
            {"state": "closed", "labels": labels},
            {"state": "open", "pull_request": {}, "labels": labels},
        ]
        with (
            patch.object(metrics, "tracked_text_sizes", return_value=({"engineering": 12, "projects": 6}, 0)),
            patch.object(metrics, "fetch_issues", side_effect=[(rows, "ok"), ([], "ok")]) as fetch,
        ):
            first = metrics.report(None)
            self.assertEqual(fetch.call_args_list, [call("all")])
            self.assertIn("- Technik: 1", first)
            self.assertIn("- Gesamt: 3", first)
            self.assertIn("- Technik: 0", metrics.report(None))
            self.assertEqual(fetch.call_args_list, [call("all"), call("all")])

    def test_long_history_preserves_independent_open_measurement(self):
        with patch.object(metrics, "fetch_issues", side_effect=[
            (None, metrics.PAGE_LIMIT), ([{"labels": []}], "ok")
        ]) as fetch:
            opened, _, rescues, reason = metrics.live_counts()
        self.assertEqual(fetch.call_args_list, [call("all"), call("open")])
        self.assertEqual(opened["Unklassifiziert"], 1)
        self.assertIsNone(rescues)
        self.assertEqual(reason, metrics.PAGE_LIMIT)

    def test_unknown_state_is_not_a_closed_issue(self):
        with patch.object(metrics, "fetch_issues", return_value=([{"labels": []}], "ok")):
            opened, note, _, _ = metrics.live_counts()
        self.assertIsNone(opened)
        self.assertIn("Status", note)

    def test_no_api_means_not_verified_not_zero(self):
        with (
            patch.dict(os.environ, {"GITHUB_REPOSITORY": "", "GITHUB_TOKEN": ""}),
            patch.object(metrics, "tracked_text_sizes", return_value=({"engineering": 12, "projects": 6}, 0)),
        ):
            text = metrics.report(None)
        self.assertIn("Keine authentifizierte GitHub-API", text)
        self.assertIn("Rettungseingriffe", text)
        self.assertEqual(text.count("Nicht geprüft:"), 2)
        self.assertNotIn("Gesamt: 0", text)


if __name__ == "__main__":
    unittest.main()
