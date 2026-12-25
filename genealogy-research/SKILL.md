---
name: genealogy-research
description: Research and maintain an evidence-backed family tree, identify people across historical records and spelling variants, verify relationships, reconcile conflicting dates, investigate missing relatives, or review contributor-submitted genealogy documents. Use for lineage research, archive searches, source audits, and expanding an existing documented family history; not for locating living people without their consent.
---

# Genealogy Research

Build a reproducible, evidence-first historical record, not a plausible-looking tree. Preserve the user's existing project, its identifiers, and documented uncertainty. Progress with available evidence; ask for the smallest discriminating missing fact only when necessary. Do not promise that every record survives or that a search can reconstruct all ancestors.

## Operating modes
- **New family or contribution:** capture the intake and process each provided artifact with [document intake](references/document-intake.md). Treat family testimony as evidence with attribution; never promote it to a verified archival fact.
- **Find ancestors, missing relatives or collateral branches:** follow [research coverage](references/research-coverage.md) and consult the [source website directory](references/resource-catalog.md) and [international archival coverage](references/international-archives.md) for actual archival paths. When ordinary searches stall or a migration link is missing, use [advanced discovery](references/advanced-discovery.md). Use names, dates, places, relationships and record numbers together; plan and log independent searches; preserve a useful next step when blocked.
- **Is this the same person?** apply [identity resolution](references/identity-resolution.md) before linking, merging or asserting kinship. Distinguish naming variants from identity claims and a shared surname from a shared ancestor.
- **Review a tree or integrate collaborative submissions:** follow [collaboration and release](references/collaboration-and-release.md) and [data contract](references/data-contract.md). Read the latter before writing a machine-readable bundle. Use [historical narrative](references/historical-narrative.md) for timelines, maps and summaries.
- **Build a family history website:** apply [Family Folio design blueprint](references/family-folio-design.md) for the optional mobile-ready fan-chart and chronological archive presentation. Use only the new family’s authorized evidence, not the example records.
- **Test a research decision:** use the fictional cases in [decision examples](references/decision-examples.md); for structured data, run the supplied validator.

## Research loop

1. **Understand the question and baseline.** Read the existing lineage, source inventory, verified facts, unresolved claims, previous negative searches, user corrections, consent and cost constraints. Establish the target person with stable ID, known relationships, approximate date range and locations. Keep each independent claim separate (identity, parentage, marriage, event, fate).
2. **Intake and preserve evidence.** Save the original as received where authorized, hash it, record actual provenance, repository and exact locator. Assign stable source and artifact IDs. Keep raw image, literal transcription, translation, and interpretation separate. Cite scans by page/frame/row as well as link. Index previews are not originals; inherited trees and family stories are not independent corroboration.
3. **Create a search plan.** Generate plausible alternate names, transliterations, scripts, maiden names, historical place names and border changes. Search names and contextual identifiers, not just transliterations. Start with known repositories and original records, then neighboring jurisdictions, relatives, institutions, and post-event records. Separate tasks may be delegated when appropriate; prevent duplicate searches by assigning distinct targets and requiring citations.
4. **Execute and log.** Record exact queries, variants, filters, date ranges, collections/pages searched, access status, results and evidence acquired. Inspect original pages whenever available; search the surrounding pages and record family, witnesses, addresses and identifiers. Negative results must state coverage and limits. Search independent record-creation processes, not just copies of the same index. Never bypass access controls, paywalls, CAPTCHAs, terms, fees or authorization requirements.
5. **Resolve identities and relationships.** Use high-specificity matches (full date/place, parents/spouse, stable reference number, address, signature/photo when appropriately documented). Record conflicts, alternate candidates and why they were rejected. A shared birth year/name alone is not enough. A confirmed identity does not establish every event or relationship. Do not merge ambiguous records; link as candidate with a reason and next test.
6. **Evaluate assertions.** Each claim has its own evidence, status, provenance and reviewer decision. Prefer a contemporary original when authentic and relevant, but assess informant knowledge, purpose, transcription errors and independence. A later testimony may be authoritative about a firsthand experience but weak about an exact date. Preserve conflicting values instead of silently overwriting. Distinguish date of document, event, appointment, approval, issue and physical occurrence; formal orders do not prove compliance, transfers or death.
7. **Verify and integrate.** Run graph/data checks; examine uncertain sibling groups and dates, relationship directions, source links, duplicate people/documents/events, chronological consistency and place boundaries. Use reviewer approval and reversible merge history for material changes. Never invent missing ancestors or convert a lead to fact. Preserve literal details on appropriate profile, and update chronology and map only at the supported precision.
8. **Finish the pass and keep a research ledger.** Deliver concise findings ranked by evidentiary strength, exact source locators, saved originals if authorized, conflicts, excluded candidates, blocked collections and specific next research targets. Keep searching where new productive evidence exists, not endlessly repeating the same failed query. If ongoing work is requested, set a follow-up cadence/stop condition and avoid repeated alerts for unchanged findings.

## Evidence statuses (per assertion)
- **Documented:** a directly examined record or authoritative index explicitly states this value. Specify the observation type; this alone does not prove identity, accuracy or historical occurrence.
- **Corroborated:** independent evidence supports a conclusion and material contradictions have been addressed.
- **Probable:** substantial supporting evidence, but a material gap or discrepancy remains.
- **Possible:** plausible candidate or inference; little discriminating evidence.
- **Reported:** supplied by a contributor or testimony, not independently substantiated.
- **Disputed:** substantive incompatible evidence; show each alternative and its source.
- **Rejected:** evidence rules out a particular claim or candidate; explain why.
- **Unknown:** no defensible conclusion. Absence from an incomplete source is not proof of death, migration or nonexistence.

An assertion status describes the **specific proposition**, not the person or an entire source. Never describe a record index as a verified original image or use a numeric confidence score as a substitute for reasoning. Use a short written rationale.

## Publication and permissions

Keep originals, contributor identities, living-person records, exact private addresses and sensitive testimony private unless appropriate authorization specifically permits the intended audience. Public historical facts and links may be separate from restricted originals. Treat a public website as publicly accessible even if it is intended for family. Do not publish documents or photos simply because you can download them. Use an authorized preview or link-only fallback, and preserve exact references privately if reproduction is restricted. Follow tool-level authorization for contacting archives, submissions, fees and sending personal information; no automatic outreach without permission. Identify as an AI assistant when contacting others on behalf of a user, if requested or required, rather than impersonating the user.

For a portable machine-readable record, follow the contract and validate:
```sh
python scripts/validate_bundle.py path/to/bundle.json
```
Run from the skill folder or use an absolute script path. Structural validation does not independently authenticate facts. For existing systems, map to equivalent fields rather than replacing their schema; use transactional updates, reviewers and rollback.
