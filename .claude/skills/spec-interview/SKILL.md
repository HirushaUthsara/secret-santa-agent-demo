---
name: spec-interview
description: Interviews you about a new feature until it could write the spec, then adds the new rules to SPEC.md after you approve them. Use before drafting tests or writing code.
argument-hint: "[the feature in a few words]"
disable-model-invocation: true
---

Interview me until you could write the spec for this feature, then write it to SPEC.md: $ARGUMENTS

Before you ask anything, read `SPEC.md` and `backend/CLAUDE.md`, so you don't ask what they already answer.

How to interview:
- Ask one question at a time, and wait for my answer.
- Ask about what I haven't pinned down yet: edge cases, what the app should refuse and why, and how the feature plugs into the code and the API.
- Stop when the answers add up to rules that a test could check.

How to write the spec:
- Show me the new rules first. Write them to `SPEC.md` only after I say yes.
- Add them at the end of `SPEC.md` under `## New: <feature>`, numbered after the last existing rule. Each rule is one plain sentence that a test can check.
- Under the rules, add a short "How it plugs in" list: the function signature, the API change, and what stays the same.
- Don't change the existing rules. Don't write tests or app code: the test-writer agent and the builder do that next.
