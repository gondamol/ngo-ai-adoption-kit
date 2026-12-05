---
title: "Evaluating an AI use before we adopt it"
subtitle: "GPAK Girls · Evaluation template · Draft v0.1"
---

Use this template before an amber use becomes routine, or before GPAK pays for an AI tool. The question is not "is the tool impressive?" but "does it do this job well enough, safely, and better than what we do now?"

Keep it small. A good test uses 20 to 50 examples and takes a few days.

## 1. The use

| | |
|---|---|
| Task | *What job will the AI do? One sentence.* |
| Who asked for it | |
| Who will use it | |
| Current way of doing it | *Who does it now, how long it takes, what goes wrong* |
| Tool and account | *Name, plan, organisational account?* |
| Data it will see | *None / public / aggregate / de-identified participant-level. If participant-level: DPIA screening done? (attach)* |
| Colour under the policy | Green / Amber |

## 2. What "good enough" means, decided before testing

Write these down **before** you see any results, so the results cannot move the goalposts.

| Measure | How we measure it | Must reach |
|---|---|---|
| Accuracy | *e.g. share of outputs a reviewer accepts with no factual change* | *e.g. 90%* |
| Serious errors | *errors that would mislead a funder, harm a girl, or break the policy* | *0* |
| Time | *minutes per task, with review included, against the current way* | *e.g. at least 30% faster* |
| Language | *for translations: a fluent reviewer's rating, 1–5* | *e.g. all 4 or above* |
| Privacy | *participant information found in inputs or outputs* | *none* |

## 3. The test set

- Use real *kinds* of task, but **no participant information** unless the DPIA screening allows it. Synthetic or past aggregate examples are best.
- Include hard cases: small numbers, Dholuo or Sheng words, a sensitive topic, a question the source cannot answer.
- Keep a copy of every input and output. Record which version of the tool you used and when.

| # | Input (or where it is stored) | Hard case? | Output | Reviewer | Accepted? | Error type | Minutes |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |

## 4. Review

- At least one reviewer who knows the work and did not run the test. For translations, a fluent speaker.
- Error types: *factual*, *invented content*, *omission*, *tone or stigma*, *privacy*, *language*.
- Rate each error: **serious** (misleads, harms, breaks policy), **moderate** (needs fixing before use), **minor** (style).

## 5. Results

| Measure | Target | Result | Met? |
|---|---|---|---|
| Accuracy | | | |
| Serious errors | | | |
| Time | | | |
| Language | | | |
| Privacy | | | |

What surprised us:

What the tool did badly:

## 6. Decision

- [ ] **Adopt**, with these conditions (who may use it, for what, how outputs are checked):
- [ ] **Pilot further**, changing:
- [ ] **Do not adopt**, because:

Approved by (Director or Data Protection Lead), date. Add the use to the [approved uses register](06_approved_uses_register.md) and set a review date (no more than 12 months).

---

## Worked example (a plan, not results)

**Task:** draft the results paragraph of the quarterly donor report from GPAK's aggregate indicator table.

**Data:** aggregate only (counts and rates per county and age group), with any cell under 5 suppressed. Green under the policy, but the Director asked for an evaluation because the text goes to a funder.

**Good enough:** every number in the draft matches the table (no exceptions); a reviewer accepts at least 8 of 10 paragraphs with no factual edit; no claims about causes the data cannot show; time to a reviewed paragraph falls from about 40 minutes to under 20.

**Test set:** the last four quarters' tables, plus two made-up tables with a target missed by a small margin and a rate based on fewer than 20 girls, to see whether the draft says that the rate is unstable.

**Review:** the MEAL lead checks every number against the table, and the programme lead reads for tone and stigma (for example, "girls dropped out" against "girls were not able to continue").

**Why the number check matters:** in tests of a similar drafting tool on synthetic data, the most common problem was a correct-sounding number that was not in the table. Checking each number against its source caught these, and also removed some correct sentences. A person checking numbers is the minimum.
