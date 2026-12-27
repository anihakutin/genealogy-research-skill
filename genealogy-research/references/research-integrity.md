# Research integrity: interviews, controls and independent review

This guide incorporates methods inspired by [Paper Trail](https://github.com/nachoiacovino/skills/tree/9a9be07684e10a620a16ce75a9b9b12787850ffe/skills/paper-trail), by Nacho Iacovino (MIT). It strengthens rather than replaces the identity-resolution, consent and five-angle rules in this skill.

## Begin with the family, not a search engine

For a new tree with insufficient anchors, collect information in small conversational batches (one to three questions). Ask what outcome matters, inspect existing documents and tree exports, and then ask for one deceased relative's name, approximate date and locality, or an equivalent unique record identifier. Preserve how the family actually says or spells the name. Ask open questions instead of proposing an answer; label any prompted answer and the informant's firsthand versus secondhand knowledge. Ask about maiden names, siblings, work, moves, places of worship and family papers only when material. Let a person skip sensitive subjects. Never collect living relatives' details beyond the private name/relationship allowance.

Read back the starting facts briefly, with source and uncertainty; ask for corrections. If there is a usable anchor, start searching without delaying for a complete pedigree. If none exists, prepare a short unsent message for a knowledgeable relative, in their language with translation, asking three to five focused questions. Keep existing family files private and reuse the existing workspace; do not send or publish without approval.

Work from the nearest adequately identified deceased ancestor toward earlier generations. Recent death records, obituaries, burial inscriptions and migration documents may reveal the exact home town and therefore the correct older registers. Do not leap over an unsupported parent-child link.

## Control a negative search

A zero hit only has meaning when the search method demonstrably works in the relevant collection.

1. Establish the exact collection, date/locality coverage, query fields, filters, index/scan access and any gaps.
2. Select a positive control: a record already known to appear in that collection from its own page or trustworthy locator, preferably a similar date, locality and script.
3. Search for the control using the same method and comparable filters as the target. Record the control query, actual result and exact locator. Do not substitute a different database or a broad known surname hit.
4. If the control fails or cannot be established, report unverified/unsearchable coverage, not an evidentiary absence. If the control succeeds, log a scoped no-match, not an exhaustive claim that no record exists. Avoid repeated searches with unchanged scope.
5. For manual registers use the correct volume, period, page range or yearly index; verify completeness and legibility. No-match requires a documented coverage boundary and, where feasible, a known entry demonstrating that the route works. Keep partial and missing pages explicit.

Example (fictional): Births, Exampletown 1880–1885, searched index for A. Example, 0 results. Control B. Sample (known act 18, 1882) retrieved with the same filters. The searchable index was tested; individual unindexed pages were not inspected. This does not rule out a birth in the town.

**Downloaded is not examined.** Maintain an actual-read ledger, one entry per examined page or frame, including relevant text or what was actually on the page, the locator, date, reader and legibility. A page count derived from a PDF or finding aid is not a count of pages read. Keep unread downloads separately. For every negative claim specify whether the reader checked only an index, actual images or another layer. Do not write boilerplate pretending a page was read.

### Optional local ledger helper

The no-code workflow can use a private table or conversation log. For coding environments, `scripts/research_log.py` validates one entry and appends it to an explicitly selected private JSONL ledger; it rejects `no_match` without an actual positive-control result and locator, and page entries without an observation. It validates required fields, not the truth of the observations. Use one coordinator for writes, and keep the ledger outside the public repository.

Fictional search entry (adapt to the actual investigation):

```json
{"kind":"search","id":"s1","researcher":"reader","repository":"Example archive","collection":"Births","locator":"Book 123","target":"A. Example","query":"A. Example","filters":"1880–1885","coverage":"yearly index only","observation_type":"index","status":"no_match","control_retrieved":true,"control_query":"B. Sample","control_result":"found act 18","control_locator":"Book 123 act 18","control_scope":"same collection and dates"}
```

Save as a private JSON file and run `python scripts/research_log.py --ledger /private/path/ledger.jsonl /private/path/entry.json` from the skill folder. For a page observation use kind `page`, id, researcher, repository, collection, locator, page, observed_content and legibility. For blocked or partial searches use the corresponding status plus limitation and next_step. Do not invent a control to satisfy validation.

## Independent transcription and adversarial review

For a high-impact or difficult-to-read document (especially the only support for a proposed parent link), ask another authorized reader/model to transcribe the relevant page without the expected person's name, hypothesis, first transcript or suggestive file name. Use a neutral local working copy, keep the original and provenance key privately, and remove metadata on the copy only where appropriate. Names written on a page remain visible. Metadata stripping is not anonymization; do not send private or restricted records to another provider or person without authorization. If no independent reader is available, mark that limitation and ask the user to inspect the disputed handwriting.

Reconcile the readings by comparing the original pixels, handwriting elsewhere in the book, marginal annotations, language and archival context. If differences remain, preserve both readings and the uncertainty. Never use a vote of models as proof. Assign a skeptical reviewer to try to falsify the strongest proposed matches: identify namesakes, competing families, chronology conflicts, derivative copies and evidence that would distinguish them. Review each parent-child edge, not the reputation or number of records for the person. Retain this project's two meaningful corroborating details beyond the name and requirement for independent support where possible.

Read marginalia, backlinks, document reverse sides and distinct contemporaneous copies; copies can contain added facts, but their shared origin is not independent corroboration. Do not exclude a candidate solely on an unreliable date discrepancy without examining plausible explanations and conflicting identity details.

## Coordinate researchers without multiplying archive requests

Partition by unresolved question and independent collection, not by opening multiple sessions against the same provider. Share a private baseline, search/page ledger and stable IDs. Before accessing a provider, coordinate a single researcher for that provider, honoring its terms, rate limits and official access methods. Other researchers can read already obtained, authorized local pages offline without additional site traffic. A lead reconciles evidence and approves changes; researchers do not independently merge or publish.

Use a common access-status ledger (provider, owner, scope, last request, permitted next step). On the **first** rejection, rate limit, access block or explicit site restriction, all researchers stop accessing that route and log the reason. No timed retry, different account/browser/address, hidden API or parallel session to evade a block. Resume only through an explicitly permitted route after the access problem is legitimately resolved. A permitted verification challenge can be attempted once only with user/site/tool permission; stricter provider rules take precedence. No access lock or delay is itself authorization.

## Audit an existing tree and prioritize the weakest link

Use a private GEDCOM export or existing structured data. Trace parent edges from the focal person using stable identifiers; check missing parents, references, cycles, dates and citations. Flag approximate dates, different calendars and nonbiological relationships for human review, not automatic deletion. A matching source ID without page/event specificity is not proof, and even a shared act citation must be read. Rank by closeness to the focal person and number of downstream ancestral claims that depend on that edge. Fix the highest-impact unresolved relationship first. Record what was strengthened, weakened, excluded or still unknown. For GEDCOM, the optional local `scripts/audit_gedcom.py` makes a read-only triage report; it does not validate paternity or historical truth. For native JSON, use the existing bundle validator.

When considering a paid record, first state exactly which proposition the record may resolve, what it would likely contain, whether a free alternative exists, and how a negative result should be reported. Ask before spending or commissioning any search. For all final reports distinguish the newly supported claims, new leads, falsified assumptions, verified search coverage, blockers and the single highest-yield next source.

## Optional related projects

Paper Trail credits these further method/tool projects; they are discovery leads, not verified archive collections or dependencies. Review their current documentation, license, privacy and service limits before adopting a method or installing anything:
- [genealogy-harness](https://github.com/grod220/genealogy-harness): independent verification workflows.
- [genealogy-toolkit](https://github.com/Tracery-Genealogy/genealogy-toolkit): search controls.
- [genealogy-research](https://github.com/sliday/genealogy-research): proof levels and handwriting workflows.
- [autoresearch-genealogy](https://github.com/mattprusak/autoresearch-genealogy): archive guides.
- [agentic-genealogy](https://github.com/kravtsovd/agentic-genealogy): research planning for the former USSR and paid-record decision criteria.
- [Found](https://github.com/0xBreadguy/found): family-site publication patterns. Independently review any public sharing before release.

No third-party scripts are required for the no-code workflow.
