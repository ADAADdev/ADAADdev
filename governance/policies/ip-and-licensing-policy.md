# ADAAD Intellectual Property & Licensing Governance Policy
**Version:** 1.0
**Status:** Active
**Owner:** Innovative AI LLC
**Effective Date:** 2026-03-07
**Classification:** Internal — Governance

---

## 1. Purpose

This policy establishes the intellectual property ownership framework,
licensing governance, and contributor obligations for all work produced
within the ADAAD ecosystem and the `ADAADdev` organization.

---

## 2. Ownership

All code, documentation, specifications, agent definitions, governance
schemas, architectural designs, and derivative works produced within
the ADAAD ecosystem are the **exclusive property of Innovative AI LLC**,
regardless of:

- The individual who authored the contribution
- The tool, platform, or AI system used to generate the work
- Whether the contribution was made during or outside business hours

This includes outputs generated with the assistance of AI tools (including
but not limited to Claude, GPT, Copilot) when directed by personnel acting
within the scope of ADAAD work.

---

## 3. Contributor Obligations

All contributors (employees, contractors, and authorized third parties) must:

- Sign the **Innovative AI LLC Contributor IP Assignment Agreement** before
  making any commit to the repository
- Never introduce third-party code under a license incompatible with
  proprietary commercial distribution (e.g., GPL, AGPL) without written
  approval from the IP Review Board
- Disclose any prior IP claims that may conflict with contributed work

---

## 4. Permitted Third-Party License Matrix

| License Type | Permitted Without Review | Permitted With Review | Prohibited |
|---|---|---|---|
| MIT | ✅ | — | — |
| Apache 2.0 | ✅ | — | — |
| BSD 2/3-Clause | ✅ | — | — |
| ISC | ✅ | — | — |
| LGPL | — | ✅ (dynamic link only) | Static embed |
| GPL v2/v3 | — | — | ❌ |
| AGPL | — | — | ❌ |
| CC BY-SA | — | — | ❌ |
| SSPL | — | — | ❌ |

---

## 5. Commercial Licensing

The ADAAD Software is commercially licensed under the
**Innovative AI LLC Proprietary Software License** (see `LICENSE`).

Commercial license tiers (managed separately):

| Tier | Scope | Terms |
|---|---|---|
| **Enterprise** | Full deployment rights, dedicated support | Negotiated CLA |
| **Partner** | Integration rights for partner products | Partner Agreement |
| **Evaluation** | 90-day non-commercial evaluation only | Evaluation Agreement |
| **Research** | Non-commercial academic/research use | Research License |

All licensing inquiries: **licensing@innovativeai.llc**

---

## 6. Enforcement

Violations of this policy are subject to:

- Immediate revocation of repository access
- Legal action under applicable IP and trade secret law
- Reporting to relevant regulatory or professional bodies if applicable

---

## 7. Audit & Review

This policy is reviewed:

- **Annually** as part of ADAAD governance review cycle
- **On-demand** following any IP incident or significant product change
- **On contributor addition** to ensure coverage of new roles

Policy change history is maintained via git blame and ledger event records.
