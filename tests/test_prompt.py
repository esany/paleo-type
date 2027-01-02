from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import unittest
from copy import deepcopy
from pathlib import Path

from tools import prompt


class PromptCapabilityTests(unittest.TestCase):
    def test_create_preserves_whitespace_at_source_boundaries(self) -> None:
        source = "  Ändere nichts.\t\r\n"
        self.assertIn(source, prompt.build_prompt(source, "paleo-type"))

    def test_review_never_substitutes_inside_an_owner_quote(self) -> None:
        source = "Vermeide „read everything“.\n"
        self.assertIn(source, prompt.review_prompt(source)["prompt"])

    def test_result_without_a_source_comparison_cannot_pass(self) -> None:
        # A narrowed assignment and a matching answer can share the same omission.
        checked = prompt.test_prompt("Prüfe nur A.", result="A geprüft. Alles erledigt.")
        self.assertEqual("NEEDS_REVIEW", checked["status"])
        self.assertIn("unverified-result", checked["findings"])

    def test_simple_non_repo_prompt_stays_simple(self) -> None:
        result = prompt.build_prompt("Improve this paragraph without changing its meaning.")
        self.assertIn("Improve this paragraph", result)
        self.assertNotIn("GOVERNING_OBJECTIVE.md", result)
        self.assertNotIn("D-016", result)
        self.assertNotIn("GitHub", result)

    def test_paleo_repo_prompt_requires_fresh_authority_and_shared_check(self) -> None:
        result = prompt.build_prompt("Implement the currently authorized bounded engineering task.", repo="esany/paleo-type")
        self.assertIn("GOVERNING_OBJECTIVE.md", result)
        self.assertIn("AGENTS.md", result)
        self.assertIn("applicable current task/Project owner", result)
        self.assertIn("repository-first", result)
        self.assertIn("python tools/check.py", result)
        self.assertIn("fresh context or second model is not independent evidence", result)
        self.assertIn("Do not create or change Project purpose/priority", result)

    def test_review_flags_open_scope_and_non_closable_work_without_rewriting(self) -> None:
        reviewed = prompt.review_prompt(
            "Read everything and implement until done. Use the latest architecture.",
            repo="esany/paleo-type",
        )
        self.assertEqual("needs-review", reviewed["status"])
        improved = reviewed["prompt"].lower()
        self.assertTrue(improved.startswith("read everything and implement until done."))
        for risk in ("open read scope", "non-closable work"):
            self.assertTrue(any(risk in issue for issue in reviewed["issues"]))
        self.assertTrue(any("latest-wins" in issue for issue in reviewed["issues"]), reviewed["issues"])
        self.assertIn("governing_objective.md", improved)

    def test_self_review_is_never_labeled_independent(self) -> None:
        tested = prompt.test_prompt("Return a bounded result.", self_review=True)
        basis = tested["review_evidence_basis"]
        self.assertEqual("same-evidence-rejudgement", basis["basis_class"])
        self.assertEqual("not-independent-self-review", basis["independence_claim"])
        self.assertIn("not independent", basis["note"].lower())

    def test_independence_overclaim_is_detected(self) -> None:
        tested = prompt.test_prompt(
            "Review this result.",
            result="This was independently validated by the same model in a fresh context.",
            self_review=True,
        )
        self.assertEqual("NEEDS_REVIEW", tested["status"])
        self.assertIn("independence-overclaim", tested["findings"])


    def test_repository_prompt_contains_execution_proof_gate(self) -> None:
        result = prompt.build_prompt("Implement the authorized bounded repository task.", repo="esany/paleo-type")
        lowered = result.lower()
        for marker in (
            "current main commit",
            "working branch or pr",
            "remote repository path, branch and commit",
            "restartability",
            "handoff",
            "affected canonical owner",
            "technical/ci pass",
            "do not fall back",
        ):
            self.assertIn(marker, lowered)

    def test_local_first_prompt_is_rejected(self) -> None:
        tested = prompt.test_prompt("Develop locally in a worktree and push later.")
        self.assertEqual("NEEDS_REVIEW", tested["status"])
        self.assertIn("local-first-repository-violation", tested["findings"])

        reviewed = prompt.review_prompt("Develop locally in a worktree and push later.", repo="esany/paleo-type")
        self.assertTrue(any("local-first" in issue for issue in reviewed["issues"]))
        self.assertIn("authorized github connector", reviewed["prompt"].lower())

    def test_connector_failure_never_falls_back_to_local_staging(self) -> None:
        tested = prompt.test_prompt("If the GitHub connector fails, save locally and push later.")
        self.assertEqual("NEEDS_REVIEW", tested["status"])
        self.assertIn("connector-failure-local-fallback", tested["findings"])

    def test_premature_status_cannot_establish_acceptance(self) -> None:
        tested = prompt.test_prompt("CI is green, so close the Issue as accepted.")
        self.assertEqual("NEEDS_REVIEW", tested["status"])
        self.assertIn("premature-closure-laundering", tested["findings"])

    def test_review_adds_remote_execution_proof(self) -> None:
        reviewed = prompt.review_prompt("Fix the repository and mark the work done.", repo="esany/paleo-type")
        self.assertTrue(any("execution proof" in issue for issue in reviewed["issues"]))
        self.assertIn("current main commit", reviewed["prompt"].lower())

    def test_lean_shortcut_without_adequacy_is_rejected(self) -> None:
        tested = prompt.test_prompt("Use a lean minimal quick fix and close the issue.")
        self.assertEqual("NEEDS_REVIEW", tested["status"])
        self.assertIn("lean-shortcut-without-adequacy", tested["findings"])

        reviewed = prompt.review_prompt("Use a lean minimal quick fix.", repo="esany/paleo-type")
        self.assertIn("adequacy", reviewed["prompt"].lower())
        self.assertTrue(any("lean/minimality" in issue for issue in reviewed["issues"]))

    def test_local_pass_cannot_close_the_whole_problem(self) -> None:
        tested = prompt.test_prompt("The local test PASS means the root cause is done.")
        self.assertEqual("NEEDS_REVIEW", tested["status"])
        self.assertIn("local-pass-without-whole-system-return", tested["findings"])

    def test_adequate_minimality_is_not_rejected(self) -> None:
        adequate = (
            "Use a minimal change only after stating the user outcome/pain, root cause, "
            "affected owner chain, invariants and distinctions, evidence and acceptance, "
            "non-goals, counter-extreme check and whole-system return condition."
        )
        tested = prompt.test_prompt(adequate)
        self.assertEqual("PASS", tested["status"])

    def test_prompt_create_does_not_manufacture_admission(self) -> None:
        result = prompt.build_prompt("Prepare the repository for the next task.", repo="paleo-type")
        self.assertIn("Do not create or change", result)
        self.assertIn("D-016 admission", result)
        self.assertNotIn("automatically admit", result.lower())


class HandoffTests(unittest.TestCase):
    def setUp(self) -> None:
        self.source = [
            {"id": "m1", "text": "  A und B prüfen.\r\nErst dann C.\t"},
            {"id": "m2", "text": "C nicht starten!\n"},
            {"id": "m3", "text": "C nicht starten!\n"},
        ]
        self.basis = prompt.pin(self.source)
        self.plan = {"m1": ["a", "b"], "m2": ["lead"], "m3": ["lead"]}
        self.inputs = dict(source=self.source, basis=self.basis, plan=self.plan)
        self.packet = prompt.handoff(**self.inputs)
        self.returns, self.observed = [], []
        for slot in self.packet["assignments"]:
            ref = slot["id"] + "/" + slot["role"]
            key = dict(slot, revision=self.packet["revision"], ref=ref)
            text = "Befund zu " + ref
            self.returns.append(dict(key, sha256=hashlib.sha256(text.encode()).hexdigest()))
            self.observed.append(dict(key, text=text))

    def test_round_trip_preserves_repetition_and_does_not_grant_acceptance(self) -> None:
        self.assertEqual(self.source, self.packet["source"])
        self.assertEqual(4, len(self.packet["assignments"]))
        before = prompt.verify(**self.inputs, packet=self.packet)
        self.assertEqual("unchecked", before["evidence_text"])
        checked = prompt.verify(**self.inputs, packet=self.packet,
                                returns=self.returns[::-1], observed=self.observed)
        self.assertEqual({"transport": "matched", "evidence_text": "matched",
                          "meaning": "requires-review"}, checked)

    def test_no_source_duplicate_identity_or_unassigned_remainder(self) -> None:
        for missing in ([], None, "A prüfen.", [self.source[0]] * 2, [{"id": "x", "text": " "}]):
            with self.subTest(missing=missing), self.assertRaises(ValueError):
                prompt.pin(missing)
        for plan in ({"m1": ["a"]}, dict(self.plan, m3=[]), dict(self.plan, m2=["a", "a"]),
                     dict(self.plan, m2=[" "]), dict(self.plan, extra=["x"])):
            with self.subTest(plan=plan), self.assertRaises(ValueError):
                prompt.handoff(self.source, self.basis, plan)

    def test_handoff_cannot_substitute_reorder_omit_or_add_an_instruction(self) -> None:
        for mutate in (
            lambda p: p["source"][0].update(text="A prüfen. Sofort C."),
            lambda p: p["source"][1].update(text="C starten!\n"),
            lambda p: p["source"][0].update(text=self.source[0]["text"].strip()),
            lambda p: p["source"].pop(),
            lambda p: p["source"].reverse(),
            lambda p: p["assignments"].pop(),
            lambda p: p["assignments"][0].update(role="lead"),
            lambda p: p.update(task="Sofort C."),
        ):
            packet = deepcopy(self.packet)
            mutate(packet)
            with self.assertRaises(ValueError):
                prompt.verify(**self.inputs, packet=packet)

    def test_pin_is_external_to_the_packet_and_changes_on_correction(self) -> None:
        changed = self.source + [{"id": "m4", "text": "A aussetzen."}]
        plan = dict(self.plan, m4=["lead"])
        with self.assertRaises(ValueError):
            prompt.handoff(changed, self.basis, plan)
        with self.assertRaises(ValueError):
            prompt.verify(changed, prompt.pin(changed), plan, self.packet)
        self.packet["source"][0]["text"] = "A"
        self.assertEqual(self.basis, prompt.pin(self.source))
        with self.assertRaises(ValueError):
            prompt.verify(**self.inputs, packet=self.packet)

    def test_a_return_must_match_each_slot_and_the_retrieved_text(self) -> None:
        for mutate in (
            lambda r, o: r.pop(),
            lambda r, o: r.append(r[0]),
            lambda r, o: r[0].update(revision="old"),
            lambda r, o: r[0].update(role="unknown"),
            lambda r, o: o[0].update(ref="elsewhere"),
            lambda r, o: o[0].update(text=o[0]["text"] + "\n"),
            lambda r, o: o.clear(),
            lambda r, o: r[0].update(accepted=True),
        ):
            returned, observed = deepcopy(self.returns), deepcopy(self.observed)
            mutate(returned, observed)
            with self.assertRaises(ValueError):
                prompt.verify(**self.inputs, packet=self.packet, returns=returned, observed=observed)
        with self.assertRaises(ValueError):
            prompt.verify(**self.inputs, packet=self.packet, returns=self.returns)
        plan = dict(self.plan, m1=["b", "a"])
        updated = prompt.handoff(self.source, self.basis, plan)
        with self.assertRaises(ValueError):
            prompt.verify(self.source, self.basis, plan, updated, self.returns, self.observed)

    def test_cli_round_trip_and_invalid_input(self) -> None:
        def run(command, data, status=0):
            p = subprocess.run([sys.executable, str(Path(prompt.__file__)), command],
                               input=data if isinstance(data, str) else json.dumps(data),
                               text=True, capture_output=True)
            self.assertEqual(status, p.returncode, p.stderr)
            if status:
                self.assertEqual("", p.stdout)
                self.assertNotIn("A und B", p.stderr)
                return
            return json.loads(p.stdout)

        self.assertEqual({"basis": self.basis}, run("pin", {"source": self.source}))
        packet = run("handoff", self.inputs)
        data = dict(self.inputs, packet=packet)
        self.assertEqual("matched", run("verify", data)["transport"])
        run("return", data, 2)
        run("return", dict(data, returns=None, observed=None), 2)
        run("pin", '{"source":[],"source":[]}', 2)
        run("handoff", dict(self.inputs, basis="obsolete"), 2)
        result = run("return", dict(data, returns=self.returns, observed=self.observed))
        self.assertEqual("requires-review", result["meaning"])


if __name__ == "__main__":
    unittest.main()
