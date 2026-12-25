---
name: improve-codebase-architecture
description: "On explicit request in paleo-type only. Find and grill architecture improvements."
disable-model-invocation: true
---

# Improve Codebase Architecture

Read the [repository entry](../../README.md) first. Follow GOVERNING_OBJECTIVE.md and AGENTS.md at the current GitHub revision. Use the authorized GitHub connector only for repository access and GitHub CI for checks. Stop the affected action if unavailable. This method grants no authority to write, delegate, publish or change research state.

Start with a named pain point or recent GitHub changes. Trace a real caller and the affected evidence chain. Use codebase-design to compare keeping the current shape with moving one responsibility behind a smaller interface.

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow**, with an interface nearly as complex as the implementation?
- Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?
- Where do tightly-coupled modules leak across their seams?
- Which parts of the codebase are untested, or hard to test through their current interface?

Apply the **deletion test** to anything you suspect is shallow: would deleting it concentrate complexity, or just move it? A "yes, concentrates" is the signal you want.

For each candidate show path, coupling, potential loss, test seam, cost and reversibility. Return the best discriminating question before any material design change.

[Adapted from Matt Pocock](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/improve-codebase-architecture/SKILL.md) · [MIT](../../LICENSE)
