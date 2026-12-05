---
title: "DPIA screening for an AI use"
subtitle: "GPAK Girls · Draft v0.2"
---

Section 31 of the Data Protection Act, 2019 requires a data protection impact assessment **before** processing that "is likely to result in high risk to the rights and freedoms of a data subject". The ODPC's 2025 guidance on children's data says a DPIA is needed before processing sensitive data relating to children where it is likely to be high risk, and gives health data as an example of high-risk processing. The ODPC's *Guidance Note on Artificial Intelligence* (November 2026) goes further: an organisation should "conduct a DPIA for any such artificial intelligence system" that processes children's data, and record how the use serves the child's best interests. So at GPAK a "yes" to question 3 always means a full DPIA.

Almost all of GPAK's participant data is health data about girls, many of them children, so **any AI use that touches participant-level data, even de-identified, starts with this screening.** The screening decides whether a full DPIA is needed. It does not replace one.

## Part A. The use

| | |
|---|---|
| Use | |
| Requested by / date | |
| Tool, account and where it processes data (country) | |
| Data fields the tool will see | *list every field* |
| How the data is de-identified first | *who does it, using the de-identification checklist (Part D)* |

## Part B. Screening questions

Answer yes or no. **Any "yes" in questions 1 to 6 means a full DPIA before going ahead.**

| # | Question | Yes / No | Notes |
|---|---|---|---|
| 1 | Will the tool see information that could identify a participant, alone or combined with other information? | | |
| 2 | Does the data include health, HIV, pregnancy, sexual or family information (sensitive personal data, s.2)? | | |
| 3 | Is any participant under 18 (a child), or could be? | | |
| 4 | Will the data be processed outside Kenya, even briefly? (Sensitive data needs consent and appropriate safeguards, s.49(1); the ODPC's AI guidance note counts a request to an offshore model as a transfer and asks for a transfer risk assessment and a record of the countries.) | | |
| 5 | Will the output be used to make or influence a decision about a person (s.35)? | | |
| 6 | Will the tool interact directly with participants or guardians? | | |
| 7 | Does the vendor keep inputs, or use them to train models? | | |
| 8 | Is there a written contract with the vendor that limits use to our instructions (s.42(2))? | | |
| 9 | Did participants (and guardians, for under-18s) consent to this kind of processing, or is another lawful basis clear (s.30, s.33)? | | |
| 10 | Could we do the task without AI, or with less data? | | |

## Part C. Outcome

- [ ] **No full DPIA needed.** Only aggregate or fully anonymised data; no "yes" in 1–6. Approve as amber with the conditions below.
- [ ] **Full DPIA needed** before any processing. Note that s.31(3) requires consulting the Data Commissioner when a DPIA shows high risk that cannot be reduced, and that DPIA reports are submitted 60 days before processing (s.31(5)).
- [ ] **Do not proceed.** The risk is not worth the benefit.

Conditions:

Screened by (Data Protection Lead), date:

## Part D. De-identification checklist

Removing the name is not enough. Before any participant-level text goes near an AI tool, remove or generalise:

- [ ] names of the girl, her baby, family, partner, mentor, teachers, health workers
- [ ] phone numbers, ID and birth certificate numbers, participant codes
- [ ] village, school, church, clinic and sub-location names: replace with "[village]", "[school]"
- [ ] exact ages and dates: use age bands (13–17, 18–23) and months
- [ ] rare details that point to one girl: twins, a disability, a court case, an unusual job
- [ ] HIV status and other health details not needed for the task
- [ ] read the result as a neighbour would: could you tell who it is? If yes, keep going.

Second person check, name and date:
