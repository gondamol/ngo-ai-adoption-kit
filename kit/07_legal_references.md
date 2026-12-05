---
title: "Legal references and open questions"
subtitle: "GPAK Girls AI adoption kit · Draft v0.2"
---

Every section of the Data Protection Act, 2019 (No. 24 of 2019) cited in this kit is quoted below, from the text published by the Office of the Data Protection Commissioner. The quotes were checked against that text in December 2026. An automated check in this repository confirms that every section cited anywhere in the kit appears in this file.

This is a working summary for a small organisation, not legal advice.

## Sources

- The Data Protection Act, No. 24 of 2019, as published on odpc.go.ke.
- ODPC, *Guidance Notes for Processing Children's Data*, 2025.
- ODPC, *Guidance Note on Artificial Intelligence*, November 2026 (odpc.go.ke, Guidelines page). It replaced a July 2026 consultation draft. The kit was checked against the November text in December 2026.
- The Constitution of Kenya, 2010, Article 53(2): a child's best interests are of paramount importance in every matter concerning the child.

## Sections cited

| Section | What it says (quoted) | Where the kit uses it |
|---|---|---|
| s.2 | "sensitive personal data" means data revealing the natural person's race, **health status**, ethnic social origin, … family details including names of the person's children … sex or the sexual orientation of the data subject. "health data" … includes … data collected in the course of registration for, or provision of health services, or data which associates the data subject to the provision of specific health services. | Policy s.4; DPIA screening Q2 |
| s.25(d) | personal data is "adequate, relevant, limited to what is necessary in relation to the purposes for which it is processed" | Risk R02 |
| s.30 | a controller "shall not process personal data, unless — (a) the data subject consents to the processing for one or more specified purposes; or (b) the processing is necessary —" for listed purposes | DPIA screening Q9 |
| s.31 | "(1) Where a processing operation is likely to result in high risk to the rights and freedoms of a data subject … a data controller or data processor shall, prior to the processing, carry out a data protection impact assessment." "(3) … shall consult the Data Commissioner prior to the processing if a data protection impact assessment … indicates that the processing … would result in a high risk". "(5) The data impact assessment reports shall be submitted sixty days prior to the processing of data." | DPIA screening |
| s.32 | conditions for consent: the controller bears the burden of proof; consent may be withdrawn at any time | Risk R06 (translated consent forms) |
| s.33 | "(1) … shall not process personal data relating to a child unless — (a) consent is given by the child's parent or guardian; and (b) the processing is in such a manner that protects and advances the rights and best interests of the child." "(2) … shall incorporate appropriate mechanisms for age verification and consent". "(4) A data controller or data processor that exclusively provides counselling or child protection services to a child may not be required to obtain parental consent". | Policy s.4; Risk R01, R04; DPIA screening Q3, Q9 |
| s.35 | "(1) Every data subject has a right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning or significantly affects the data subject." | Policy s.5 (red); Risk R03; DPIA screening Q5 |
| s.41 | controllers "shall implement appropriate technical and organisational measures … for ensuring that, by default, only personal data which is necessary for each specific purpose is processed", considering measures such as "pseudonymisation and encryption of personal data" | Risk R02, R10 |
| s.42(2) | where a processor is used, the controller "shall opt for a data processor who provides sufficient guarantees" and they "shall enter into a written contract which shall provide that the data processor shall act only on instructions received from the data controller" | Risk R11; DPIA screening Q8; tool checklist |
| s.43 | where personal data "has been accessed or acquired by an unauthorised person, and there is a real risk of harm", the controller shall "(a) notify the Data Commissioner without delay, within seventy-two hours of becoming aware of such breach; and (b) … communicate to the data subject in writing within a reasonably practical period". A processor notifies the controller "where reasonably practicable, within forty-eight hours". | Policy s.8; Risk R15 |
| s.46 | "(1) Personal data relating to the health of a data subject may only be processed — (a) by or under the responsibility of a health care provider; or (b) by a person subject to the obligation of professional secrecy under any law." | Policy s.4; Risk R01 |
| s.48 | a controller "may transfer personal data to another country only where" it has given proof to the Data Commissioner of appropriate safeguards, or the transfer is necessary for listed purposes | Tool checklist |
| s.49(1) | "The processing of sensitive personal data out of Kenya shall only be effected upon obtaining consent of a data subject and on obtaining confirmation of appropriate safeguards." | Policy s.4; Risk R01, R09; DPIA screening Q4; tool checklist |
| s.63 | the maximum administrative fine is "up to five million shillings, or in the case of an undertaking, up to one per centum of its annual turnover of the preceding financial year, whichever is lower" | Background only |

## From the ODPC's 2025 guidance on children's data

- A child is "an individual who has not attained the age of eighteen years". At GPAK, girls aged 13 to 17 are children; girls aged 18 to 23 consent for themselves.
- Before processing sensitive personal data relating to children, a DPIA must be carried out under s.31, "especially if the processing is likely to result in a high risk"; health data is named as high-risk.
- Controllers should obtain *verifiable* parental or guardian consent, verify the parent's or guardian's authority, and use age verification proportionate to the risk.
- Regulation 13 of the Data Protection (General) Regulations, 2021 prohibits profiling a child for direct marketing.

## From the ODPC's Guidance Note on Artificial Intelligence (November 2026)

| Topic | What it says (quoted) | Where the kit uses it |
|---|---|---|
| Size and risk | "Small data handlers may use simplified policies, records and governance arrangements where these remain effective". But "The size of a data handler does not, however, determine the risk of its processing": a system is high-risk "where it processes sensitive personal data or data relating to children or other vulnerable persons". | Policy s.4; why the kit is short but strict |
| Offshore AI tools | "The routing of an inference request to an artificial intelligence model hosted outside Kenya is a transfer of personal data and should be assessed accordingly, including where the transfer is transient. Entities should record the destination jurisdictions". A transfer risk assessment is documented first. | Policy s.4, s.9; tool checklist; DPIA screening Q4 |
| Shadow AI | Security should cover "unapproved or unmanaged use of third-party artificial intelligence services by staff, commonly described as shadow artificial intelligence". | Policy s.6 |
| Register | Keep "an inventory or register of artificial intelligence systems in use, recording the purpose, risk classification, data sources, model or service provider, human review arrangements and date of last assessment for each system, including artificial intelligence obtained as a feature of a wider software product"; assign each "to a named senior officer"; report "periodically to the board or equivalent governing body". | Register; Policy s.10 |
| Children | Assess "the best interests of the child at the design stage and record that assessment"; no decision "based solely on automated processing" that significantly affects a child; "conduct a DPIA for any such artificial intelligence system"; give "a clear route by which a child, parent or guardian may raise a concern". | Policy s.9; DPIA screening |
| Providers | A written agreement that "states whether personal data may be used to train, fine-tune or otherwise improve the processor's own models, and prohibits such use in the absence of express written authorisation and a lawful basis", with audit rights, export "in a usable format", and deletion or return at the end. Organisations should "check whether a provider uses information entered by users to train or improve its models" and configure the service to prevent it. | Policy s.6, s.9; tool checklist |
| Breaches | Notify the ODPC within 72 hours where a breach is likely to result in risk; a processor, "including those of a third-party AI service provider", notifies the controller "within forty-eight (48) hours". | Policy s.8, s.9; tool checklist |
| Transparency | "Tell users when they are interacting with generative AI". | Policy s.7 |

## Open questions for a qualified adviser

These affect GPAK's work generally, not only AI. The policy takes the cautious position on each until they are answered.

1. **Consent for girls under 18 who are mothers.** Some girls are estranged from their parents or are themselves parents. Who can give consent under s.33(1)(a) for them, and when, if ever, does the s.33(4) exemption for "counselling or child protection services" apply to GPAK's mentoring and referral work?
2. **Health data under s.46.** GPAK is not a health care provider. Which basis applies to GPAK holding referral outcomes and HIV status: processing "under the responsibility of" partner facilities, or a duty of confidentiality under another law? This affects what any processor, including an AI tool provider, could ever be allowed to see.
3. **Registration.** GPAK's registration with the ODPC is in progress. Confirm which threshold and category apply, and add any AI tools that process personal data to the registration.
4. **What "simplified" means for GPAK.** The AI guidance note allows small organisations simpler policies and records, but treats children's and health data as high-risk at any size. Confirm that this kit, a DPIA per approved use and the register are proportionate, and whether the register must also be reported to the ODPC as part of registration.
5. **Funder rules.** Check current grant agreements for clauses on AI-generated content and on data leaving Kenya.
