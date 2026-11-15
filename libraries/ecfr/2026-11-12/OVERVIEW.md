# eCFR: 45 CFR 164, 42 CFR 2, 21 CFR 1311 (text in force on 2026-11-12)

US federal regulatory text for three parts of the Code of Federal Regulations, as
in force on **2026-11-12**, taken from the eCFR versioner API
(`https://www.ecfr.gov/api/versioner/v1/full/2026-11-12/title-NN.xml?part=NNN`):

- **45 CFR part 164, Security and Privacy.** The HIPAA Security Rule (subpart C),
  Breach Notification Rule (subpart D) and Privacy Rule (subpart E). Last amended 2024-06-25.
- **42 CFR part 2, Confidentiality of Substance Use Disorder Patient Records.** As
  rewritten by the final rule published Feb. 16, 2024 (89 FR), with corrections up to 2024-09-17.
- **21 CFR part 1311, Requirements for Electronic Orders and Prescriptions.** DEA rules for
  CSOS (electronic orders, subparts A–B) and EPCS (electronic prescriptions, subpart C).
  Last amended 2025-11-03 (90 FR 47580, Oct. 2, 2025).

The text is public domain. The eCFR is an editorial compilation, not the official legal
edition (that is the annual CFR on govinfo.gov). The Markdown was generated from the XML;
the regulatory wording is unchanged. See `manifest.json` `notes` for what was added
(front matter and navigation headings only).

## Layout

```
content/
  title-45-part-164/
    00-part-164.md            part heading, authority, source, contents (links)
    subpart-a.md              General Provisions (164.102–164.106)
    subpart-c.md              Security Standards (164.302–164.318) + Appendix A matrix
    subpart-d.md              Breach notification (164.400–164.414)
    subpart-e/                Privacy Rule, one file per section (164.500.md … 164.535.md)
  title-42-part-2/
    00-part-2.md
    subpart-a.md              Introduction (2.1–2.4)
    subpart-b/                General Provisions, one file per section (2.11.md … 2.26.md)
    subpart-c.md              Uses and disclosures with patient consent (2.31–2.36)
    subpart-d.md              Uses and disclosures without patient consent (2.51–2.54)
    subpart-e.md              Court orders (2.61–2.68)
  title-21-part-1311/
    00-part-1311.md
    subpart-a.md              General (1311.01–1311.08, incl. incorporation by reference)
    subpart-b.md              CSOS digital certificates for electronic orders (1311.10–1311.60)
    subpart-c/                Electronic prescriptions (EPCS), one file per section
  source-xml/                 the three XML files exactly as fetched (not indexed)
```

In every file, a section is a `## § <number> <title>` heading. Long sections also have
`### § 164.512(f) <caption>` headings above each top-level paragraph, and the longest
have `#### § 164.512(f)(1) <caption>` headings. Below a heading, the paragraph keeps its
own designation, e.g. `(f) *Standard: Disclosures for law enforcement purposes.*`.
Each section ends with its Federal Register citation in brackets. Part-level authority
and source notes are in `00-part-*.md`; subpart-level ones are at the top of the subpart file
or of `00-subpart-*.md`.

## Where to look for…

| Question | File |
|---|---|
| HIPAA security definitions (*Authentication*, *Access*, *Security incident*, *Encryption*) | `title-45-part-164/subpart-c.md` § 164.304 |
| Required vs addressable implementation specifications | `title-45-part-164/subpart-c.md` § 164.306(d) |
| Administrative safeguards (risk analysis, workforce security, contingency plan) | `title-45-part-164/subpart-c.md` § 164.308 |
| Technical safeguards (access control, audit controls, integrity, person or entity authentication, transmission security) | `title-45-part-164/subpart-c.md` § 164.312 |
| Security standards matrix, (R)/(A) per specification | `title-45-part-164/subpart-c.md`, Appendix A |
| Breach definition, unsecured PHI; notification timing (60 calendar days), media notice for more than 500 residents | `title-45-part-164/subpart-d.md` §§ 164.402–164.410 |
| Privacy Rule definitions (*health care operations*, *payment*, *treatment*, *marketing*) | `title-45-part-164/subpart-e/164.501.md` |
| Minimum necessary; personal representatives; business associates | `subpart-e/164.502.md` (b), (g), (e); `164.504.md` (e) for BA contracts |
| Uses for treatment, payment, health care operations | `subpart-e/164.506.md` |
| Authorizations | `subpart-e/164.508.md` |
| Disclosures without authorization (required by law, public health, health oversight, judicial, law enforcement, research, serious threat) | `subpart-e/164.512.md` (a)–(l) |
| De-identification (expert determination, safe-harbor identifier list), limited data set | `subpart-e/164.514.md` (a)–(b), (e) |
| Notice of privacy practices | `subpart-e/164.520.md` |
| Right of access, amendment, accounting of disclosures | `subpart-e/164.524.md`, `164.526.md`, `164.528.md` |
| Privacy administrative requirements (training, sanctions, safeguards, documentation retention) | `subpart-e/164.530.md` |
| Part 2 definitions (*Part 2 program*, *SUD counseling notes*, *Intermediary*, *Qualified service organization*) | `title-42-part-2/subpart-b/2.11.md` |
| Part 2 applicability; security and breach notification for SUD records | `title-42-part-2/subpart-b/2.12.md`, `2.16.md` |
| Part 2 consent form requirements; single consent for TPO | `title-42-part-2/subpart-c.md` §§ 2.31, 2.33 |
| Part 2 disclosures without consent (medical emergencies, research, audits, public health) | `title-42-part-2/subpart-d.md` |
| Part 2 court orders | `title-42-part-2/subpart-e.md` |
| EPCS identity proofing (NIST SP 800-63-1 Assurance Level 3) | `title-21-part-1311/subpart-c/1311.105.md`, `1311.110.md` |
| EPCS two-factor authentication, hard tokens (FIPS 140-2), biometrics | `subpart-c/1311.115.md`, `1311.116.md` |
| EPCS application requirements, logical access control, signing | `subpart-c/1311.120.md`, `1311.125.md`, `1311.130.md`, `1311.140.md` |
| Pharmacy application requirements, audit trail, third-party audits | `subpart-c/1311.205.md`, `1311.215.md`, `1311.300.md` |
| CSOS certificates (coordinators, enrollment, renewal) | `title-21-part-1311/subpart-b.md` |

## Version notes

- **Point in time.** The text in force on 2026-11-12. The three titles had different latest
  issue dates (45: 2026-11-05, 42: 2026-11-10, 21: 2026-11-12). The API served 2026-11-12 for all
  three, and no part changed between its title's issue date and that day.
- **45 CFR 164.** Last changed by the April 26, 2024 reproductive-health-care privacy rule
  (89 FR 33063 ff., effective 2024-06-25): § 164.502(a)(5)(iii), the new § 164.509
  (attestations), and changes to §§ 164.512, 164.520 and 164.535. The eCFR text still
  includes them. Whether a court has set any of them aside is not shown in this text, so check
  before relying on them.
- **42 CFR 2.** Uses the numbering of the 2024 final rule: consent requirements in § 2.31, uses and
  disclosures with consent (including a single consent for treatment, payment and health care
  operations) in § 2.33, breach notification in § 2.16, accounting in § 2.25. Older guidance that
  cites pre-2024 section numbers may not match.
- **21 CFR 1311.** 90 FR 47580 (Oct. 2, 2025) changed CSOS enrollment in §§ 1311.20, 1311.25,
  1311.40 and 1311.60 to an online process at `www.deaecom.gov` (online identity proofing), replacing
  the notarized paper application of the earlier text (compared with the 2024-06-25 version). The EPCS rules (subpart C) date from 2010 (75 FR 16310),
  with later amendments.

## Search tips

- Cite as `45 CFR 164.312(d)`. Search the section number (`164.312`) or the paragraph
  heading (`§ 164.512(f)`). Paragraph levels run (a) → (1) → (i) → (A).
- HIPAA wording: "covered entity", "business associate", "protected health information"
  (PHI; electronic PHI in subpart C), "standard" vs "implementation specification",
  "(R)" required / "(A)" addressable.
- Part 2 wording: "part 2 program", "records", "SUD" (substance use disorder), "lawful holder",
  "intermediary", "qualified service organization", "SUD counseling notes"; it says
  "use and disclosure" and "consent", not "authorization".
- EPCS wording: "electronic prescription application", "two-factor authentication",
  "hard token", "credential service provider", "identity proofing", "logical access control",
  "third-party audit". CSOS wording: "CSOS digital certificate", "coordinator", "Certification Authority".
- Definitions sections list terms as italic `*Term* means …` paragraphs.
- Not here: 45 CFR part 160 (HIPAA general provisions, including many definitions in § 160.103,
  preemption and enforcement), 21 CFR 1300/1306 (DEA definitions and prescription rules).
