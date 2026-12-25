---
name: diagnosing-bugs
description: "On explicit request in paleo-type only. Diagnose hard bugs and regressions."
disable-model-invocation: true
---

# Diagnosing Bugs

Read the [repository entry](../../README.md) first. Follow GOVERNING_OBJECTIVE.md and AGENTS.md at the current GitHub revision. Use the authorized GitHub connector only for repository access and GitHub CI for checks. Stop the affected action if unavailable. This method grants no authority to write, delegate, publish or change research state.

Define the user-visible failure. Redact sensitive details. Choose a discriminating fixture at the public boundary and obtain an authorized GitHub check. If execution is unavailable, state which prediction remains untested.

## Phase 2: Reproduce + minimise

Run the loop. Watch it go red as the bug appears.

Confirm:

- [ ] The loop produces the failure mode the **user** described, not a different failure that happens to be nearby. Wrong bug = wrong fix.
- [ ] The failure is reproducible across multiple runs (or, for non-deterministic bugs, reproducible at a high enough rate to debug against).
- [ ] You have captured the exact symptom (error message, wrong output, slow timing) so later phases can verify the fix actually addresses it.

### Minimise

Once it's red, shrink the repro to the **smallest scenario that still goes red**. Cut inputs, callers, config, data, and steps **one at a time**, re-running the loop after each cut, and keep only what's load-bearing for the failure.

Why bother: a minimal repro shrinks the hypothesis space in Phase 3 (fewer moving parts left to suspect) and becomes the clean regression test in Phase 5.

Done when **every remaining element is load-bearing**: removing any one of them makes the loop go green.

Do not proceed until you have reproduced **and** minimised.

## Phase 3: Hypothesise

Generate **3–5 ranked hypotheses** before testing any of them. Single-hypothesis generation anchors on the first plausible idea.

Each hypothesis must be **falsifiable**: state the prediction it makes.

> Format: "If <X> is the cause, then <changing Y> will make the bug disappear / <changing Z> will make it worse."

If you cannot state the prediction, the hypothesis is a vibe: discard or sharpen it.

**Show the ranked list to the user before testing.** They often have domain knowledge that re-ranks instantly ("we just deployed a change to #3"), or know hypotheses they've already ruled out. Cheap checkpoint, big time saver. Don't block on it; proceed with your ranking if the user is AFK.

Test one prediction at a time through the authorized interface. Preserve the failing case, fix the cause within scope, and check both the regression and the original scenario. Remove only your temporary instrumentation. Report contrary evidence.

[Adapted from Matt Pocock](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/diagnosing-bugs/SKILL.md) · [MIT](../../LICENSE)
