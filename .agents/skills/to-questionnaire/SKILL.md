---
name: to-questionnaire
description: "On explicit request in paleo-type only. Draft questions in chat without sending them."
disable-model-invocation: true
---

# To Questionnaire

Read the [repository entry](../../README.md) first. Follow GOVERNING_OBJECTIVE.md and AGENTS.md at the current GitHub revision. Use the authorized GitHub connector only for repository access and GitHub CI for checks. Stop the affected action if unavailable. This method grants no authority to write, delegate, publish or change research state.

Resolve facts first. Draft a questionnaire in chat. Distinguish factual evidence, owner decisions and specialist questions. Do not contact a recipient.

## Document structure

Frame the document as a **discovery questionnaire**: the user lacks context, the recipient holds it. Order questions most-important-first, since async means you may only get one pass, and group them under `##` headings by theme once there are more than a handful. Write it using the template below.

<questionnaire-template>

# <Questionnaire title>

**Purpose:** why this questionnaire exists and the decision riding on it.

**From:** <the user>, **To:** <the recipient>, **How your answers will be used:** <where they go>

## Context

One paragraph orienting a recipient who wasn't in the user's head. Enough to answer well, not a page.

## How to answer

Deadline and rough effort. Partial answers and "I don't know" are useful: flag anything you're unsure of rather than skipping it.

## <Theme heading>

One `##` section per theme. Under each, its questions, most-important-first. Every question is one idea, never compound, with an answer stub directly beneath, and a one-line _why this matters_ only where the question could be misread or invite a throwaway answer.

<question-example>
### What load is the system expected to handle at launch?

_Why this matters: it decides whether we provision for burst traffic now or defer it._

>
</question-example>

## Anything else?

A closing catch-all: anything we didn't ask that we should know?

</questionnaire-template>

[Adapted from Matt Pocock](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/productivity/to-questionnaire/SKILL.md) · [MIT](../../LICENSE)
