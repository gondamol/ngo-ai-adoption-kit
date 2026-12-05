# AI adoption kit for a small NGO: GPAK Girls

[![Checks](https://github.com/gondamol/ngo-ai-adoption-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/gondamol/ngo-ai-adoption-kit/actions/workflows/ci.yml)

A practical, ready-to-adapt set of documents for a small Kenyan NGO that wants its staff to use AI tools without putting the people it serves at risk. It was written for [GPAK Girls](https://www.gpakgirls.org/), a Homa Bay organisation working with pregnant girls and teenage mothers aged 13 to 23. GPAK holds data about minors' health, pregnancies and HIV status, so this is about as sensitive as small-NGO data gets.

**[Case study](https://gondamol.github.io/projects/ai-applications/ngo-ai-adoption-kit/)** · **[Download the kit (PDF)](dist/GPAK_AI_adoption_kit.pdf)** · **[Staff decision guide, English and Kiswahili (PDF)](dist/staff_decision_guide.pdf)**

> **Status: draft v0.2 for review.** Prepared for GPAK's management and advisory committee; **not yet adopted**. Not legal advice. The legal points are quoted from the Data Protection Act, 2019, the ODPC's 2025 guidance on children's data and the ODPC's *Guidance Note on Artificial Intelligence* (November 2026). They must be checked by a qualified person.

## What is in it

| Document | What it is for | Who uses it |
|---|---|---|
| [AI use policy](kit/01_ai_use_policy.md) | One core rule (no participant information in AI tools unless the tool and use are approved for it), then green / amber / red uses, accounts, transparency, incidents, roles, training | Everyone; adopted by management |
| [Risk register](kit/02_risk_register.md) ([CSV](kit/02_risk_register.csv)) | 17 risks with an example each, likelihood × impact before and after controls, owner and the section of the Act | Data Protection Lead, advisory committee |
| [Staff decision guide](kit/03_staff_decision_guide.md) · [Kiswahili](kit/03b_mwongozo_wa_wafanyakazi_kiswahili.md) | Five yes/no questions and ten worked examples, on one printed page | Mentors and programme staff, on their phones |
| [Evaluation template](kit/04_evaluation_template.md) | How to test an AI use on 20–50 examples before adopting it, with "good enough" set in advance, and a worked example | Whoever proposes a new AI use |
| [DPIA screening](kit/05_dpia_screening.md) | Ten questions that decide whether an AI use needs a full data protection impact assessment, plus a de-identification checklist | Data Protection Lead |
| [Approved uses register](kit/06_approved_uses_register.md) | Tool checklist, the register of approved uses and the incident log | Data Protection Lead |
| [Legal references](kit/07_legal_references.md) | Every section of the Act the kit cites, quoted, plus open legal questions for an adviser | Management, adviser |

## The reasoning in one paragraph

Most AI tools process what you type on servers outside Kenya. Under the Data Protection Act, 2019, health data is sensitive personal data (s.2). A child's data needs a parent's or guardian's consent and must serve the child's best interests (s.33). Sensitive personal data may be processed outside Kenya **only with the person's consent and confirmation of appropriate safeguards** (s.49(1)). So a mentor pasting a girl's case note into a chat assistant to "tidy the wording" is not a small slip: it is the highest-scoring risk in the register. The policy therefore does not try to list every safe and unsafe tool. It makes one plain rule about participant information that a mentor can apply on a phone, and sends everything else through a short approval and evaluation path.

## Design choices

- **Written for the people who will use it.** Short sentences, examples from GPAK's real work (case notes, referral follow-up, SMS reminders, focus groups), a one-page guide for mentors, and a Kiswahili version. The Kiswahili version is marked as a draft translation that needs a fluent reviewer, which is the same rule the policy sets for AI translations.
- **Honest about the law.** Each legal statement is quoted from the Act. Questions the text does not settle are listed for an adviser, not guessed: consent for under-18 mothers estranged from their parents, the s.33(4) counselling and child-protection exemption, and which s.46 condition covers an NGO holding referral outcomes.
- **People decide about people.** AI may not decide eligibility, follow-up or risk for a girl, or handle safeguarding disclosures (s.35 and the safeguarding policy).
- **Evaluate before adopting.** The evaluation template asks for success criteria to be written down before testing, and its worked example draws on my [MEAL data assistant](https://github.com/gondamol/meal-data-assistant) project, where checking each number against its source caught invented figures.
- **Checked against the regulator's AI guidance.** The ODPC's November 2026 note treats a request to an offshore AI model as a cross-border transfer, even when brief, and treats any AI use on children's or health data as high-risk whatever the organisation's size. Version 0.2 adds what follows from that: a register of AI tools that includes AI features inside existing software, controls on unapproved ("shadow") AI, and a list of what it would take to approve a tool for participant data.
- **No-blame reporting.** The Act gives 72 hours to notify the Data Commissioner of a breach with a real risk of harm (s.43). That deadline is only met if staff report their own mistakes the same day.

## Checks

The kit is plain markdown and CSV. `tools/check_kit.py` runs in CI and fails if:

- any document cites a section of the Act that is not quoted in the legal references;
- the risk register has a missing column, a score outside 1–5, a residual risk higher than the inherent risk, an owner who is not a named role, or a risk without controls;
- a link between documents points to a missing file;
- the English and Kiswahili decision guides have a different number of questions.

```bash
python tools/check_kit.py      # consistency checks (standard library only)
uvx pytest -q tests            # tests for the checker
python tools/build.py          # dist/*.docx and *.pdf (needs pandoc; PDFs need LibreOffice)
```

## Adapting it for another organisation

Replace "GPAK Girls" and the roles in section 10 of the policy. Rewrite the examples in the decision guide using your own daily tasks. Re-score the risk register with your team, since likelihood depends on how your staff actually work. Keep the core rule and the legal references unless your adviser says otherwise.

## Limitations

- A draft by one person, not yet reviewed by GPAK's staff, management, advisory committee or a lawyer.
- The likelihood and impact scores are my judgement from working with small NGOs, not measured.
- Kenyan law only; other countries need their own legal section.

Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the documents, MIT for the scripts. By [Nichodemus Amollo](https://gondamol.github.io), who founded GPAK Girls and supports its MEAL and policy work part time.
