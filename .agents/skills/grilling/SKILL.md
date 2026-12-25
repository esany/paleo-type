---
name: grilling
description: "On explicit request in paleo-type only. Stress-test thinking a round of questions at a time."
disable-model-invocation: true
---

# Grilling

Read the [repository entry](../../README.md) first. Follow GOVERNING_OBJECTIVE.md and AGENTS.md at the current GitHub revision. Use the authorized GitHub connector only for repository access and GitHub CI for checks. Stop the affected action if unavailable. This method grants no authority to write, delegate, publish or change research state.

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Resolve accessible facts through GitHub. Ask only for remaining owner decisions. Refer unresolved scholarly judgements to the proper discipline. Stop when the scoped decisions are clear or the next question depends on unavailable evidence.

[Adapted from Matt Pocock](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/grilling/SKILL.md) · [MIT](../../LICENSE)
