---
name: triage
description: "On explicit request in paleo-type only. Classify an issue without changing its state."
disable-model-invocation: true
---

# Triage

Read the [repository entry](../../README.md) first. Follow GOVERNING_OBJECTIVE.md and AGENTS.md at the current GitHub revision. Use the authorized GitHub connector only for repository access and GitHub CI for checks. Stop the affected action if unavailable. This method grants no authority to write, delegate, publish or change research state.

Read the issue or PR and recent discussion, resolve the controlling repository state and check reproducibility. Use the following vocabulary only for a tentative classification in chat. Preserve the distinction between an unanswered question, an actual defect and an unapproved proposal.

## Roles

Two **category** roles:

- `bug`: something is broken
- `enhancement`: new feature or improvement

Five **state** roles:

- `needs-triage`: maintainer needs to evaluate
- `needs-info`: waiting on reporter for more information
- `ready-for-agent`: fully specified, ready for an AFK agent
- `ready-for-human`: needs human implementation
- `wontfix`: will not be actioned

Report dependencies, missing evidence, actual authority and a bounded next question. No automatic transitions, labels, comments or closure.

[Adapted from Matt Pocock](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/triage/SKILL.md) · [MIT](../../LICENSE)
