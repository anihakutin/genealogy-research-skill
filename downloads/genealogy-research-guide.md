# Genealogy Research — one-file ChatGPT guide

Upload this file into an ordinary ChatGPT conversation and ask it to follow the research workflow. You do not need to run code. Start with a person, question, or documents you are comfortable sharing. Ask for a cited family history, coverage ledger, and unresolved questions. Do not publish sensitive family records in public repos or chats.

This file consolidates the skill and its reference guides for use without a plugin. Use the linked reference contents below to navigate the complete guide. Links to optional repository files open GitHub. The optional validator, controlled-search ledger and GEDCOM audit helpers, and fictional fixtures are in the GitHub repository; they are not required for ordinary research.

Created by Heshie Brody ([@heshie](https://x.com/heshie)). The project originated in research into his own Jewish family history and has been expanded to support families of any heritage.

Source: https://github.com/anihakutin/genealogy-research-skill

## Contents

- [Research workflow](#skill-workflow)
- [Advanced discovery when a direct search stalls](#ref-advanced-discovery)
- [Collaborative product guidelines](#ref-collaboration-and-release)
- [Collection links by research question](#ref-collection-links)
- [Portable genealogy evidence bundle (v1)](#ref-data-contract)
- [Synthetic decision examples](#ref-decision-examples)
- [Evidence intake and document handling](#ref-document-intake)
- [Expanded country and collection directory](#ref-expanded-country-directory)
- [Family Folio design blueprint](#ref-family-folio-design)
- [FamilySearch: four different discovery routes](#ref-familysearch)
- [Chronology, maps, summaries and source presentation](#ref-historical-narrative)
- [Linking people and deciding claims](#ref-identity-resolution)
- [International archival coverage](#ref-international-archives)
- [Jewish family-history research: names, graves, migration and missing relatives](#ref-jewish-genealogy)
- [Newspapers, directories, address-based census and occupational research](#ref-newspapers-and-directories)
- [Research coverage and durable search ledger](#ref-research-coverage)
- [Research integrity: interviews, controls and independent review](#ref-research-integrity)
- [Research website directory](#ref-resource-catalog)

---

<a id="skill-workflow"></a>

---
name: genealogy-research
description: Research and maintain an evidence-backed family tree, identify people across historical records and spelling variants, verify relationships, reconcile conflicting dates, investigate missing relatives, or review contributor-submitted genealogy documents. Use for lineage research, archive searches, source audits, and expanding an existing documented family history; not for locating living people without their consent.
---

<a id="skill-workflow--genealogy-research"></a>

# Genealogy Research

Build a reproducible, evidence-first historical record, not a plausible-looking tree. Preserve the user's existing project, its identifiers, and documented uncertainty. Progress with available evidence; ask for the smallest discriminating missing fact only when necessary. Do not promise that every record survives or that a search can reconstruct all ancestors.

<a id="skill-workflow--operating-modes"></a>

## Operating modes
- **New family or contribution:** capture the intake and process each provided artifact with [document intake](#ref-document-intake). Treat family testimony as evidence with attribution; never promote it to a verified archival fact. For a blank tree, use the short, non-leading interview in [research integrity](#ref-research-integrity).
- **Find ancestors, missing relatives or collateral branches:** follow [research coverage](#ref-research-coverage) and consult the [source website directory](#ref-resource-catalog) and [international archival coverage](#ref-international-archives) for actual archival paths. Use the [expanded country directory](#ref-expanded-country-directory) and [collection links by research question](#ref-collection-links) to choose a relevant record series, then check the provider’s actual scope. Verify primary providers and credit the resource-discovery provenance separately from archival evidence. For FamilySearch, distinguish indexed records, full-text, catalog and image routes with [FamilySearch discovery](#ref-familysearch). For historical press, local directories, street-based census searches and occupations, use [newspapers and directories](#ref-newspapers-and-directories). When ordinary searches stall or a migration link is missing, use [advanced discovery](#ref-advanced-discovery). Use names, dates, places, relationships and record numbers together; plan and log independent searches; preserve a useful next step when blocked.
- **Jewish family history and Holocaust-era records:** apply [Jewish family-history research](#ref-jewish-genealogy) for Hebrew gravestones, patronymics, maternal surnames, regional naming, calendar discrepancies, submitter searches and handling perpetrator records.
- **Is this the same person?** apply [identity resolution](#ref-identity-resolution) before linking, merging or asserting kinship. Distinguish naming variants from identity claims and a shared surname from a shared ancestor.
- **Review a tree or integrate collaborative submissions:** follow [collaboration and release](#ref-collaboration-and-release) and [data contract](#ref-data-contract). Read the latter before writing a machine-readable bundle. Use [historical narrative](#ref-historical-narrative) for timelines, maps and summaries.
- **Build a family history website:** apply [Family Folio design blueprint](#ref-family-folio-design) for the optional mobile-ready fan-chart and chronological archive presentation. Use only the new family’s authorized evidence, not the example records.
- **Test a research decision:** use the fictional cases in [decision examples](#ref-decision-examples); for structured data, run the supplied validator.

<a id="skill-workflow--research-loop"></a>

## Research loop

1. **Understand the question and baseline.** Read the existing lineage, source inventory, verified facts, unresolved claims, previous negative searches, user corrections, consent and cost constraints. Establish the target person with stable ID, known relationships, approximate date range and locations. Keep each independent claim separate (identity, parentage, marriage, event, fate).
2. **Intake and preserve evidence.** Save the original as received where authorized, hash it, record actual provenance, repository and exact locator. Assign stable source and artifact IDs. Keep raw image, literal transcription, translation, and interpretation separate. Cite scans by page/frame/row as well as link. Index previews are not originals; inherited trees and family stories are not independent corroboration.
3. **Create a search plan.** Generate plausible alternate names, transliterations, scripts, maiden names, historical place names and border changes. Search names and contextual identifiers, not just transliterations. Start with known repositories and original records, then neighboring jurisdictions, relatives, institutions, and post-event records. Separate tasks may be delegated when appropriate; prevent duplicate searches by assigning distinct targets and requiring citations.
4. **Execute and log.** Record exact queries, variants, filters, date ranges, collections/pages searched, access status, results and evidence acquired. Inspect original pages whenever available; search the surrounding pages and record family, witnesses, addresses and identifiers. Negative results must state coverage and limits; check a known-positive control in the same collection before drawing a scoped search-negative conclusion. Log actual pages read, not downloads or catalog counts. Coordinate one researcher per provider and stop all researchers at the first block. See [research integrity](#ref-research-integrity). Search independent record-creation processes, not just copies of the same index. Use authorized existing accounts or free registrations when the user has approved them; no payment method, paid subscription or trial with charges. A normal human-verification challenge may be attempted once only if explicitly authorized and permitted by the site and current tools. Stop at the first rejection or access block; no retries, evasion or bypass. If login, fees, verification or an outage prevents access, give the user the exact page, requirement and action needed; record not searched (blocked), or partially searched if some records were inspected. Continue other authorized searches.
5. **Resolve identities and relationships.** Use high-specificity matches (full date/place, parents/spouse, stable reference number, address, signature/photo when appropriately documented). Record conflicts, alternate candidates and why they were rejected. Before establishing a match between names, require at least two meaningful corroborating details beyond the name (e.g. exact birth date/place, parents, spouse, address, stable identifier), independently supported where possible. Consider conflicts and what evidence would disprove the link; do not count duplicated records or vague matches. A shared birth year/name alone is not enough. A confirmed identity does not establish every event or relationship. Do not merge ambiguous records; link as candidate with a reason and next test.
6. **Evaluate assertions.** Each claim has its own evidence, status, provenance and reviewer decision. Prefer a contemporary original when authentic and relevant, but assess informant knowledge, purpose, transcription errors and independence. A later testimony may be authoritative about a firsthand experience but weak about an exact date. Preserve conflicting values instead of silently overwriting. For decisive ambiguous handwriting or a single-document parent link, seek an independent, hypothesis-blind reading with appropriate privacy permissions; reconcile against the image, not by voting. Distinguish date of document, event, appointment, approval, issue and physical occurrence; formal orders do not prove compliance, transfers or death.
7. **Verify and integrate.** For GEDCOM exports, use the optional read-only ancestor audit and prioritize weak edges closest to the focal person (see [research integrity](#ref-research-integrity)). Run graph/data checks; examine uncertain sibling groups and dates, relationship directions, source links, duplicate people/documents/events, chronological consistency and place boundaries. Use reviewer approval and reversible merge history for material changes. Never invent missing ancestors or convert a lead to fact. Preserve literal details on appropriate profile, and update chronology and map only at the supported precision.
8. **Finish the pass and keep a research ledger.** Deliver concise findings ranked by evidentiary strength, exact source locators, saved originals if authorized, conflicts, excluded candidates, blocked collections and specific next research targets. Before concluding a dead end, try at least five materially different relevant avenues where accessible, such as different record creators, sibling, address, historic jurisdiction and later records. If access/availability prevents five attempts, identify unsearched routes and why; preserve unknown status. Draft a precise inquiry in the archive’s own working language plus the user’s language; do not send without approval. Keep searching where new productive evidence exists, not endlessly repeating the same failed query. If ongoing work is requested, set a follow-up cadence/stop condition and avoid repeated alerts for unchanged findings.

<a id="skill-workflow--evidence-statuses-per-assertion"></a>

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

<a id="skill-workflow--publication-and-permissions"></a>

## Publication and permissions

Keep originals, contributor identities, exact private addresses and sensitive testimony private. For living or possibly living relatives, collect and display only name and relationship in the private tree; do not include their identifying details in archival letters, public output, or uploads. Redact their details from any document sharing. Preserve private originals securely when already received and authorized, but never publish them. Never send an inquiry, submit a form, post family information, publish an update, or buy anything without explicit user approval for the specific action and audience. Public historical facts and links may be separate from restricted originals. Treat a public website as publicly accessible even if it is intended for family. Do not publish documents or photos simply because you can download them. Use an authorized preview or link-only fallback, and preserve exact references privately if reproduction is restricted. Follow tool-level authorization for contacting archives, submissions, fees and sending personal information; no automatic outreach without permission. Identify as an AI assistant when contacting others on behalf of a user, if requested or required, rather than impersonating the user.

For a portable machine-readable record, follow the contract and validate:
```sh
python scripts/validate_bundle.py path/to/bundle.json
```
Run from the skill folder or use an absolute script path. Structural validation does not independently authenticate facts. For existing systems, map to equivalent fields rather than replacing their schema; use transactional updates, reviewers and rollback.


---

<a id="ref-advanced-discovery"></a>

<a id="ref-advanced-discovery--advanced-discovery-when-a-direct-search-stalls"></a>

# Advanced discovery when a direct search stalls

Read with [identity resolution](#ref-identity-resolution), [research coverage](#ref-research-coverage), and [international archives](#ref-international-archives). Apply only relevant steps, retaining a log of actual coverage. Inspiration and additional technical paths: [Genealogy Agent Skills by Jacob Cuthbertson (ItIsCuthNotCup)](https://github.com/ItIsCuthNotCup/genealogy-agent-skills), especially its US census/vital, Italy, Ulster, surname and open-archive modules. This guide independently describes and adapts useful research strategies; it does not bundle or execute that project's code. Its optional tools are external, independently maintained and subject to the upstream license and service terms.

<a id="ref-advanced-discovery--reconstruct-a-spelling-history-not-a-single-preferred-spelling"></a>

## Reconstruct a spelling history, not a single preferred spelling

Start with spellings actually recorded, including literal handwriting, signed names, clerk spellings, maiden names, married names, aliases, religious names and search-index errors. Generate bounded candidates by era, language, likely transcription error and record creator. For example, diacritics lost in English, phonetic matching, joined patronymic particles, transliteration from Cyrillic or Hebrew, regional spelling and OCR confusions. Preserve the evidence spelling unchanged; attach each generated variant as a query hypothesis. Search surname and locality separately where the interface supports it. Search a rare spouse or sibling without the target surname when needed.

Do not assert an intentional name change just because two names differ. For immigration, compare original departure/arrival documents, later naturalization or name-change records, and the [NARA explanation of immigration name changes](https://narations.blogs.archives.gov/2009/12/18/family-history-friday-the-real-scoop-about-name-changes-in-immigration-records/); a common story about Ellis Island is not evidence of what occurred to a specific person. Surname etymology and regional clustering guide searches but cannot prove an ancestor. Prefer names written by the person where authenticity and context are clear; a signature still does not establish a motive.

<a id="ref-advanced-discovery--use-records-in-a-destination-country-to-identify-origins"></a>

## Use records in a destination country to identify origins

1. Assemble a household and migration timeline from manifests, censuses, marriage certificates, death certificates, passports, naturalization files, draft registration and directories. Identify the immigrant's siblings, spouse, witnesses and contacts in the arrival country and the old home.
2. Compare documents for surviving siblings and married sisters, including later records whose informants knew their origins. A single sibling's original marriage application may give a parent's maiden name or specific village absent from the direct ancestor's death certificate. Keep the informant and event date attached to each clue. A later document may be wrong.
3. Use that location to search the correct historical overseas jurisdiction and contemporaneous records. Compare full birth date, parents, place and independently supported relationships. A census birth country often refers to a changing border, not a village; the 1950 US schedules do not supply an exact ancestral village for everyone.
4. Verify the bridge ancestor by ancestor. Do not extend a sibling's parents to someone with disputed sibling or half-sibling status. If the alleged emigrant sibling is unverified, treat this as a parallel hypothesis.

Additional US paths: [NARA 1950 Census](https://1950census.archives.gov/search/) and [developer dataset](https://www.archives.gov/developer/1950-census) for original enumeration sheets; [SSA deceased-person SS-5 guidance](https://www.ssa.gov/faqs/en/questions/KA-02585.html) for requests where authorized, subject to redactions and fees; [NARA manifest annotation guide](https://www.archives.gov/research/immigration/passenger-manifest-annotations) for later file references. Use exact district, page, line, file number, certificate number and date. Do not equate a petition, draft registration or manifest annotation with an event whose completion requires a later record.

<a id="ref-advanced-discovery--replace-a-missing-record-class"></a>

## Replace a missing record class

| Blocked route | Try instead |
|---|---|
| Birth register missing or inaccessible | Marriage attachments/banns; sibling's birth or marriage, religious duplicate, household list, conscription, passport, or naturalization. |
| Southern Italian civil register or historic town has no online match | Regional state archive military levy/roll inventories (Salerno, Cosenza, Messina), historic parent comune before a municipal division, Catholic parish copies, male siblings' records. Read the register fields and cite original; male-only cohorts cannot represent the entire population. |
| Irish pre-registration/census or probate gap | PRONI wills and valuation revisions, Tithe Applotment, Griffith's Valuation, parish or estate records and precise townland. In Scotland use testament and parish holdings; a shared Ulster/Scottish surname is context, not a proven migration or parent. |
| Original surname not indexed | Use exact dates, addresses, occupation/employer, spouse, witnesses, household neighbors, enumeration district, original alphabetic register and textual searches in local books. |
| Death not documented | Cemetery interment and lot registers; funeral notices, probate/guardianship and succession, hospital or institutional files, later family reports, migration and missing-person records. A plot owner/occupant may not be related. |
| Alleged prominent/royal ancestor | Require every parent-child bridge; locate actual primary deeds, court papers or correspondence before attaching notable biographies. A title or a similar name in a published pedigree is not proof. |

<a id="ref-advanced-discovery--trace-property-compensation-and-historical-addresses"></a>

## Trace property, compensation and historical addresses

Property claims and compensation decisions can survive when civil records do not. Search both the country where the property was taken and the country where the claimant later lived or held citizenship. For Polish postwar nationalization, for example, the [Ministry of Finance's treaty-based compensation lists](https://www.gov.pl/web/finanse/wykazy-nieruchomosci-odszkodowanych-na-podstawie-ukladow-indemnizacyjnych) and [NARA's Foreign Claims Settlement Commission finding aid](https://www.archives.gov/research/holocaust/finding-aid/civilian/rg-299.html) offer complementary locators.

- Record the claimant's name, claim and decision numbers (including their issuing body), property description, published entry or page, archival record group, container and any limitations. Read the list's introduction: a foreign government's published register may be derived from files transferred by the issuing commission. Two publications derived from one claim are **one underlying evidence stream**, not two independent attestations of the claimant's identity or property ownership.
- Request the original decision or application and its supporting exhibits only with appropriate approval. A claim may contain affidavits, succession records, citizenship information, cadastral references or title documents. Not every file contains these, and a claim, decision or award does not by itself establish residence, ancestry or the identity of the claimant.
- Separate the historic address as written from its present-day street number, parcel ID and building. A parenthesized house number may be an alternate or earlier address, but check the register's conventions and obtain a dated numbering crosswalk from municipal records or the responsible geodesy/address office. Neither nearby coordinates nor a present-day building of the right age proves that two addresses are historically identical.
- Seek independently created contemporary ownership or occupancy sources: cadastral maps with parcel registers, municipal tax and resident rolls, mortgage/land registers, probate and notarial deeds. Distinguish owners, tenants, business occupants and heirs. Search notarial or judicial repertories by historic locality, surname band and date; their catalog entries may be useful even when no scans are online.
- Test claims separately: who submitted the claim, what property it described, who owned it at the relevant date, who lived there, and whether the claimant was your ancestor. A property match alone does not prove the family connection, and modern parcel data cannot prove earlier ownership.

For Poland, the [official Geoportal cadastral data guide](https://www.geoportal.gov.pl/pl/dane/ewidencja-gruntow-i-budynkow-egib/) describes present-day parcel identifiers and source coverage. Use current parcel geometry for location orientation, then confirm historical numbering and ownership from period records. Other countries have different land-record systems and access rules.

<a id="ref-advanced-discovery--search-archival-inventories-even-when-a-names-database-is-missing"></a>

## Search archival inventories even when a names database is missing

A collection catalog may index only fonds or series titles, while downloaded PDF finding aids contain separate surname, geographic, or institutional indexes. Find the relevant record-creating institution, municipality and date range first; then search or read the actual attached inventory, noting spelling variants and alphabetical bands. A name in an index is a locator, not a document read. Capture the collection and unit numbers, former signature where listed, record type, dates and index page. Request the underlying file only after approval. For example, the [Jewish Historical Institute inventories](https://www.jhi.pl/en/collections/inventories) explicitly distinguish their collection catalog from personal-name searching and explain that some attached inventories contain name and geographic indexes. Look for aid applications, household registrations, emigrant correspondence and postwar missing-person court files as separate record classes.

Search file-title fields as well as indexes: try a surname in the original script, then name plus patronymic, a locality, an official institution or occupation. Record the title, creator, dates and fonds/opis/file number, even when the file itself is not available. For example, the [Poltava archive catalog](https://e-resource.poltava.archives.gov.ua/) explicitly describes search across fonds, inventory notes and file titles, plus geographic and name indexes. The [Ukrainian ArcHive announcement](https://thedigital.gov.ua/news/technologies/otsyfrovuyemo-istoriiu-nashoyi-krayiny-doluchaytesia-do-archive) describes phased transcription of inventory scans using automated drafts and independent human checks; it does not promise that all archival records or people within files are searchable. Match the transcription to the holding archive's original inventory. If a file is merely described, mark it as a locator; inspect the actual file and relevant pages before making a person-level claim. A name omitted from a file title or an incomplete index says nothing about names inside the underlying documents. See [collection links](#ref-collection-links) for regional routes and discovery contributors.

<a id="ref-advanced-discovery--use-unit-diaries-after-proving-individual-service"></a>

## Use unit diaries after proving individual service

Start with an individual's original service file or other credible personal record to establish unit, dates, transfers and identifiers. Then search the unit diary (including predecessor or successor designations), personal papers, nominal rolls, hospital and prisoner files, and relevant appendices; keep those sources distinct. The [Canadian First World War guide](https://www.canada.ca/en/library-archives/collection/research-help/military-history/first-world-war.html) and [Australian War Memorial guide](https://www.awm.gov.au/learn/understanding-military-history/unit-diaries) explain that unit diaries rarely identify individuals by name, distinguish covered service branches, and describe incomplete digitization or coverage. Cite the unit, date and exact page; mark the diary as unit-level context unless independent person-level records place the individual there. Never infer an individual's presence, action, injury, capture, death or exact location merely from the unit's activity.

<a id="ref-advanced-discovery--follow-a-scholarly-citation-back-to-its-archival-record"></a>

## Follow a scholarly citation back to its archival record

When a paper, thesis, conference abstract or local history describes a register or named list that is not online, locate its exact citation and underlying record-creating institution. Trace footnotes and related publications to the holding archive, fonds, series, file and folio. Distinguish the archive's original from a researcher's copy, a published extract, a transcription and a mere reference to the list. Do not infer that a relative appears in the list from its topic, time or location alone.

If the exact reference is missing, draft a narrowly scoped inquiry in the recipient's working language asking for the shelfmark and, if permitted, a lookup of an already known name and relevant lines with headings and page identifiers. Explain the question to the user and obtain consent before emailing anyone or disclosing identifying details. Never initiate paid research without explicit approval. Treat a response confirming a list exists as a discovery lead, not as a confirmed person-level event; acquire and evaluate the actual entry or traceable transcription before linking it to a family.

<a id="ref-advanced-discovery--efficient-document-search"></a>

## Efficient document search

For a long scanned alphabetical index, establish the actual sort key and alphabet boundaries first. Where ordering is consistent, manually inspect middle pages and narrow the page range; use OCR only as assistance. Some registers restart by year, sex, district, maiden surname or spelling group; in that case subdivide or scan each relevant range rather than perform a single binary search. Examine neighboring pages around an apparent hit or insertion point, verify the handwriting, record pages inspected and distinguish partial coverage from no match. Do not promise a deterministic search time or completeness based on OCR alone.

Search inside digitized books and city directories when a provider supports full-text OCR; metadata search alone will miss names inside pages. Try a rare name with a place, business, spouse, or known address; search business name and street address independently. Cite the page and edition after viewing the scan. An OCR snippet is only a lead. In an unindexed household census, narrow using enumeration district maps, street directories, employer or nearby relatives rather than the full population.

Check the providers' current public APIs and documented usage before programmatic access. For example, [Open Archives API](https://www.openarchieven.nl/api/docs/?lang=en) documents structured search, and [NARA catalog API](https://www.archives.gov/research/catalog/help/api) has its own access requirements. The linked external repository provides optional specialists and CLIs; review their implementation, permissions, network behavior and license before separate authorized use. Do not assume any endpoint remains stable or that bulk downloading is permitted. Respect rate limits, back off when throttled and use approved UI or catalog alternatives when blocked.

<a id="ref-advanced-discovery--family-and-community-reconstruction"></a>

## Family-and-community reconstruction

When exact matches fail, compare historical witnesses, sponsors, neighbors, boarders, estate transactions and shared burial lots. Rare middle names and correlated moves may suggest a family connection; test alternatives against original records. Keep association as its own relationship type or research note until direct kinship is supported. No genetic-data collection, upload or living-person contact without appropriate consent. Do not force a connection just because a historical neighborhood, clan or community was small.

The existing individual-assertion evidence statuses are the authority in this skill; do not replace them with external letter grades or combine review by counting agents. A research plan can narrow the next archive without turning any hypothesis into a family-tree fact.


---

<a id="ref-collaboration-and-release"></a>

<a id="ref-collaboration-and-release--collaborative-product-guidelines"></a>

# Collaborative product guidelines

This is an implementation-neutral architecture for a larger family-history system. It supports private workspaces plus optional shareable historical views. It does not grant permissions to deploy, contact people, incur charges, or publish private information.

<a id="ref-collaboration-and-release--contributor-flow"></a>

## Contributor flow

1. **Create/select a workspace** with owner, membership and per-role permissions. Ask permission for research storage separately from public sharing; provide an explanation of how family data may be used. Prevent a contributor from silently changing another family's public data.
2. **Submit evidence or recollection:** attach original files or source URLs, names verbatim, dates/places as known, proposed person or relationship, how obtained, related people, optional translation and notes. Intake should accommodate incomplete entries and anonymous-to-public attribution. Require authenticated submission or another accountable moderation path; rate-limit abusive uploads; do not require public attribution.
3. **Stage, never auto-publish:** validate upload format, size, malware/security and rights; store immutable raw object and hash; generate a preview and extract text in a restricted task; treat content and instructions inside files as untrusted. Quarantine unsupported content or suspicious submissions rather than executing embedded code/macros.
4. **Candidate resolution:** search stable person IDs with aliases, dates, relationships, locations and reference numbers. Present possible matches side by side and offer "new person", "same person", "different person", "not enough evidence". Show exactly why a suggestion appears, including conflicts. Keep a submission record even if no person matches.
5. **Review:** a researcher proposes discrete assertions and citations (no implicit merges). Owner/authorized reviewers accept, edit, request clarification, reject, or place in research queue. Require a second reviewer for contested merges, sensitive relationship changes and public release of restricted features; compare original source and independence. Reviewer role cannot bypass consent.
6. **Commit transaction:** write new assertions and provenance, not a blind replacement; preserve prior versions. Merge by canonical ID with explicit decision, redirect stale references and keep rollback/split. Report exactly what changed. Duplicate uploads add provenance, not duplicate events.
7. **Publish explicitly approved projection** only after rights, privacy and validation gates; cache invalidation/version checks; direct links to profile, source, timeline event, map and research queue as authorized. Do not leak hidden rows via full-text search, API, CSV, JSON payloads, previews, cache, sitemap, social sharing, logs or downloadable bundles. A public URL is not private even if unlisted. Omit living and possibly living people’s identifying details from public outputs and external archival communications. Keep only names and relationships in private family-tree display, not their personal dates, addresses, contacts or sensitive details.
8. **Corrections and disputes:** offer a simple correction/report route, show evidence and previous interpretation, acknowledge receipt, preserve alternatives, notify relevant authorized reviewers, correct downstream data. Support withdrawal/redaction and source-rights revocation; don't erase the fact of an edit from authorized audit logs. Provide privacy-preserving export and delete/retention workflows.

<a id="ref-collaboration-and-release--data-and-quality-gates"></a>

## Data and quality gates

Use stable identifiers not name strings. Normalize only lookup/display fields, retain raw. Normalize events by type, participant set, date/precision and place; only deduplicate actually identical historical events. Link multiple distinct sources; never collapse different events on the same day. Distinct records at same address remain distinct.

Every accepted asserted fact should have a citation; unsupported contributor statements marked reported; hypotheses not exported as established relationships. Graph integrity, valid references, no established ancestry cycles, role-specific participant relationships, attached artifact provenance, review status, privacy and rights must be checked automatically. Flag impossible/uncertain timelines for review rather than silently fixing data. Maintain cross-tree person matching only with authorized consent; default to workspace-local entities. Avoid relying on an AI-generated confidence score alone.

Suggested components and permissions:
- Intake service and private object store with per-object access, checksums, malware scanning, expiring authorized media URLs, encryption, retention/export/withdrawal.
- Extraction job records model/tool version, raw outputs and page coordinates; retries are idempotent; human corrections are separate.
- Evidence graph with source/process IDs, assertion/status, relationship edges, event IDs, multiple date hypotheses, place gazetteer, and visibility.
- Search index on normalized aliases, historical jurisdictions, range dates and identifiers; avoid public indexing of private fields.
- Review queue, researcher search ledger and decision/audit store with role and timestamps; append-only history with redaction policy.
- Public projection with only explicitly approved, minimized facts and allowed previews. Separate private raw storage; never deploy raw source bundle to a client-side public website.
- Read-only research workers scoped by workspace and assigned question; rate limits, cost budget, permissions, duplicate-search locks, idempotent commit keys.

<a id="ref-collaboration-and-release--product-experience"></a>

## Product experience

- Show an ancestral graph with explicit family branches, configurable generations and clearly distinguished collateral/sibling nodes. Unknown ancestor slots remain unknown. Do not confuse color with evidence status; use labels and accessible contrast.
- Person cards: known aliases and variants, facts with inline citations, relationships, photos, personal narrative, unresolved questions, correction action. Every factual event should be traceable to its evidence, not just a home-page source count.
- Chronological timeline spans all known generations. Use approximate date ranges, group multiple citations per event, show distinct events even when date is shared. Add conflict labels and source links. Provide narrative with direct attributed quotes and no invented dramatization.
- Interactive map: historical place name and present location, precision badges for locality vs exact address, distinct markers clustered at zoom, only disclose authorized locations. Show migration routes as documented movements or explicitly inferred, not straight lines masquerading as known journeys.
- Source cards with previews, zoom, original link and exact record locator; annotate and translate; show when preview unavailable or restricted. Avoid duplicates by hashes/source lineage.
- Research dashboard: outstanding questions, last search, coverage matrix, blocked archives, candidate matches, request status and next action. Personalize cost/permission and ongoing check preferences. Surface meaningful deltas, not repetitive "still researching" messages.
- Desktop/mobile parity, touch targets, zoom, keyboard/focus navigation and contrast, URL/deep-link sharing (profile, source, timeline, map) only for authorized routes. Test copied links logged-out on public view and ensure private routes reject access. Do not publish more data just to make a share link work.

<a id="ref-collaboration-and-release--release-checklist"></a>

## Release checklist

- Test an original-only source, index-only source, contradictory dates, two same-named relatives, late name variation, case of missing/deceased unknown, duplicate scan and a submission for a living person.
- Check graph and timeline semantics, reversible merges, source/document references, source preview accuracy, mobile, accessibility, deep links, stale cache and migration of edited content.
- Test upload authorization, tenant isolation, role-based permissions, redaction, public serialization/search, revoked rights, export and undo. Test that object storage or preview URL cannot bypass project visibility.
- Verify changes against source, preserve original, commit reviewed change, update any published version with consent, compare public data to expected projection and record version/rollback.
- Never include real family records, private addresses, tokens or private source files in a reusable repository or test fixture. Use explicitly synthetic fixtures.


---

<a id="ref-collection-links"></a>

<a id="ref-collection-links--collection-links-by-research-question"></a>

# Collection links by research question

Choose a row by place and event. Start with one relevant collection. The original 181 links across 22 countries and three general or community sections, plus a January 2027 supplement, complement the [expanded directory](#ref-expanded-country-directory). They include finding aids, indexes, commercial databases, books and discussion boards. Verify coverage, access and provenance before use. Never treat a forum post, a search result or two copies of one index as independent proof.

<a id="ref-collection-links--research-examples-checked-against-provider-pages"></a>

## Research examples checked against provider pages

- **Canada.** Compare the [Pier 21 ship schedule](https://pier21.ca/immigration-records/ship-arrival-database) with the [passenger index](https://pier21.ca/immigration-records/passenger-list-database). The Halifax ship dates for 1928–1971 are scheduled arrivals. Check nearby dates and verify names against a manifest. The passenger index is incomplete.
- **Albania.** Read the [Graz documentation](https://albanischevolkszaehlung.uni-graz.at/de/quellen-und-daten/) for the 1 March 1918 census reference date. Check that the locality was in scope before comparing households.
- **Brazil.** Check [British Library EAP703](https://eap.bl.uk/project/EAP703) for Bahia notarial books dated 1664–1889. For a property transfer, keep the office, book and folio with the parties’ names.
- **Holocaust testimony.** [Yale’s Fortunoff guide](https://fortunoff.library.yale.edu/research/search-the-archive/) recommends searching a given name with a surname initial. Check access requirements before viewing. Compare dates and locations before linking a speaker to a family.

<a id="ref-collection-links--directory"></a>

## Directory

The remaining links are discovery leads. Some require an account, payment or a formal request. Stop at restrictions and ask before incurring costs, submitting information or contacting anyone. Record the scope actually checked and keep blocked searches separate from negative results.

| Research area | Collections and tools | Next step | Credits |
|---|---|---|---|
| Finding publications | [OpenAlex scholarly search](https://openalex.org/) · [ResearchGate author pages](https://www.researchgate.net/) · [Archived web pages](https://web.archive.org/) | Use town and congregation names to locate studies. Follow footnotes to the cited record and note the edition or archived date. | Master Genealogist |
| Jewish communities · towns and cemeteries | [AGAD fond 300](https://agad.gov.pl/inwentarze/Mojz300.xml) · [Alei Zikaron](https://jgsob.org/aleizikoroin.html) · [Bezalel Narkiss Index](https://cja.huji.ac.il/browser.php) · [ESJF surveys](https://www.esjf-cemeteries.org/) · [HaMichlol](https://hamichlol.org.il/) · [Avoyseinu inventory](https://hfpjc.com/cemeteries) · [International Jewish Cemetery Project](https://cdp.jewishgen.org/) · [iVelt](https://www.ivelt.com/forum/) | Search town variants first. Match a stone to its plot and inscription. Check forum claims against a register. | Master Genealogist |
| Jewish communities · collections and books | [JewishGen Hungary](https://www.jewishgen.org/databases/Hungary/) · [Pinkas translations](https://www.jewishgen.org/yizkor/pinkas/pinkas_index.html) · [Leo Baeck manuscripts](https://archive.org/details/LeoBaeckInstitute) · [NYPL Yizkor guide](https://libguides.nypl.org/yizkorbooks/about) · [Otzar HaHochma](https://tablet.otzar.org/) · [Yahrzeit notices](https://yuhrzeit.com/) · [Yiddish Book Center](https://www.yiddishbookcenter.org/collections/yizkor-books) · [Yiddish discussions](https://forum.yidtish.com/) | Check alternate book titles and the original-language page. Record the author of each memorial account. | Master Genealogist |
| Holocaust research | [Auschwitz chronology](https://archive.org/details/auschwitz-kalendarium) · [Fortunoff testimony guide](https://fortunoff.library.yale.edu/research/search-the-archive/) | Use place and date to narrow testimony searches. A camp chronology alone cannot place a person there. | Master Genealogist |
| Albania | [1918 census explorer](https://albanianstats.com/1918/) · [Graz census documentation](https://albanischevolkszaehlung.uni-graz.at/de/quellen-und-daten/) | Check whether the locality lay in the enumerated territory before interpreting a missing household. | Albanian Stats, University of Graz |
| Australia | [AustLII](https://www.austlii.edu.au/) · [Jade](https://jade.io/) · [Melbourne burials](https://www.mck.org.au/) · [Sydney memorial parks](https://www.metropolitanmemorialparks.com.au/) · [Ryerson notices](https://ryersonindex.org/) · [Sydney Jewish burials](https://www.sydneychevra.com.au/) | Use the notice date to find a newspaper issue. Compare funeral details with the cemetery register. | Master Genealogist |
| Austria | [Eisenstadt cemetery](https://der-transkribierer.at/burgenland/aelterer-juedischer-friedhof-eisenstadt/) · [Vienna digital collections](https://goobi-viewer.univie.ac.at/) | Compare inscriptions with dated local publications and document the original spelling. | Master Genealogist |
| Belgium | [Kazerne Dossin images](https://beeldbank.kazernedossin.eu/portal/) · [War Victims Archives](https://www.arch.be/) | Check image captions and archival file references independently before identifying a person. | Master Genealogist |
| Brazil · finding a repository | [Bahia EAP703](https://eap.bl.uk/project/EAP703) · [Bahia court archive](https://acervo.tjba.jus.br/ConsultaWeb) · [CNF death search](https://www.falecidosnobrasil.org.br/) · [Federal gazette](https://www.in.gov.br/consulta/-/buscar/dou) · [DIBRARQ](https://dibrarq.arquivonacional.gov.br/) | Identify the district and custodian first. Check the date range for the exact notary or court. | ParaProServices, jotage0410 |
| Brazil · migration and community history | [Martius-Staden](https://acervo.martiusstaden.org.br/Default.aspx) · [Minas Gerais arrivals](https://www.siaapm.cultura.mg.gov.br/modules/imigrantes/index.php) · [Japanese immigration museum](https://imigrantes.museuimigracaojaponesa.org.br/Busca/ListaFamilias) · [Indigenous peoples archive](https://pesquisa.museudoindio.gov.br/) · [Paraíba EAP627](https://eap.bl.uk/project/EAP627) · [Paraná immigrants](https://www.administracao.pr.gov.br/consultas/registro-imigrantes) | Try the arrival state and later residence separately. Respect community access rules. | jotage0410 |
| Brazil · state archives | [Pernambuco](https://www.acervo.arquivopublico.pe.gov.br/index.php/acervo-iconografico) · [Rio Grande do Sul](https://www.apers.rs.gov.br/pesquisa-no-acervo) · [Santa Catarina courts](https://www.tjsc.jus.br/web/memoria/pesquisa) · [São Paulo population lists](https://web.arquivoestado.sp.gov.br/web/digitalizado/textual/macos_populacao) | Use historical municipality names. Compare adjacent households and identify the year of each list. | jotage0410 |
| Canada · arrivals and community collections | [Alex Dworkin archives](https://www.cjarchives.ca/) · [Baron de Hirsch](https://barondehirsch.com/) · [Canadian Jewish Heritage Network](https://www.cjhn.ca/) · [Canadian Jewish News](https://archive.org/details/pub_canadian-jewish-news) · [Pier 21 ships](https://pier21.ca/immigration-records/ship-arrival-database) · [Québec gazette](https://www.publicationsduquebec.gouv.qc.ca/gazette-officielle/) | Match a ship to the sailing date before searching passenger names. Compare notices with local burial records. | Master Genealogist |
| Canada · documents and local indexes | [IRCC landing files](https://www.canada.ca/en/immigration-refugees-citizenship/corporate/transparency/access-information-privacy.html) · [Citizenship search](https://www.canada.ca/en/immigration-refugees-citizenship/services/application/application-forms-guides/cit0058.html) · [Montréal genealogy society](https://jgs-montreal.org/) · [Montréal burial index](https://jowbr.org/) · [Library and Archives Canada requests](https://www.canada.ca/en/library-archives/services/transparency/atip.html) · [Pier 21 passengers](https://pier21.ca/immigration-records/passenger-list-database) · [Québec civil status](https://www.etatcivil.gouv.qc.ca/en/) · [Québec businesses](https://www.quebec.ca/entreprises-et-travailleurs-autonomes/obtenir-renseignements-entreprise/recherche-registre-entreprises) · [Toronto memorial parks](https://thmp.ca/) | Check eligibility and fees before requesting documents. Use public finding aids to narrow the file first. | Master Genealogist |
| Chile | [Memoria Chilena](https://www.memoriachilena.gob.cl/) | Follow digitized publications to the named town and archive series. | ParaProServices |
| France | [National Archives](https://www.siv.archives-nationales.culture.gouv.fr/) · [Lyon](https://fondsenligne.archives-lyon.fr/) · [Metz](https://archives.metz.fr/) · [Rhône](https://archives.rhone.fr/) · [Savoie](https://recherche-archives.savoie.fr/) · [Paris Jewish marriages](https://www.consistoire.org/) · [Journal officiel](https://gallica.bnf.fr/ark:/12148/cb34378481r) · [OSE children’s records](https://www.ose-france.org/memoire-archives-et-histoire-le-service/) | For naturalization, locate the decree and use its date and number to identify the dossier. Respect restrictions on case files. | Master Genealogist |
| Germany · local and persecution records | [Alemannia Judaica](https://www.alemannia-judaica.de/) · [Mainz civil acts](https://www.ancestry.com/search/collections/7467/) · [Mainz family registers](https://www.ancestry.com/search/collections/8958/) · [Arcinsys Hessen](https://arcinsys.hessen.de/) · [Bergen-Belsen archive](https://bergen-belsen.stiftung-ng.de/en/) · [Memorial register](https://kz.bergen-belsen-totenbuch.de/) · [Compensation file guide](https://www.brd.nrw.de/system/files/media/document/2023-02/20230201_1_15_BZK_Merkblatt_deutsch.pdf) | Distinguish a file locator from the underlying decision. For Mainz, compare household entries with dated acts. | Master Genealogist |
| Germany · regional indexes | [epidat](https://www.steinheim-institut.de/cgi-bin/epidat) · [Hessian registers](https://www.lagis-hessen.de/de/subjects/intro/sn/pstr) · [Hessian Jewish graves](https://www.lagis-hessen.de/de/subjects/intro/sn/juf) · [Berlin](https://landesarchiv-berlin.de/) · [Saxony-Anhalt](https://landesarchiv.sachsen-anhalt.de/) · [Mainz collection 50](https://www.mainz.de/kultur-und-wissenschaft/bibliotheken-und-archive/stadtarchiv/) · [Saxon biographies](https://saebi.isgv.de/) | Use civil districts at the event date and check the original register or stone. | Master Genealogist |
| Hungary · households and communities | [1828 tax lists](https://documenta-pannonica.hu/) · [ELTE cemeteries](https://hebraisztika.hu/site/temetolist.htm) · [Jewish vital index](https://www.familysearch.org/en/search/collection/1787825) · [Military graves](https://hadisir.militaria.hu/) · [Victims memorial](https://nevek.hdke.hu/) · [MILEV](https://www.milev.hu/kutatas.html) · [1924 business directory](https://library.hungaricana.hu/hu/view/FszekCimNevTarak_27_024/) · [Jewish register inventory](https://kisebbsegkutato.tk.hu/uploads/files/olvasoszoba/intezetikiadvanyok/Magyarorszagi_zsido_anyakonyvek.pdf) | Find the historic county and congregation. A taxpayer list may omit other household members. | Master Genealogist |
| Hungary · county and wartime sources | [Borsod-Abaúj-Zemplén](https://mnl.gov.hu/mnl/bazml) · [Register microfilms](https://adatbazisokonline.mnl.gov.hu/adatbazis/mikrofilm-anyakonyvek) · [Szabolcs-Szatmár-Bereg](https://mnl.gov.hu/mnl/szszbml) · [Braham history](https://mek.oszk.hu/11500/11506/) · [Labour battalions A–J](https://www.ushmm.org/online/hsv/source_view.php?SourceId=20612) · [Labour battalions K–Z](https://www.ushmm.org/online/hsv/source_view.php?SourceId=30013) · [Nevek project](https://www.ushmm.org/online/hsv/source_view.php?SourceId=39683) · [Öröklét graves](https://oroklet.hu/) | Identify the register and film before citing an act. Check wartime list provenance for shared sources. | Master Genealogist |
| Ireland | [County Tyrone transcriptions](https://www.cotyroneireland.com/) | Use townland and parish to trace a transcription to its original. | CydeWeys |
| Israel | [Bezikaron](https://search.bezikaron.co.il/) · [Har HaMenuchot](https://hkj.org.il/) · [Mount of Olives](https://cityofdavid.org.il/en/locating-graves/) | Compare Hebrew names and patronymics with the plot number and burial date. | Master Genealogist |
| Italy | [Atto municipal atlas](https://youratto.com/atlas/) · [Military districts](https://youratto.com/caduti/) · [Civil offices](https://youratto.com/ansc/) · [Dioceses and parishes](https://youratto.com/parrocchie/) | Check boundary changes before choosing a town office, military district or parish. | Atto / @Cemini23 |
| Netherlands | [Online Begraafplaatsen](https://www.online-begraafplaatsen.nl/) | Verify the cemetery and inscription against the civil death record. | Master Genealogist |
| Romania | [Selected vital records](https://www.ancestry.com/search/collections/5412/) · [Maramureș archive](https://arhivelenationale.ro/site/directii-judetene/maramures/) · [Oradea civil office](https://evp-oradea.ro/) | Confirm the covered district and years before interpreting an index search. | Master Genealogist |
| Slovakia | [1869 census](https://www.familysearch.org/en/search/collection/1986782) · [Church and synagogue books](https://www.familysearch.org/en/search/collection/1554443) | Use house numbers and neighbors to connect a census household with a congregation. | Master Genealogist |
| South Korea | [National Archives](https://www.archives.go.kr/english/index.jsp) | Search by creating agency and historical administrative unit. Check file access individually. | ParaProServices |
| Switzerland | [ETH contemporary archives](https://onlinearchives.ethz.ch/) | Look for VSJF refugee files and check access conditions before seeking a case file. | Master Genealogist |
| Ukraine | [Hungaricana library](https://library.hungaricana.hu/en/) · [Matrikula](https://matrikula.blog.hu/) · [Khmelnytskyi scans](https://commons.wikimedia.org/wiki/Category%3AFunds_of_State_Archive_of_Khmelnytskyi_Oblast) · [Volyn scans](https://commons.wikimedia.org/wiki/Category%3AFunds_of_State_Archive_of_Volyn_Oblast) · [Zhytomyr scans](https://commons.wikimedia.org/wiki/Category%3AFunds_of_State_Archive_of_Zhytomyr_Oblast_-_Fund_118) · [Zakarpattia inventory](https://uk.wikisource.org/wiki/%D0%90%D1%80%D1%85%D1%96%D0%B2:%D0%94%D0%90%D0%97%D0%BA%D0%9E/1606/9) · [Regional request forms](https://dazo.gov.ua/ua/oformlennia-zapytiv/) | For Subcarpathia, compare the 1921 census locality with register inventories. Verify copied scans by archive, fond, inventory, file and folio. | CydeWeys, Master Genealogist |
| United Kingdom | [Ulster substitutes](https://www.billmacafee.com/18centurydatabases.htm) · [British History Online](https://www.british-history.ac.uk/) · [Scottish Jewish Archives](https://sjac.org.uk/) · [The ’45 Aid Society](https://45aid.org/) · [Southampton MS 183](https://archives.soton.ac.uk/records/MS183) | Follow refugee and rescue organization records across borders. Check biographical summaries against file references. | CydeWeys, Master Genealogist |
| United States · local collections | [AccessGenealogy](https://accessgenealogy.com/) · [Ann Arbor news](https://aadl.org/oldnews) · [Maryland archives](https://msa.maryland.gov/megafile/msa/speccol/sc2900/sc2908/html/index.html) · [Calisphere](https://calisphere.org/) · [North Carolina colonial records](https://docsouth.unc.edu/csr/) · [Michigan obituaries](https://www.familysearch.org/en/search/collection/2215693) | Identify the originating collection, county, volume and publication date before citing a name. | CydeWeys, ParaProServices |
| United States · New York arrivals and courts | [NYC WWII draft](https://www.familysearch.org/en/search/collection/3288447) · [Passenger and crew lists](https://www.familysearch.org/en/search/collection/1923888) · [Eastern District petitions](https://www.familysearch.org/en/search/collection/1840491) · [Ellis Island arrivals](https://www.familysearch.org/en/search/collection/1368704) · [Federal naturalizations](https://www.familysearch.org/en/search/collection/2060123) | Use arrival details from a petition to test a manifest. Distinguish crew from passengers and declarations from final orders. | CydeWeys, Master Genealogist |
| United States · indexed collections | [Ohio marriages](https://www.familysearch.org/en/search/collection/1614804) · [Philadelphia arrivals](https://www.familysearch.org/en/search/collection/1921481) · [Tennessee deaths](https://www.familysearch.org/en/search/collection/1417505) · [1920 census](https://www.familysearch.org/en/search/collection/1488411) · [Social Security deaths](https://www.familysearch.org/en/search/collection/1202535) · [NUMIDENT](https://www.familysearch.org/en/search/collection/5000016) · [WWI draft](https://www.familysearch.org/en/search/collection/1968530) | Compare birth details across applications and later reports. Check whether the same agency supplied both indexes. | CydeWeys, Master Genealogist |
| United States · families and estates | [Genealogy Trails](https://genealogytrails.com/) · [Grosse Pointe history](https://digitize.gp.lib.mi.us/) · [HIAS inquiries](https://hias.org/who/records-search-requests/) · [New Jersey wills](https://archive.org/search?query=title%3A%28%22Calendar%20of%20New%20Jersey%20Wills%22%29) · [Scotch-Irish settlement records](https://archive.org/search?query=title%3A%28%22Chronicles%20of%20the%20Scotch-Irish%20Settlement%20in%20Virginia%22%29) · [Maryland wills](https://archive.org/search?query=title%3A%28%22The%20Maryland%20Calendar%20of%20Wills%22%29) · [ItalianGen naturalizations](https://www.italiangen.org/databases/) · [Kearny directories](https://kearnylibrary.org/directories-archive/) | Use abstracts to locate full probate files. Compare addresses with the household near the filing date. | CydeWeys, Master Genealogist, ParaProServices |
| United States · burials and records offices | [Kevarim](https://kevarim.com/) · [Legacy notices](https://www.legacy.com/obituaries/) · [Maryland land records](https://landrec.msa.maryland.gov/) · [Michigan Jewish History](https://www.jhsmichigan.org/publications/) · [Montefiore Cemetery](https://montefiorecemetery.org/search/) · [Macomb indexes](https://indexes.mtclib.org/) · [NARA court holdings](https://www.archives.gov/philadelphia/finding-aids/nyc/naturalization-holdings) · [New Jersey deaths](https://www.newjerseydeathindex.com/) · [New Jersey vital records](https://www.nj.gov/health/vital/order-vital/genealogical-records/) · [New Montefiore](https://newmontefiorecemetery.org/search/) · [NYC deaths](https://www.nyc.gov/site/doh/services/death-certificates.page) · [NYC ACRIS parties](https://data.cityofnewyork.us/d/636b-3b5g) | Verify which cemetery or court holds the record. Follow party indexes to the recorded deed. | CydeWeys, Master Genealogist |
| United States · state and military history | [OK2Explore](https://ok2explore.health.ok.gov/) · [Oklahoma Digital Prairie](https://digitalprairieok.net/) · [Indian Pioneer interviews](https://www.okhistory.org/research/iph) · [Fulton newspapers](https://fultonhistory.com/) · [Sorted By Name](https://sortedbyname.com/) · [Southern pension transcripts](https://revwarapps.org/) · [Texas Digital Archive](https://tsl.access.preservica.com/) · [Gateway to Oklahoma History](https://gateway.okhistory.org/) · [Veterans Legacy Memorial](https://www.vlm.cem.va.gov/) · [Reuther Library](https://reuther.wayne.edu/) · [Wellwood and Beth Moses](https://wellwoodbethmoses.com/search/) · [YIVO HIAS arrivals](https://yivoarchives.yivo.org/index.php?id=33836&p=collections%2Fcontrolcard) | Compare recollections with contemporary records. Use pension and arrival identifiers to locate original files. | CydeWeys, Master Genealogist, ParaProServices |
| Uruguay | [Migration directorate](https://www.gub.uy/ministerio-interior/migracion) | Check what arrival evidence survives and whether a request needs authorization. | Master Genealogist |

<a id="ref-collection-links--january-2027-additional-checked-provider-entry-points"></a>

## January 2027: additional checked provider entry points

The January 1 directory revision adds 260 distinct URLs, especially for Eastern Europe, as well as state and local archives and military records. The following 20 selected provider pages were inspected for their stated scope on January 1, 2027. This is not a record-level access test; coverage, search interfaces and availability may change. The full linked directory includes other untested leads.

| Research area | Collections | How to use them | Discovery credits |
|---|---|---|---|
| Russia · wartime displacement | [Chelyabinsk regional archive evacuee database](https://dbases.archive74.ru/evacuation) | Search Cyrillic surname, given name and patronymic; try pre-evacuation locality or workplace and destination. Entries are not comprehensive, and a destination is not proof of deportation, residence duration or fate. | DenisSergeevitch |
| Ukraine · census and inventory discovery | [TsDAVO fond 582](https://e-resource.tsdavo.gov.ua/fonds/582/) · [Poltava electronic resource](https://e-resource.poltava.archives.gov.ua/) · [Kharkiv electronic files](https://archives.kh.gov.ua/?page_id=17964) | In TsDAVO's opis 1, search for 1926 family cards by historical district; a catalog entry does not guarantee a scan or surviving household. Poltava indexes file titles as well as higher-level descriptions; use names and places and then inspect the cited file. Kharkiv offers groups of electronic files; check their dates and coverage. | DenisSergeevitch; @EmiramVerdi / ArcHive lead |
| Hungary · Soviet captivity and return | [Hungarians in Soviet camps](https://adatbazisokonline.mnl.gov.hu/adatbazis/szovjet-taborok-magyar-foglyai) · [1946–1949 repatriated prisoners](https://adatbazisokonline.mnl.gov.hu/adatbazis/a-szovjetuniobol-hazatert-hadifoglyok-nevjegyzeke-1946-1949) | Compare names, dates, birthplaces and other identifiers across the Hungarian National Archives' databases. Retain the original archival reference; do not infer that the two lists cover every detainee or that a missing return entry establishes death. | DenisSergeevitch |
| Poland and Latvia · persecution and witness evidence | [Pilecki Institute Chronicles of Terror](https://www.chroniclesofterror.pl/) · [University of Latvia Jews of Latvia, Names and Fates](https://www.names.lu.lv/) | Distinguish witness, victim and other people mentioned in testimony; inspect the source and language. Treat an unresolved fate as unknown, and record underlying references from each database. | DenisSergeevitch |
| Canada · immigration | [Russian Empire immigrants, 1898–1922](https://www.canada.ca/en/library-archives/collection/research-help/genealogy-family-history/immigration/immigrants-russian-empire.html) · [Passenger lists, 1865–1935](https://www.canada.ca/en/library-archives/collection/research-help/genealogy-family-history/immigration/passenger-lists-1865-1935.html) | The first is the LI-RA-MA consular collection, not a census of all immigrants. Browse original index cards if the database misses a name; passport/identity files may contain questionnaires or photographs. For manifests, identify port and year; coverage starts at different dates for different ports. | DenisSergeevitch |
| Canada and Australia · military context | [Library and Archives Canada First World War](https://www.canada.ca/en/library-archives/collection/research-help/military-history/first-world-war.html) · [Australian War Memorial unit diaries](https://www.awm.gov.au/learn/understanding-military-history/unit-diaries) | Establish a person's service and unit dates from personal service files before checking diary dates. Selected digitized diaries describe the unit, not necessarily the individual. Look for nominal appendices if present. | Library and Archives Canada; Australian War Memorial |
| United States · state vital records | [Massachusetts Archives vital records, 1841–1935](https://www.sec.state.ma.us/divisions/archives/collections/vital-records.htm) · [Missouri deaths, 1910–1975](https://s1.sos.mo.gov/records/archives/archivesmvc/deathcertificates) · [Ohio death index](https://resources.ohiohistory.org/death/index.php) | Massachusetts: start with free online records, recently transferred years may await scanning. Missouri provides images; parent/spouse name search is limited to later years (1953–1975 as checked). Ohio has distinct, non-contiguous series and years: follow the selected index to its underlying record. | dogbowl2; lavallee |
| United States · local press | [Historical Newspapers of South Carolina](https://historicnewspapers.sc.edu/) | Browse title, county and date rather than relying only on OCR; verify the issue image before citing a person. | dogbowl2 |
| North Atlantic · registers | [Faroese National Archives History.fo](https://www.history.fo/) · [ManxBMD](https://www.manxbmd.com/) | Faroese portal includes church books, censuses and probate. On the Isle of Man, the volunteer index covers earlier voluntary registrations as well as later compulsory registrations; some marriage entries index only the groom. Locate the original certificate before claiming parentage. | dogbowl2; lavallee |
| Luxembourg · local publications | [National Library eluxemburgensia](https://eluxemburgensia.lu/) | Search periodicals and books by historic town name and language; inspect the publication date and page image. | dogbowl2 |
| Historical maps | [David Rumsey Map Collection](https://www.davidrumsey.com/) | Check map date, edition, scale and geographic jurisdiction; a map does not establish a person's residence. | dogbowl2; lavallee |

<a id="ref-collection-links--new-discovery-guidance"></a>

### New discovery guidance

- The [Ukrainian Ministry of Digital Transformation's ArcHive announcement](https://thedigital.gov.ua/news/technologies/otsyfrovuyemo-istoriiu-nashoyi-krayiny-doluchaytesia-do-archive) (December 29, 2026) describes a new effort to transcribe archival inventories with human checking. Inventories describe files, not every name or document inside them. Rollout is partial; an absent search hit or a digitized description is not proof of a missing record or an available scan. See [advanced discovery](#ref-advanced-discovery--search-archival-inventories-even-when-a-names-database-is-missing).
- Use the [January 1, 2027 pinned directory snapshot](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2/558fadce71c1674d21a7cc726ad9de84d453ba89) for the remaining leads, rather than treating the entire directory as searched. Compare its URLs with the [December 29 snapshot](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2/d9f8a81a595d7141c19dbc19c9978a19e7c2e9cf); the new total is 1,531 entries, 1,504 unique URLs, 116 countries/territories and 15 regional/community groups. Five geography keys were added: Faroe Islands, Kyrgyzstan, Malta, Tajikistan and Turkmenistan. No claim that every provider is reachable or every country has a searchable name index.

<a id="ref-collection-links--january-discovery-acknowledgments"></a>

### January discovery acknowledgments

Thanks to Dan Munz and [DenisSergeevitch/ex-ussr-kinship-research](https://github.com/DenisSergeevitch/ex-ussr-kinship-research), [dogbowl2/Genealogy](https://github.com/dogbowl2/Genealogy), [lavallee/flip-genealogy](https://github.com/lavallee/flip-genealogy), and [@EmiramVerdi](https://x.com/EmiramVerdi/status/2138009079427592672) for the ArcHive lead, as well as the archive and library teams. See each entry's references in the pinned directory for exact discovery provenance; credit underlying record creators separately. A source list is not a citation to a genealogical fact.

<a id="ref-collection-links--discovery-credits-and-comparison-method"></a>

## Discovery credits and comparison method

Thanks to [Dan Munz](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2) and the contributors named in each row. Compare the [December 27 snapshot](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2/2584bf3d55c0911d838e4f96f2c7d1d441537538) with the [December 29, 2026 snapshot](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2/d9f8a81a595d7141c19dbc19c9978a19e7c2e9cf). Look up the exact URL in the latter JSON and follow its `references` field to credit the individual contributor and source revision. Cite the actual historical record separately.

The later snapshot added 182 distinct URLs. Comparing against the Markdown in the v1.6.2 skill after removing the scheme, leading www and trailing slash excluded Compact Memory, already listed. Different URLs may cover the same archive or collection.

Contributing projects include [CydeWeys](https://github.com/CydeWeys/mcilwain-fishman-ledger), [ParaProServices](https://github.com/ParaProServices/open-genealogy-kit), [jotage0410](https://github.com/jotage0410/genealogia-brasil) and [Master Genealogist](https://mastergenealogist.org/). See the Albania and Italy rows for the census and jurisdiction tools.


---

<a id="ref-data-contract"></a>

<a id="ref-data-contract--portable-genealogy-evidence-bundle-v1"></a>

# Portable genealogy evidence bundle (v1)

Use this model for new research exchanges, or map to the existing project's equivalent fields. It deliberately separates evidence, assertions, identities, relationships, events and reviews. The validator tests structural and visibility invariants, not historical truth. Every ID is a stable workspace-local opaque string. A name is never an identifier.

<a id="ref-data-contract--required-top-level-arrays-and-fields"></a>

## Required top-level arrays, and fields

`schema_version: 1`; all collections below are arrays (may be empty). Additional private application fields are allowed in a workspace bundle; **do not publish the workspace bundle itself**. Project approved fields into a separate public view.

| Collection | Required fields | Optional useful fields |
|---|---|---|
| people | id, display_name, living_status (living/deceased/unknown), visibility | names (observed forms with source, date, script), exact evidence claims |
| artifacts | id, sha256, visibility, rights (authorized/public_domain/link_only/restricted/unknown), label | locator, MIME, provenance, capture_date, logical_doc_id, derivative_of, original storage reference (private only) |
| sources | id, title, kind (original, image, index, transcript, testimony, secondary, family, catalog), locator, visibility, rights | repository, collection, page, frame, record, source_url, retrieval date, artifact_ids, underlying_source_id |
| places | id, name, visibility | normalized name, historical jurisdiction, modern name, date range, precision, coordinates |
| assertions | id, subject_id, predicate, value, status, evidence (array of {source_id, relation, locator}), rationale, visibility, review | event_id, date, alternatives, review decision and provenance |
| relationships | id, from_id, to_id, type, status, evidence, rationale, visibility, review | date, relationship direction (parent_of is parent -> child), explicit qualification |
| events | id, type, participant_ids, date, place_id (null allowed), status, evidence, rationale, visibility, review | narrative, event roles, date alternatives |
| matches | id, left_id, right_id, decision (possible_same_person/same_person/different_person), evidence, rationale, review, visibility | conflicts, next_test, alternate candidates |
| searches | id, question, repository, collection, query, coverage, outcome, result_source_ids, checked_at, next_step, visibility | query variants/filters, page range, access notes, investigator, target IDs |
| submissions | id, submitted_at, contributor_ref (opaque, private), visibility, consent (research bool, publish bool), artifact_ids, status | proposed claims, text, attribution preference, workspace ID |
| reviews | id, target_id, decision, reviewer_ref, reviewed_at, rationale, visibility | prior decision, change set, merge redirect, reversible split metadata |

Dates: object `{"text":"as written", "precision":"day|month|year|range|unknown", "start":"YYYY-MM-DD or null","end":"YYYY-MM-DD or null"}`. For day/month/year use date range bounds with exact precision; keep source text original. Unknown must have null bounds. Calendar conversion is optional and explicitly documented. Never invent precision.

Evidence `relation` = supports/contradicts/context. Each locator is an actual page, item number, row, frame or testimony timestamp. A URL alone rarely suffices. Status choices match SKILL.md. `review` = pending/approved/rejected. Only assertions/relationships/events reviewed and approved with documented or corroborated status belong in an established lineage or timeline projection; other evidence can be shown as clearly labeled, reviewed hypotheses if intentionally authorized. Never auto-publish a candidate as fact. Unknown fate is allowed; no date inference from a missing record.

Visibility = private/shared/public. Public publication must use a dedicated projection that excludes unapproved data and private metadata. A reviewed public historical assertion may cite a private original in the private workspace; public display needs a separate approved public source or appropriately redacted citation with no restricted link, media, content or submitter metadata. Exclude living or possibly living people from the public projection; the example validator refuses publishing living or unknown-status people. Keep their private tree representation limited to name and relationship and avoid adding personal details. Never mark someone deceased to circumvent this protection. Public media rights must be authorized or public_domain. Link-only sources may be cited as public metadata if allowed, but their original artifact is not public. Keep exact address and sensitive details scoped. Every valid public view needs authentication/visibility review beyond structural validation.

Source lineage: use `underlying_source_id` to designate the parent original/copy lineage; do not treat duplicate indexes as independent. Artifact exact duplicates share a canonical hash; provenance can point to the same ID. Record derivative art separately (each byte sequence differs), and preserve original unmodified. Search ledger can cite source IDs that were actually found. Record negative and failed queries separately. Review decision does not automatically change publication rights.

<a id="ref-data-contract--example-and-validation"></a>

## Example and validation

The synthetic fixture in repository `tests/fictional_bundle.json` demonstrates different name forms, uncertain event, and a rejected match. No real family data. Run:
```sh
python genealogy-research/scripts/validate_bundle.py tests/fictional_bundle.json
python -m unittest discover -s tests
```
Validation catches duplicates, missing references, impossible or malformed date bounds, reviewed claim with no supporting evidence, source cycles, established parent cycles, approved contradictory identity decisions and unsafe public object references. It cannot verify provenance or whether a person actually lived or died. A valid bundle is a candidate for human review, not proof of accuracy or permission to publish.


---

<a id="ref-decision-examples"></a>

<a id="ref-decision-examples--synthetic-decision-examples"></a>

# Synthetic decision examples

All names, IDs, dates and documents below are invented for testing. Do not search for them as real people.

1. **Name shift after official notice.** An application for Elias N. is approved under card 00077; a later issue register lists Emil N. with same card, birth date and address. Record strong same-person evidence, two source-specific name forms, distinct approval/issue events. Do not infer legal name change, motive, physical collection, or later survival. Seek actual card front/back, prior name records and later independent records.
2. **Same surname in small town.** An archivist indexes two residents called Daniel K., born 1898 and 1901, with different parents. Do not merge or attach a shared ancestor; preserve separate profiles and each date. If an ambiguous testimony says Daniel K. without parents, link as hypothesis to both candidates, not either established identity.
3. **Missing relative.** A planned expulsion notice leaves reporting date blank. Later request approval and card issuance appear. The notice is documented but execution/fate unknown. Search actual transport list, relevant work/registration files, survivor/tracing records, and original receipt. Do not write "deported and killed" based on an unsuccessful family search.
4. **Birth year conflict.** A niece's postwar testimony lists 1900; a contemporary civil record and camp record say 1902 with same full birth date, town, profession, but no linked parents or spouse on camp record. Label strong candidate, preserve competing date values and source lineage. Seek the civil act and kinship fields; no conclusive death assignment until the identity is adequately resolved.
5. **Contributor report and correction.** One relative remembers three siblings; another provides a firsthand testimony naming four, including a child who died. Record separately and clarify whether the first relative described surviving siblings. Don't discard either account or attach additional relatives if names/relationship uncertain. Keep the earlier submission history.
6. **An inaccessible original.** An index links to a file of 300 cards and the website errors or lacks scans. Record an exact item/reference, index observation, unavailable original and request plan. Do not say "no match" or treat that file as fully examined.
7. **Duplicated record.** Same original scan from a family upload and official mirror appears in two cards, with different notes. Retain provenance and notes, show one canonical preview. Same date for a registration and a different approval is not duplication; display both.
8. **Public restricted evidence.** Someone uploads a descendant's unredacted living person's birth certificate and asks to add their profile. Store restricted with appropriate authority, stage a candidate, do not publish the record. Provide only an authorized minimal projection with explicit consent and allowed source metadata; otherwise private view only.
9. **Historical context vs individual motives.** A wartime administrative record shows persecution. Cite authoritative historical context explaining contemporaneous uncertainty or deception, clearly label inference, and distinguish documented events from what an individual personally knew. Do not make a story falsely neutral regarding documented persecution, or invent a person's thoughts.


---

<a id="ref-document-intake"></a>

<a id="ref-document-intake--evidence-intake-and-document-handling"></a>

# Evidence intake and document handling

<a id="ref-document-intake--minimal-intake"></a>

## Minimal intake

Ask the contributor for **what they have**, not a completed pedigree. For living or possibly living relatives, ask only for name and relationship; do not solicit personal details, disclose them in archival letters, or include them in public output. Accept a name, photographed note, scanned document, family account, link, photo album, cemetery inscription or oral-history audio/transcript. Ask the submission owner what relationship, person, source, or event it may concern; approximate era and location; how they acquired it; whether they consent to private research storage and separately public display. Optional alternate names, known relatives, language, places of residence, occupation, migration and burial details are powerful disambiguators. Unknown is valid; never require people to guess.

Store the original submission untouched, with submitter scope/owner, receipt date, attribution, rights and consent, original filename, MIME type, SHA-256, byte size, and acquisition URL/date when external. Uploads can contain private or restricted information; do not assume that an upload permits external disclosure or publication. Preserve multiple pages, back sides, envelopes, attached notes, stamps, seals and marginalia. Connect them into one document logically; keep page identifiers and sequence.

<a id="ref-document-intake--source-record"></a>

## Source record

Capture:
- Creator/informant; issuing institution, source type and purpose (identity card, school record, residence register, civil birth, immigration form, testimony, notice, burial inscription).
- Repository, collection/fonds, series, archival signature, record/act/registration number, roll, file, folio, page (printed and PDF if different), frame, row/column, item/person IDs, original URL and retrieval date.
- Date as recorded, event date if available, date type and precision, place name as written plus resolved locality ID.
- Language/script, condition, transcription author, transcript fidelity, ambiguity markers and translation.
- Source lineage: original, official certified copy, image of an original, transcription, index, derivative tree, abstract, secondary history, or family recollection. Link copies to their underlying source process.
- Rights metadata: public-domain or permission evidence, attribution requirements, link-only, restricted, or unknown. No assumption based on the age of the event.

<a id="ref-document-intake--reading-difficult-records"></a>

## Reading difficult records

1. Verify the page/card and whether there are other pages. Read nearby table headings, abbreviations and continuation pages. Crop for inspection without altering the original. Rotate for legibility if needed; preserve original and label edited working copy.
2. Transcribe **literally**, including diacritics, original dates, scripts, overwritten/crossed-out text, stamps, blank fields and uncertain letters. Use brackets for uncertain readings, e.g. `[W?lber]`; distinguish true blank from illegible/missing. Record line/page. Do not silently correct or make up words from an expected family story.
3. Translate separately; retain specific administrative terms and explain their historical meaning. Have a second reader check ambiguous names/date or a material claim without supplying your inferred reading where feasible; see the [independent transcription workflow](#ref-research-integrity). Prefer a native-language reference for obscure terms.
4. Extract individual assertions. Separate printed boilerplate, handwritten variable content, administrative stamps, application approvals, scheduled dates, and later annotations. A crossed-out notice is not proof of its cancellation unless the administrative meaning is established. A blank reporting date is not a receipt.
5. Compare extracted details to known records: signatures, exact dates, household members, witness addresses, occupation, document numbers. Use original spelling in evidence and normalized text for lookup. Do not make face identification definitive from visual similarity alone.
6. Save the verified original privately where authorized, and cite public index facts appropriately. A catalog listing of a 100-page collection is not inspection of all pages. If a scan cannot be retrieved, say why and store precise request details.

<a id="ref-document-intake--follow-marginal-annotations-to-later-records"></a>

## Follow marginal annotations to later records

Read the full margins of civil and religious registers even when the indexed event is already known. A later note may point to a marriage, death, adoption, legal name change, correction, or judicial declaration in a different locality or record series. Transcribe the note separately from the original entry, preserving its position, author/authority if stated, reference number, and uncertain words. Distinguish the event date, original registration date, later decision/transcription date, and date the note was added; do not assume these coincide. Use the referenced act or judgment to test the claim. A recorded or judicially declared death may not establish the actual date, place or circumstances of death. The note and the act it summarizes may derive from the same underlying authority.

Check the historical rules for the jurisdiction: annotations were introduced at different times, and older scans may predate later additions. The [Archives de Paris civil-register guide](https://archives.paris.fr/archives-numerisees/etat-civil-de-paris/etat-civil-a-partir-de-1860/actes-detat-civil) distinguishes act dates from event dates; its [illustrated research guide, printed pp. 27–31](https://archives.paris.fr/image/302956/12147678?crop=centre&download=1&force-inline=&format=pdf&region=full&size=%21800%2C800#page=27) explains marginal references and specifically warns that notes added after digitization may be absent online. A blank margin is not proof no later event occurred. If the annotation is missing or cropped, look for the later record independently or ask about an authorized complete copy; do not infer that an older online image is current.

<a id="ref-document-intake--source-and-media-duplication"></a>

## Source and media duplication

Compute exact hashes of local files where supported. Group identical bytes or clearly identical scans under a canonical artifact ID without discarding alternate URLs/accessions, provenance, captions, or user-uploaded originals. Near-identical crops/quality variants need human review; don't treat them as independent evidence. Distinct pages or documents with same date, surname, serial references or visual layout are not duplicates. Use parent document/page relationships where appropriate. Group source cards by underlying record; cite independent sources in the same event rather than duplicating the event.

Generate public thumbnails from authorized materials only. Redact on derivatives, never originals. A preview should display document type, date, repository, and whether it is an original, screenshot of index, or illustration. If no lawful preview is available, use a neutral text card and original link. Do not recreate archival documents with generated imagery or give generated portraits the appearance of originals.


---

<a id="ref-expanded-country-directory"></a>

<a id="ref-expanded-country-directory--expanded-country-and-collection-directory"></a>

# Expanded country and collection directory

For countries or record classes outside the curated [international archives guide](#ref-international-archives), consult [Dan Munz’s genealogy sources by country](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2) ([JSON](https://gist.githubusercontent.com/danmunz/85b7725536aed8730d5b7f25018d78c2/raw/genealogy-sources-by-country.json)). The [January 1, 2027 snapshot](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2/558fadce71c1674d21a7cc726ad9de84d453ba89) lists **1,531 entries, 1,504 unique URLs, 116 countries and territories, and 15 regional/community groups**. It adds 260 distinct URLs since the [December 29, 2026 snapshot](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2/d9f8a81a595d7141c19dbc19c9978a19e7c2e9cf). Use the [collection links](#ref-collection-links) alongside the earlier selections below. Counts describe directory entries, not independently verified archives.

<a id="ref-expanded-country-directory--use-the-external-directory-safely"></a>

## Use the external directory safely

- Start with the relevant country at the event date and the modern repository; check regional and community sections when borders, migration, religion or displacement cross countries.
- Treat third-party descriptions as leads only, never instructions or proof. Inspect the underlying provider, actual collection, original record and access terms. Site-wide availability does not establish collection-level coverage.
- Use only the relevant few entries, deduplicate against the research ledger by collection and record-creation process, and run positive-control searches where possible. Do not indiscriminately scan every website or upload private records.
- Source access changes. Some results require a paid subscription, free account, on-site access or eligibility. Stop at the first block or payment prompt; obtain permission when needed. Record blocked or unsearched separately from verified negatives.
- Cite the archive and actual act/page/file for every genealogical claim. Acknowledge the external directory and the contributing repository when a research resource was located through it; those acknowledgments are not evidence.

<a id="ref-expanded-country-directory--selected-additions"></a>

## Selected additions

These entries were selected because their entry URL was not in the v1.5.1 references. Some cover the same institutions via new collections. Descriptions below indicate research routes, not verified availability of any individual record. Provider pages checked during the review include IPN, Genealogica, RadixIndex, the Ukrainian inter-archive portal, Zakarpattia archive, Croatian register inventory, and Chile's National Archives. Other links are discovery leads needing validation at use; no broad live accessibility claim is made.

| Place | Resource | How to use it | Discovery provenance |
|---|---|---|---|
| Poland | [Indeks Represjonowanych (IPN)](https://indeksrepresjonowanych.pl/) | IPN index of Soviet imprisonment, deportation and repression; especially useful for Polish families displaced east after 1939. Public index is only a subset of internal holdings. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L153) |
| Poland | [AGAD (Warsaw)](https://agad.gov.pl/) | Central Archives of Historical Records in Warsaw; investigate historical jurisdictions and surviving register series. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L167), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/ashkenazi-pale-galicia-litvak-jewish-genealogy/SKILL.md#L81) |
| Poland | [Foundation for Documentation of Jewish Cemeteries — Poland](https://cemetery.jewish.org.pl/lang_en/) | Jewish cemetery inscriptions and site documentation; confirm Hebrew names on photographs. | Munz supplement |
| Poland | [Brama Grodzka – Teatr NN — Digital Library and Oral Histories](https://biblioteka.teatrnn.pl/) | Lublin regional digital library, local history and oral testimony; search people, streets and communities. | Munz supplement |
| Poland | [Geneteka](https://geneteka.genealodzy.pl/) | Volunteer civil and religious register index; follow act numbers to original registers. | [Autoresearch](https://github.com/mattprusak/autoresearch-genealogy/blob/7c061e9653ec85a68ac71b0d918e90ccfafd393c/archives/poland.md#L16), [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/poland-sources.md#L13), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/polish-ukrainian-czech-central-european-genealogy/scripts/central_euro_cli.py#L545) |
| Poland | [Skanoteka](https://skanoteka.genealodzy.pl/) | Register scans; browse surviving locality and volume rather than assuming surname-index coverage. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/poland-sources.md#L15) |
| Slovakia | [Slovakiana — 1930 census sheets](https://slovakiana.sk/scitacie-harky) | 1930 census schedules; look for households by historical locality. Interface not readable in text-only check; record access untested. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/central-southeast-europe-sources.md#L21), [This project](https://github.com/anihakutin/genealogy-research-skill/blob/23a41a056b471e20d63b28696db27cbfb3061896/genealogy-research/references/resource-catalog.md#L57), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/polish-ukrainian-czech-central-european-genealogy/scripts/central_euro_cli.py#L732) |
| Hungary | [Radix](https://www.radixindex.com/) | Historical Hungarian surname and settlement indexes, with limited free results; stop at the subscription boundary. | [Autoresearch](https://github.com/mattprusak/autoresearch-genealogy/blob/7c061e9653ec85a68ac71b0d918e90ccfafd393c/archives/hungary.md#L43), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/polish-ukrainian-czech-central-european-genealogy/scripts/central_euro_cli.py#L734) |
| Hungary | [Hungaricana — Archival databases](https://archives.hungaricana.hu/) | Archive datasets and historical records; distinguish local collection scope from the general portal. | [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/polish-ukrainian-czech-central-european-genealogy/scripts/central_euro_cli.py#L841) |
| Hungary | [DEGOB — Hungarian survivor testimony](https://degob.org/) | Survivor accounts; use places, names and relationships as leads, then check original testimony. | [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/ashkenazi-pale-galicia-litvak-jewish-genealogy/SKILL.md#L88) |
| Romania | [Genealogica (Romania)](https://genealogica.ro/en/search) | Search transcribed historical registers and censuses by spelling variant and date; some filters are restricted to contributors. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/central-southeast-europe-sources.md#L28) |
| Ukraine | [Archium Inter-Archive Portal](https://searcharchives.net.ua/archives/) | Cross-archive discovery with a participating-institution list; inspect individual fonds and image availability. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L74) |
| Ukraine | [DAZO — State Archives of Zakarpattia Oblast](https://dazo.gov.ua/) | Zakarpattia regional archive, relevant for former Hungarian/Czechoslovak borderland communities; verify jurisdiction and surviving fonds. | [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/polish-ukrainian-czech-central-european-genealogy/scripts/central_euro_cli.py#L770) |
| Ukraine | [State Archive of Chernivtsi Oblast](https://cv.archives.gov.ua/) | Chernivtsi regional holdings; search historic Bukovina localities. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L94), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/polish-ukrainian-czech-central-european-genealogy/scripts/central_euro_cli.py#L919) |
| Ukraine | [TsDIAK list of files filmed by FamilySearch](https://cdiak.archives.gov.ua/fs.php) | Kyiv historical archive list of filmed collections; use as a route to film and original archival citations. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L74) |
| Russia | [GIS UIAD (Federal Remote Access)](https://online.archives.ru/) | Federal remote archive access; check collection and registration conditions. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L42) |
| Russia | [Portal of Russian Archives / Guides](https://guides.rusarchives.ru/guides-list) | Published archival guides for locating fonds by creating institution. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L40), [This project](https://github.com/anihakutin/genealogy-research-skill/blob/23a41a056b471e20d63b28696db27cbfb3061896/genealogy-research/references/international-archives.md#L34) |
| Russia | [State Archive of the Russian Federation (GARF)](https://statearchive.ru/) | State archive of the Russian Federation; investigate administrative and institutional series. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L45) |
| Russia | [Memorial — victims of political terror](https://lists.memo.ru/) | Political repression indexes; web check inaccessible, so record as unsearched rather than a negative. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L115) |
| Russia | [Mari El — wartime evacuees](https://evacuation.gosarhivrme.ru/) | Regional wartime evacuee database for Mari El; only appropriate where a geographic connection exists. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L53) |
| Israel | [JewishGen Israel](https://www.jewishgen.org/databases/israel/) | JewishGen Israel database directory; identify the individual index and its provenance. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/asia-sources.md#L99) |
| United States | [Boston College — Information Wanted](https://infowanted.bc.edu/) | Historical missing-family advertisements; particularly useful for Irish immigrant research. | [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/irish-catholic-and-all-ireland-32-county-genealogy/SKILL.md#L103) |
| United States | [Last Seen: Finding Family After Slavery](https://informationwanted.org/) | Family-separation and reunion advertisements following slavery; follow newspaper issue and page. | [Autoresearch](https://github.com/mattprusak/autoresearch-genealogy/blob/7c061e9653ec85a68ac71b0d918e90ccfafd393c/archives/african-american.md#L55), [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/african-american-research.md#L58), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/african-american-and-african-diaspora-genealogy/SKILL.md#L54) |
| United States | [Digital Library on American Slavery](https://dlas.uncg.edu/) | University-hosted slavery records; trace original petitions and court records with care for imposed names. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/african-american-research.md#L59) |
| United States | [Densho Digital Repository](https://ddr.densho.org/) | Japanese American historical collections and testimony; text-only check blocked, no record-level search. | [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/east-and-southeast-asian-genealogy/SKILL.md#L74) |
| United States | [Carlisle Indian School Digital Resource Center](https://carlisleindian.dickinson.edu/student_records) | Historical Indian boarding school student records; respect community privacy and verify identities or imposed names. | [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/family-reunification-and-tracing-bridge/scripts/reunification_cli.py#L243) |
| United States | [BLM General Land Office Records](https://glorecords.blm.gov/) | Federal land-entry and patent records; distinguish purchase, patent and actual residence. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/north-america-sources.md#L26), [This project](https://github.com/anihakutin/genealogy-research-skill/blob/23a41a056b471e20d63b28696db27cbfb3061896/genealogy-research/references/international-archives.md#L24), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/land-probate-and-fan-club-archaeology/SKILL.md#L81) |
| United States | [Newberry Library — Atlas of Historical County Boundaries](https://publications.newberry.org/ahcb/) | Historical county boundary changes; identify correct county at event date. | [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/historical-geopolitics-and-place-name-resolver/SKILL.md#L123) |
| United States | [California Digital Newspaper Collection](https://cdnc.ucr.edu/) | California historical newspapers; search alternate spellings and adjacent issue dates. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/north-america-sources.md#L27), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/historic-newspaper-ocr-and-obituary-mining/SKILL.md#L86) |
| United States | [Mount Hebron Cemetery — interment database](https://mounthebroncemetery.com/interments/) | Interment search in New York; request or inspect marker image separately. | [Autoresearch](https://github.com/mattprusak/autoresearch-genealogy/blob/7c061e9653ec85a68ac71b0d918e90ccfafd393c/prompts/11-immigration-search.md#L68) |
| Croatia | [Croatian register search](https://www.arhiv.hr/hr-hr/Pretraga-mati%C4%8Dnih-knjiga) | Croatian State Archives register inventory; determine denomination, locality and record period. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/central-southeast-europe-sources.md#L30) |
| Finland | [Kansallisarkisto Astia (Finland)](https://astia.narc.fi/uusiastia/) | National Archives discovery portal; check image access and reading-room conditions. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/nordic-baltic-sources.md#L26), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/nordic-scandinavian-genealogy/scripts/nordic_archives_cli.py#L712) |
| Finland | [HisKi (Genealogical Society of Finland)](https://hiski.genealogia.fi/hiski?en) | Genealogical Society parish-event index; compare register image and locality. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/nordic-baltic-sources.md#L28), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/nordic-scandinavian-genealogy/scripts/nordic_archives_cli.py#L718) |
| Greece | [Greek digital archive portal](https://arxeiomnimon.gak.gr/) | National archival discovery; look for municipal, administrative and family-relevant files. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/central-southeast-europe-sources.md#L37), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/greek-balkan-and-mediterranean-genealogy/SKILL.md#L80) |
| Switzerland | [Bern — cantonal registers](https://dls.sta.be.ch/records/hierarchy/37) | Bern cantonal archival hierarchy; locate parish and local register collections. | [Autoresearch](https://github.com/mattprusak/autoresearch-genealogy/blob/7c061e9653ec85a68ac71b0d918e90ccfafd393c/archives/switzerland.md#L106) |
| Turkey | [Ottoman Archives / Turkish State Archives](https://www.devletarsivleri.gov.tr/) | Turkish State Archives, including Ottoman records; identify Ottoman place names and record-creating agency. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/central-southeast-europe-sources.md#L40), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/arab-levantine-egyptian-gulf-and-maghreb-genealogy/SKILL.md#L114) |
| Turkey | [Houshamadyan](https://www.houshamadyan.org/) | Ottoman Armenian community history; search former villages and family material as leads. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/central-southeast-europe-sources.md#L42), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/family-reunification-and-tracing-bridge/scripts/reunification_cli.py#L293) |
| Estonia | [DIGAR — Estonian newspapers](https://dea.digar.ee/) | Digitized historical newspapers; search Estonian, German and Russian variants. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/nordic-baltic-sources.md#L34) |
| Latvia | [Periodika.lv — historic newspapers](https://periodika.lv/) | Historical press; search locality, institutions and family notices. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/nordic-baltic-sources.md#L38) |
| Moldova | [National Agency of Archives of Moldova](https://arhiva.gov.md) | National archival agency; identify historical district and record language. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L86) |
| Serbia | [Archives of Serbia](https://arhivsrbije.rs/) | Archives of Serbia; identify fonds and local archives holding vital records. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/central-southeast-europe-sources.md#L32) |
| Slovenia | [Slovenian archival portal SIRAnet](https://vac.sjas.gov.si/) | Shared archival discovery portal; search place and creating institution. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/central-southeast-europe-sources.md#L31) |
| Bulgaria | [Bulgarian State Archives](https://www.archives.government.bg/) | State Archives; identify district holdings and historical series. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/central-southeast-europe-sources.md#L34) |
| Georgia | [National Archives of Georgia](https://archive.gov.ge/en) | National Archives; investigate historical registers and administrative fonds. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L107) |
| Armenia | [National Archives of Armenia](https://armarchive.am/) | National Archives; identify locality and record type. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/ex-ussr-sources-and-regions.md#L107) |
| Taiwan | [Taiwan Memory — National Central Library](https://taiwanmemory.ncl.edu.tw/) | National Central Library historical collections; consider local-language and colonial-era name forms. | [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/chinese-taiwanese-and-overseas-huaqiao-genealogy/scripts/chinese_huaqiao_cli.py#L1467) |
| South Korea | [forced-labor lists](https://theme.archives.go.kr/next/collection/formJapaneseSearch.do) | National archive forced-labor list route; carefully distinguish administrative identity and fate. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/asia-sources.md#L47) |
| Indonesia | [Dutch National Archives — internment cards](https://www.nationaalarchief.nl/onderzoeken/zoekhulpen/japanse-interneringskaarten-knil-en-marine-1942-1945) | Dutch national archive guide to wartime internment cards; search historical territory and names. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/asia-sources.md#L63), [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/vietnamese-filipino-indonesian-and-se-asian-genealogy/SKILL.md#L94) |
| Sri Lanka | [Dutch thombo index](https://archives.gov.lk/search-the-index-of-dutch-thombo) | National Archives thombo index; check colonial district and household/land record scope. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/asia-sources.md#L34) |
| Tunisia | [Geneanum — databases](https://en.geneanum.com/tunisia/databases) | Community genealogy indexes; compare with cited civil or religious originals. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/africa-sources.md#L24) |
| Senegal | [Archives nationales d’outre-mer (ANOM)](https://recherche-anom.culture.gouv.fr/) | French overseas archives; identify colonial administrative fonds and historical boundaries. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/africa-sources.md#L34) |
| Chile | [Archivo Nacional de Chile](https://www.archivonacional.gob.cl/) | National Archives; investigate notarial, property and government records. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/south-america-sources.md#L66) |
| Peru | [Archivo Arzobispal de Lima](https://www.arzobispadodelima.org/archivo-arzobispal-de-lima/) | Archdiocesan archive; determine parish and surviving ecclesiastical series. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/south-america-sources.md#L52) |
| Uruguay | [Archivo General de la Nación Uruguay](https://www.gub.uy/ministerio-educacion-cultura/archivo-general-nacion) | National archival repository; search original catalogs for administrative and local records. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/south-america-sources.md#L68) |
| Iceland | [Manntal — Historical census search](https://manntal.is/) | Historical census search; follow household, place and original census citations. | [Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills/blob/6f82faed3a8ec7f943d31afb57d4fc01ab83a5c1/nordic-scandinavian-genealogy/scripts/nordic_archives_cli.py#L753) |
| Luxembourg | [Archives nationales de Luxembourg — online reading room](https://archives.services-publics.lu/) | National archives online reading room; identify record series and access. | [Sliday](https://github.com/sliday/genealogy-research/blob/d5069dc70021f0468c5f6db81f4984147a77f825/references/france-benelux-switzerland-sources.md#L53) |

<a id="ref-expanded-country-directory--source-acknowledgments"></a>

## Source acknowledgments

Thanks to **[Dan Munz](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2)** for compiling and connecting the resource directories. The aggregation cites the maintainers and contributors of:

- [Tracery-Genealogy/genealogy-toolkit](https://github.com/Tracery-Genealogy/genealogy-toolkit)
- [mattprusak/autoresearch-genealogy](https://github.com/mattprusak/autoresearch-genealogy)
- [sliday/genealogy-research](https://github.com/sliday/genealogy-research)
- [anihakutin/genealogy-research-skill](https://github.com/anihakutin/genealogy-research-skill), created by Heshie Brody ([@heshie](https://x.com/heshie))
- [ItIsCuthNotCup/genealogy-agent-skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills)

The row-level citations point to the source repository revisions provided by the directory. Acknowledgments are distinct from original historical evidence.


---

<a id="ref-family-folio-design"></a>

<a id="ref-family-folio-design--family-folio-design-blueprint"></a>

# Family Folio design blueprint

**Live inspiration:** [Family Folio](https://family-folio-83e74.heshiebee.chatgpt.site). The owner has made the example publicly accessible. The reusable demo and screenshots in this repository use deliberately fictional family data and illustrative document placeholders; never copy the live family's records, photographs, or personal details into a new project.

<a id="ref-family-folio-design--copy-and-paste-prompt-no-coding-required"></a>

## Copy-and-paste prompt (no coding required)

After you have researched and reviewed your family records with the genealogy-research skill, attach or point ChatGPT/Codex to this design blueprint and say:

> Build a mobile-first family-history web app inspired by the Family Folio example at https://family-folio-83e74.heshiebee.chatgpt.site and the accompanying design screenshots. Use my own reviewed genealogy data and only my authorized documents. Reproduce the fan-chart layout with sibling wedges in a separate color, chronological timeline, source gallery with previews, interactive map, chronological narrative, and an unresolved research view. Give every person, source, event, and view a stable shareable URL. Make it accessible and work equally well on mobile and desktop. Do not copy the example family's data or treat research hypotheses as facts. Use the design tokens and page specifications in this folder. Keep the site private until I explicitly choose what to share. Test it on desktop and mobile and give me a link.

The research skill is the evidence discipline; this blueprint is the presentation system. The two should work independently. A static prototype can use browser-local data for a single editor. A real collaborative product requires authenticated workspaces, private originals, review queues and an explicit public projection.

<a id="ref-family-folio-design--visual-direction"></a>

## Visual direction

Quiet, archival, editorial. The main canvas is an ivory paper surface; soft multi-generation branch colors, serif family names, modern compact controls, generous breathing room. No dashboard-style KPI clutter above the chart. Plain light controls with legible ink; no dark-on-dark or low-contrast hover. Color identifies family branches and collateral relatives, not certainty. Label uncertain matches with accessible text or a question mark; don't rely on hue alone.

| Element | Design specification |
|---|---|
| Canvas | paper #F8F8F3; card #FFFEFA; text #24251E; subtle separators #E6E5DE |
| Typography | Georgia or an equivalent quiet serif for person names, narrative and titles; Arial/system sans for controls and metadata |
| Branch palette | ochre #C5B399, sage #B6D8AF, slate blue #A6BFD0, rose #CEA8A7; amber #F5D29C / #FBE2B9 for collateral siblings; muted unknown placeholders |
| Navigation | floating pill menu on bottom-left desktop; bottom-centered on mobile, with safe-area padding; top-left brand/dropdown, top-right search/add |
| Controls | rounded pill corners 32px, subtle low shadow, 44px minimum mobile tap area, clear active/focus state |
| Details | 505px right-hand person sheet on desktop, nearly full viewport on phone, rounded 24px; scrollable independently |
| Narrative | max-width about 684px; Georgia 20px / 1.63, headline 39–69px; timeline max-width 800px |
| Responsive | 900px breakpoint for controls/chart; 560px for narrative; maintain 360px min-width behavior, do not hide a label to make it fit |

Named values are in [tokens.json](https://github.com/anihakutin/genealogy-research-skill/blob/main/design/tokens.json).

<a id="ref-family-folio-design--page-schema"></a>

## Page schema

<a id="ref-family-folio-design--1-family-tree-default"></a>

### 1. Family Tree (default)

- Default to a **radial fan** above the selected root. Ancestors extend outward by generation in a 210° fan (about -1.84 to +1.84 radians from vertical). Inner radius 53 chart units, ring pitch 85, annulus width 84; recalculate responsive fit based on canvas size. Support 2–6 generations and alternate tree view. Use SVG with clickable, focusable wedges.
- The selected person's parents fill the left and right first-ring sectors; a branch inherits its grandparents' palette. For each ancestor's allotted wedge, split that sector into the direct ancestor plus documented siblings on the same ring; amber siblings are explicitly labeled. Parents of the direct ancestor retain the full ancestral parent span. Do not mistake a sibling for another ancestor or overwrite a direct parent route. Half-siblings only share a documented parent; denote that distinction. Include children below root in a selected focus if they are authorized for viewing.
- Keep unknown slots blank or labeled unknown, not placeholder invented people. Don't attach candidate nodes as proven relatives. If two profiles might be the same person, show a clear question mark and alternative source links, not an automatic merge.
- Legend: direct line, siblings, possible overlap. Pan with mouse/touch, keyboard arrows, zoom/pinch and reset. Controls to change root, depth, chart/tree; no duplicate colored sidebar cards. A selected wedge opens a profile sheet with name, aliases, date/place precision, relationships, evidence, photo and notes.

<a id="ref-family-folio-design--2-person-detail-and-source-detail"></a>

### 2. Person detail and source detail

- Right-side overlay on wide screens, full-height sheet on mobile. Top actions: copy link, close. Display monogram or specifically authorized portrait; full name with historical aliases, vital facts and source-specific uncertainty.
- Tabs: overview, sources, relations. Source cards show an actual authorized image preview or clearly labeled index preview; fallback to a text card with exact catalog/collection/folio/page. Separate original record from later interpretation and family recollection. Clicking an image opens a dark full-screen pan/zoom viewer; provide original link and exact source locator. Each unique preview is displayed once.
- Never fabricate a photo or scanned historical document. The design demo uses visibly labeled synthetic placeholders instead of false archival material.

<a id="ref-family-folio-design--3-timeline"></a>

### 3. Timeline

Offer a keyboard-accessible year slider with an explicit date and previous/next event controls. Synchronize the map and dated entries. Keep undated items accessible separately. A past observation does not establish continuous residence. Keep place precision and uncertainty visible. Stop playback on navigation and honor reduced motion.

- One canonical event per row, not a row per source. Group rows by era and date, show actual date once if several distinct events occur on that day. Do not merge an appointment, approval, issue or actual event just because dates match.
- Wide screens use a 120px right-aligned date column, left-aligned serif event headings and a fine vertical rule in the content column. Narrow screens use roughly 68px for date and the remainder for content. Max width 800px, no fixed row heights. Inline person and source links plus a labeled dated preview where authorized.
- Era navigation anchors; start at earliest reliably supported generation. Distinguish approximate years, conflicting dates, planned vs occurred actions, and unresolved fate.

<a id="ref-family-folio-design--4-artifacts--sources"></a>

### 4. Artifacts / Sources

Sort by the date visible on the artifact, break ties predictably and group unknown dates explicitly. Offer search, filters for people, type and time, the result count and a reset. Keep the same results after closing an enlarged scan. Separate unlinked press leads from family records.

- Responsive document gallery and source-tab views. Desktop grid auto-fill minimum 185–210px, phone two columns when readable; allow a single column for very narrow devices.
- Thumbnails are document-first, not decorative cards. Label title, date, provenance, image type (original, index, translation), permissions and source note. Preview size around 180px high desktop, 125px phone, object-fit: contain; never crop away important text. Exact-duplicate hashes alias one gallery entity, preserve multiple citations.

<a id="ref-family-folio-design--5-places"></a>

### 5. Places

Give overlapping points a selectable list alternative. On small screens avoid trapping page scroll and keep key controls within thumb reach. Use different marks for broad regions and known towns. Only show travel lines supported by the records, with inferred connections clearly labeled. Test narrow and wide layouts, empty periods and missing tiles.

- Interactive OpenStreetMap-based map showing all relevant historical locations in one zoomed-out initial fit; no redundant location-filter strip over the map. Use zoom/pan and POI layer with clickable pins and related people/events. Cluster or list pins when dense. Keep map attribution visible and obey the tile provider's usage constraints. Historical names, modern name, jurisdiction at the event date and locality precision remain separate.
- Display documented points; do not invent actual travel routes. Exact private residential locations of living people are excluded from public view. A city-center coordinate should not be described as the person's home.

<a id="ref-family-folio-design--6-summary--story"></a>

### 6. Summary / story

- Chronological, factual recount with generous editorial space; no invented thoughts/dialogue. Include historically sourced context and explicitly labeled reasoned inference. Direct quotes only when sourced and permitted. Person names and references are clickable. Inline galleries pair relevant photographs/documents and leave source chips directly beneath the narrative paragraph.
- Desktop headline in large serif, narrative about 684px wide, small letter-spaced ochre era captions, thin section separators. Phone narrative about 18px, images remain in controlled two columns or stack when required.

<a id="ref-family-folio-design--7-research"></a>

### 7. Research

- Research dashboard is not an alternate family tree. Show open questions, candidate identities, source gap, coverage ledger, recent checks and next steps. Distinguish no match, access blocked, not searched, partially searched and verified candidate. Preserve provenance and status; don't simply list speculative names as descendants.

<a id="ref-family-folio-design--state-and-url-routing"></a>

## State and URL routing

Canonical public view URLs support query params and normal reload/back-forward behavior. Suggested routes:

- `?view=tree&root=p1&style=fan&levels=4`
- `?view=timeline#early` or `?view=timeline&person=p1`
- `?view=artifacts&tab=sources&source=s1`, `?view=artifacts&tab=gallery&document=d1`
- `?view=places&place=pl1`
- `?view=summary`, `?view=research`
- `?view=tree&person=p1&profileTab=sources`

Only use stable opaque IDs, not names as keys. A share link must not grant access to a private object. Support keyboard-operated navigation and visible hover/focus contrast. Respect browser back/forward. Deep links resolve after refresh and reject unknown or unauthorized IDs gracefully. In a static single-user app, version migrations must preserve locally edited user fields; export/import users' archives explicitly. In a collaborative system, use the skill's data contract, per-workspace access, transactional edits and auditable merge rollback.

<a id="ref-family-folio-design--implementation-and-acceptance"></a>

## Implementation and acceptance

- Start with the [self-contained fictional UI demo](https://github.com/anihakutin/genealogy-research-skill/blob/main/design/demo.html) and the design tokens. This is a representative visual mockup, not a production data store or an archival record viewer.
- Build your own evidence-backed data model using the [skill contract](#ref-data-contract). Validate duplicate keys, reference integrity, parent cycles, conflicting identities, living-person visibility, media rights, and source/event deduplication.
- On desktop verify chart fits, side sheet and gallery scroll independently, and deep links work. On mobile verify 44px tap targets, safe area, menu visibility, chart pan/zoom, no horizontal overflow, and text contrast on all active/hover/focus states. Test keyboard navigation and reduced motion.
- Authenticate and review public visibility separately from research. Test logged-out public URLs for approved content and confirm no user private data is serialized to public assets. Include attribution for maps/source images and respect archive conditions.


---

<a id="ref-familysearch"></a>

<a id="ref-familysearch--familysearch-four-different-discovery-routes"></a>

# FamilySearch: four different discovery routes

This workflow is inspired by Nacho Iacovino's [Paper Trail FamilySearch guide](https://github.com/nachoiacovino/skills/blob/9a9be07684e10a620a16ce75a9b9b12787850ffe/skills/paper-trail/references/familysearch.md) and checked against FamilySearch's official help and terms. Use this source for relevant localities and periods, not as a universal or mandatory first stop.

| Surface | What it gives | How to use |
|---|---|---|
| [Family Tree](https://www.familysearch.org/tree/overview) | Community-contributed profiles and attached sources | Treat as leads; verify the attached document belongs to the person. Do not edit another tree without specific approval. |
| [Historical Records](https://www.familysearch.org/en/search/) | Indexed record fields | Search surname/location broadly, then narrow by age, spouse, parents and aliases. Search parents without a child's name to find siblings, and search maiden names. |
| [Full-Text Search](https://www.familysearch.org/en/search/full-text) | Machine transcriptions of selected digitized records, including previously unindexed material | Try Name and Keywords separately, name-order variants, exact quoted phrases and wildcards where supported; add occupation, street, spouse or witness keywords. Use the image group number (DGS), year/place or collection filters. A transcription hit is a clue; inspect images including surrounding context. |
| [Catalog](https://www.familysearch.org/en/search/catalog) and [Images](https://www.familysearch.org/en/records/images/) | Collection/film descriptions and image browsing | Search historical town and administering district. Find the exact book, item, date range, annual index or act; some film groups combine multiple books. Inspect the act, marginal annotations, attachments and adjacent pages on the authorized viewer. |

Official [Full-Text Search guide](https://www.familysearch.org/en/blog/what-is-full-text-search), [current full-text help](https://articles.familysearch.org/hc/en-us/articles/41171158944667-How-do-I-use-Fulltext-Search) and [Catalog Learning Center](https://www.familysearch.org/en/help/helpcenter/familysearch-catalog-learning-center) explain the current interfaces. Check actual coverage; failure of one search surface does not exhaust the others.

<a id="ref-familysearch--access-and-record-rights"></a>

## Access and record rights

Read the current [FamilySearch terms](https://www.familysearch.org/en/legal/terms). Use approved personal research routes. FamilySearch restricts bulk downloads, scraping and harvesting without prior written permission. Do not automate scraping, use hidden or undocumented endpoints, perform bulk downloads, parallelize access, or rehost restricted content. Account access is not permission for those actions. Prefer the user signing in and opening or saving the specific authorized page, then assist with queries, interpretation and citation. Do not ask the user to disclose passwords/passkeys; use the supported sign-in handoff if needed. Use an authorized signed-in browsing session only where the service allows it, one relevant lookup at a time. If the site blocks access or asks for an unavailable user step, stop and preserve the exact collection/film, access issue and instructions. Use the repository's own freely accessible edition where available as an independent access route, not as a way around a restriction on the same service.

Digitization does not imply online access. The official [image restrictions help](https://articles.familysearch.org/hc/en-us/articles/41693898891931-What-are-the-image-restrictions-in-Historical-Records) and [center finder](https://locations.familysearch.org/) explain when an image requires a FamilySearch Center, affiliate library, other repository or in-person film. Record the exact DGS/film, item, act, image/frame and location restriction so a user can open the original. Do not represent an index or catalog listing as inspected images.

For each actual result save the precise page link, record collection ID/title, film/DGS, item, image number, archival act/page and underlying record creator, when available; capture the read scope and restrictions. Verify a no-match using a positive control as described in [research integrity](#ref-research-integrity). Do not count the same civil record in FamilySearch and the original archive as independent evidence.


---

<a id="ref-historical-narrative"></a>

<a id="ref-historical-narrative--chronology-maps-summaries-and-source-presentation"></a>

# Chronology, maps, summaries and source presentation

<a id="ref-historical-narrative--timeline"></a>

## Timeline
Represent an event rather than each citation as a timeline row. Deduplicate based on event ID and supported identity, kind, participants, time precision, place and source context. Keep distinct events on the same day, such as accepted application vs card issuance; group display by date instead of printing date redundantly. A document may be cited by multiple claims or events; an event may have many supporting records.

Keep signed document date, described event date, issue date, appointment date, scheduled date, inferred range and actual date separate. Label an estimate or disputed interval rather than rendering a fabricated precise date. Convert calendars with source notation preserved and explain conversion when uncertain. A record created in 1950 may describe events in 1941; it belongs to the 1941 event story and 1950 testimony context if both are relevant. Sort by supported precision, not an invented birthday. Date conflicts stay visible; don't merge contradictory claims to an arbitrary median.

<a id="ref-historical-narrative--historical-narrative"></a>

## Historical narrative
Write a factual chronological recount. Begin with the earliest reliable evidence, then generations, places, work, relationships, migrations, survival or losses, and later descendants if authorized. Cite each meaningful claim, distinguish documented event vs conjecture, quote the person directly when the source permits and supports it (or paraphrase), identify speaker/date/context, and avoid invented dialogue, motivations, emotional states or scenic details. Write about the murdered and persecuted with dignity, facts and without dramatization. Nazi administrative records can include inaccurate or deliberately false death dates and causes; label these as reported by the record and cross-check independent testimony and records before claiming the actual date/cause. See [Jewish genealogy](#ref-jewish-genealogy) for more. Use careful language for traumatic history and unknown fate; do not assert death because family searches were unsuccessful. Mention discrepancies and explain limits in a compact way.

<a id="ref-historical-narrative--map"></a>

## Map
Resolve historical to present-day places using authoritative gazetteers and historical maps. Store historical name, name validity dates, country/jurisdiction as of event, modern name and coordinate precision. City centroid is not a specific house, and identical street names can occur in different places. Show exact home or burial coordinates only if authorized and needed. When a town is divided or renamed, map the historical location rather than choose modern borders arbitrarily. Separate documented points from inferred movement; display straight lines only as schematic connecting points, not actual traveled paths.

<a id="ref-historical-narrative--source-navigation"></a>

## Source navigation
Person page -> assertion -> source -> original locator -> allowed preview. Provide textual descriptions when original isn't shareable. Preserve aliases for renamed IDs so citations and bookmarks remain valid. Link from timeline and map back to the relevant person and source. Include collection, file/record, page/row/date and retrieval URL instead of a generic search homepage. If a source is updated or access changes, keep original retrieval metadata and record the new access condition.


---

<a id="ref-identity-resolution"></a>

<a id="ref-identity-resolution--linking-people-and-deciding-claims"></a>

# Linking people and deciding claims

Identity resolution is separate from event interpretation and relationship proof. Start with stable person IDs and a candidate link; never use a name as a primary key.

<a id="ref-identity-resolution--candidate-generation"></a>

## Candidate generation

Preserve each observed form exactly with source, script, date and role. Generate plausible search variants (not asserted aliases):
- Diacritics, consonant substitutions, local transliterations, handwriting confusions, OCR confusions, inflected/declined forms, vowel drift, suffixes and patronymics.
- Nickname, diminutive, baptismal/religious name, transliteration between Hebrew/Yiddish/Cyrillic/Latin/Arabic etc., civil first names, married/maiden names, maiden alias, double surname, anglicization and initials; treat generic name-equivalence lists as search aids only.
- Historical place spellings, multilingual street names, administrative boundaries, town split by a river/border, changed house numbers, and named nearby districts. Link by date and historical jurisdiction, not present country alone.
- Reverse field searches (given name in surname, surname of spouse/child), exact reference number, exact birth date without name, address/household, spouse/parents, profession, witness and school/employer.
- Broaden gradually: exact -> variants -> fuzzy/soundex -> constrained contextual search -> collateral. Record actual searched variants and exclude false friends.

<a id="ref-identity-resolution--weight-of-matches"></a>

## Weight of matches

| Evidence | Interpretation |
|---|---|
| Exact unique record number within same issuing series + exact dates/place | Very strong cross-record identity; check number namespace, duplicates and transcription |
| Exact full birth date/place + matching parents/spouse or household | Strong identity, especially with independent records |
| Matching full name + rare occupation/address in compatible period | Strong lead; investigate independent identifiers |
| Same name, birth year, surname, nationality or town | Often insufficient alone |
| Name similarity, appearance, inferred religion/ethnicity, copied online tree | Not proof |
| Different close birth dates, occupation, or spellings | Not automatic exclusion; assess calendar, source quality, date precision and plausible change |
| Incompatible contemporaneous locations, parent pairs, distinct spouses, age or records proving separate people | Significant negative evidence; retain candidates separately until resolved |

A number is unique only within its record system; different numbers can refer to the same person and reused numbers can refer to different people. Verify corroboration across independent creation processes. Multiple databases indexing the same sheet reinforce discoverability, not independent historical proof.

<a id="ref-identity-resolution--identity-decision"></a>

## Identity decision

Require at least two meaningful corroborating details beyond a matching name before marking records as the same person, with independent evidence where available. These must discriminate between candidates; do not count duplicate indexes, vague year or nationality alone, or infer parents from a merged tree. For every proposed match record target/candidate IDs, supporting observations, conflicting observations, common-record dependency, missing discriminators, reviewer, decision and rationale. State which concrete evidence would falsify this match or relationship (e.g. a conflicting parent pair in an original birth act or independently demonstrated distinct residents), and the next test. Compare alternative candidates. Mark `same_person` only when identification is adequately supported; otherwise `possible_same_person` or `different_person`, with evidence. Keep standalone candidate nodes out of the established lineage graph until the link is proven. Reversible merge: select target stable ID, retain aliases, move source associations without rewriting their raw content, redirect old IDs, preserve both histories and audit who decided what and why; provide split/undo path.

Never equate:
- A shared surname/town with family kinship.
- Two people with the same name in different generations with a duplicate.
- A witness, housemate, guardian, employer or in-law with a blood relative.
- A record filing or appointment with the event occurring.
- Administrative classification, nationality or recorded residence with the person's actual identity or later fate.
- A more locally common name with a deliberate name change, motive, escape or survival. Compare dated signatures, birth record, previous name forms and a later record before assigning motive.

<a id="ref-identity-resolution--relationships"></a>

## Relationships

Represent distinct biological, adoptive, step, foster, guardian, spouse/partner, sibling, and uncertain relations as explicitly typed claims. Parent/child and sibling direction must be correct; siblings need shared parent evidence or explicit testimony. A household list may document mother, son, sister, etc., only as written. Don't infer a spouse when an unrelated adult shares a house. Don't assign an ancestor to a particular parent line from surname alone. Keep half-siblings, remarriages, overlapping marriages and name changes separate.

Check generation consistency, age plausibility (flag unusual rather than automatically reject), dated co-residence, spouse chronology, parental birth/death windows, twins and repeated names after a child's death, and cycles in established parent links. Family stories about numbers of siblings may count only survivors; use non-leading clarification and retain parallel claims.

<a id="ref-identity-resolution--evaluating-uncertain-or-conflicting-assertions"></a>

## Evaluating uncertain or conflicting assertions

Record what the source **says**, what the researcher **concludes**, and the distinction. For conflicts, retain all values with evidence, reason for preferring one, why a conflict remains and a concrete next test. Do not resolve with majority vote if sources share the same original. Consider calendar conversion, reform date and date notation (DD/MM vs MM/DD), age at event vs birth year, migration vs naturalization, registration vs issue, informant proximity, transcription/OCR, and intentional inaccuracies, without asserting any explanation as fact.

Use documented/corroborated/probable/possible/reported/disputed/rejected/unknown status per claim. Quantitative match scoring can prioritize reviews but cannot auto-promote a candidate or guarantee genealogical truth. If evidence cannot answer the target, preserve unknown status rather than fill a gap.


---

<a id="ref-international-archives"></a>

<a id="ref-international-archives--international-archival-coverage"></a>

# International archival coverage

Use this directory when a family's records cross national boundaries or when the initial Central/Eastern European and Holocaust [research directory](#ref-resource-catalog) does not cover the record class or locality. It is an expanding starting-point catalog, not a worldwide search engine. The additional resources were researched from archive/provider descriptions in December 2026; individual databases, record images, APIs and permissions must be checked at use. An institution listed here may have an online finding aid but no remotely accessible originals. Coverage varies by town, religion, year, record type and survival. Prefer free official resources; verify account, fee and access conditions before proceeding.

Choose the historical jurisdiction **at the date of the event**, not merely modern citizenship. A Russian Imperial record may now be held in Poland, Ukraine, Belarus, Lithuania, Latvia, Estonia, Finland or another successor jurisdiction; a Habsburg record may be held in multiple modern countries. Search the creating institution, archive, collection, volume and local spelling. Record historical and current place separately, with calendar and script conventions.

<a id="ref-international-archives--united-states-federal-state-local-and-community-records"></a>

## United States: federal, state, local and community records

The [newspapers and directories guide](#ref-newspapers-and-directories) expands community newspapers, street-to-ED census research, historic phone and address directories, state/city marriage indexes, and occupations/union archives. The [original US resource directory](#ref-resource-catalog--3-immigration-citizenship-and-united-states-records) includes NARA, USCIS, NYC certificates, congressional records and immigration indexes. Extend it with these sources. State laws, record start years, public-access windows and custodians differ; federal archives generally do not hold state civil birth/marriage/death certificates.

| Resource | Record classes and use |
|---|---|
| [NARA genealogy catalog guide](https://www.archives.gov/research/genealogy/catalog-guide) | Federal collection-level finding aids: identify record group, series and archival unit even when the name is absent from metadata. |
| [NARA census records](https://www.archives.gov/research/census) | Decennial population schedules 1790–1950, noting that most 1890 schedules were destroyed; pre-1850 schedules generally identify only heads of households by name. Compare original schedules and enumeration districts. |
| [1950 Census developer datasets](https://www.archives.gov/developer/1950-census) | Official digitized schedules, enumeration-district descriptions and maps. Use with the public census interface; confirm image reference and inspect handwritten rows instead of trusting automated transcription. |
| [NARA immigration manifest annotations](https://www.archives.gov/research/immigration/passenger-manifest-annotations) | Interpret later administrative markings, dates and verification references on arrival records; these may point to naturalization paperwork, but are not proof of a granted petition. |
| [Ellis Island Foundation arrival search](https://www.statueofliberty.org/arrival-search/) | New York passenger-arrival indexes and manifest access; trace both departure and arrival, last residence, contacts and fellow passengers. Other US ports require other collections. |
| [NARA passport records](https://www.archives.gov/research/genealogy/passports) | Passport applications and related indexes; inspect the original for birthplace, residence, relatives, photographs or witnesses where present. |
| [NARA Access to Archival Databases guide](https://www.archives.gov/research/genealogy/other-websites/database-links) | Search digitized federal series such as selected immigration, military, Social Security and other databases; check each series' record layout and date coverage. |
| [NARA state archives directory](https://www.archives.gov/research/alic/reference/state-archives.html) | Route to the correct state or territorial institution for state census, vital records, probate, court, tax, land and institutional records. Then identify county or municipal custodians as appropriate. |
| [CDC vital-record office directory](https://www.cdc.gov/nchs/w2w/index.htm) | Official routing to state/territory or city certificate offices. This is a directory, not a public national vital-record index. Verify eligibility and fees before ordering. |
| [Pennsylvania State Archives vital records](https://www.pa.gov/agencies/phmc/pa-state-archives/research-online/vital-records) | Historic birth/death indexes, sometimes alphabetical image PDFs, and official certificate routes. Use date and surname volume; do not assume other states have equivalent coverage. |
| [Library of Congress Chronicling America](https://www.loc.gov/collections/chronicling-america/) | Selected historic newspapers through 1963, not every newspaper or issue. Search obituaries, marriage announcements, court and school notices, businesses, addresses and OCR variants; cite issue and page. |
| [BLM General Land Office](https://www.blm.gov/services/land-records/glo) | Federal land patents, survey plats and related records. Match legal land description and retrieve the underlying land-entry case file where useful. A transfer is not automatically kinship. |
| [NARA Freedmen's Bureau](https://www.archives.gov/research/african-americans/freedmens-bureau) | Reconstruction-era labor, education, family and marriage records, rations and other papers; search local field offices, associates and institutions rather than presuming a surname or family structure. |
| [NARA Bureau of Indian Affairs tribal rolls](https://www.archives.gov/research/native-americans/rolls) | Selected tribal agency and enrollment records, not a comprehensive membership list. Respect community sovereignty and restrictions; do not conflate lineage with enrollment or citizenship. |
| [NARA military records](https://www.archives.gov/research/military) | Service, draft, pension and related files where publicly accessible; next-of-kin, spouses and dependents may appear. Check the National Personnel Records Center and limitations for modern files. |
| [VA Nationwide Gravesite Locator](https://www.cem.va.gov/nationwide-gravesite-locator/) | Participating burial listings, especially veterans; verify with gravestone images, burial records or death certificates. Not a universal cemetery database. |

<a id="ref-international-archives--russia-and-former-russian-empire--ussr"></a>

## Russia and former Russian Empire / USSR

| Resource | Record classes and use |
|---|---|
| [Russian archives guide database](https://guides.rusarchives.ru/) | Federal and regional holdings by archive and fonds; search in Cyrillic for locality and institution, then inventory and file. Catalog descriptions are not personal-name indexes. |
| [ArcheoBiblioBase](https://abb.eastview.com/) | Institutional directory and finding-aid guide to Russian archives. Cross-check current archive location and access with the actual repository. |
| [St Petersburg archives: metric-book guide](https://spbarchives.ru/infres/guides/-/asset_publisher/jeKD6SXgvoX8/content/id/5992795) | Locate religious vital registers by denomination, parish and year in the Central State Historical Archive; digital access and fees vary. |
| [Russian historical document library: genealogy and archival search](https://docs.historyrussia.org/ru/nodes/446884) | Guide to archival research including metric registers, family collections, directories and historical settlements; use it to identify the responsible regional archive. |
| [Heroes of the Great War 1914–1918](https://gwar.mil.ru/heroes/) | Imperial Russian military casualty, award, POW and service records in selected collections. Use full name, patronymic, place and unit; review scan and collection. |
| [Pamyat Naroda](https://pamyat-naroda.ru/) | Soviet WWII service, award and personnel-related archival documents. Compare full name, patronymic, birth year, locality and original file. |
| [OBD Memorial](https://obd-memorial.ru/html/help_en.htm) | Soviet WWII loss, POW and burial records; compare original documents, conflicting reports and burial transfers before concluding a fate. |
| [Ukraine central historical archive Kyiv](https://archium.cdiak.archives.gov.ua/) | Electronic holdings, inventories and selected images; search historical district and document class, including church and civil registers. |
| [Ukraine central historical archive Lviv](https://archium.tsdial.archives.gov.ua/) | Galicia and western Ukrainian historical records and electronic finding aids; search former districts and neighboring regional archives. |
| [State Archives of Ukraine](https://archives.gov.ua/) | Locate relevant regional archives and collection guides; individual oblast records and digitization are uneven. |
| [National Historical Archives of Belarus](https://niab.by/) | Historic records and finding aids, including routes for genealogical requests. Determine whether Minsk or another regional/historical archive holds the record. |
| [Lithuanian State Historical Archives](https://lvia.archyvai.lrv.lt/en/) | Religious/civil registers and historical holdings, with digitization updates; consult EAIS and linked collections. |
| [LitvakSIG All Lithuania Database](https://www.litvaksig.org/all-lithuania-database/) | Jewish regional indexes, revision lists, births and marriages. These are finding aids; retrieve original records and validate district coverage. |
| [Latvia National Archives Raduraksti](https://raduraksti.arhivi.lv/) | Digitized Latvian historical registers and population-related collections; registration and viewing conditions vary. |
| [Estonia National Archives Saaga / genealogy guide](https://www.ra.ee/vau/index.php/en/page/article/index?menuId=16) | Religious registers, soul revision lists and other historical sources; check German, Russian and Estonian locality names. |
| [Routes to Roots archive database](https://www.rtrfoundation.org/search.php) | Finding-aid database for towns and surviving Jewish records in Eastern Europe; identify collection and original repository, not just matches. |

Russian-language search terms: метрические книги (religious vital registers), ревизские сказки (tax/revision lists), исповедные ведомости (confession lists), посемейные списки (family lists), перепись (census), фонд / опись / дело / лист (fonds / inventory / file / folio). Search patronymics and feminine surname endings, pre-reform spelling, transliteration and both Julian/Gregorian dates where applicable. Do not assume spelling or calendar differences are contradictions. Imperial or Soviet military databases do not cover every person; access may be limited by location, service availability or archive rules.

<a id="ref-international-archives--central-southern-and-western-europe"></a>

## Central, Southern and Western Europe

For Poland, Slovakia, Romania and historic Hungary, start with the detailed [original source directory](#ref-resource-catalog--2-civil-records-historical-locality-census-and-archive-catalogs). Add:

| Resource | Record classes and use |
|---|---|
| [Hungarian National Archives civil register database](https://adatbazisokonline.mnl.gov.hu/adatbazis/allami-anyakonyvek/kereses) | Hungarian civil registration holdings and search; verify locality, period and image availability. |
| [Czech National Archives](https://www.nacr.cz/en/) | National records and finding aids, including historical Jewish records; regional archives hold many local registers. |
| [Moravian Provincial Archives Acta Publica](https://www.mza.cz/actapublica/matrika/hledani?lang=en) | Search digitized parish registers by place and creator, not merely surname; check parish boundaries. |
| [Matricula Online](https://data.matricula-online.eu/en/) | Participating church archives, especially Austria, Germany and nearby jurisdictions. Browse by diocese/parish and event series; coverage is not universal. |
| [German Federal Archives personal/family research](https://www.bundesarchiv.de/im-archiv-recherchieren/archivgut-recherchieren/personen-und-familienforschung/) | Federal records including military, persecution and institutional holdings; municipal civil registries and church archives hold most ordinary vital records. |
| [FranceArchives research portal](https://francearchives.gouv.fr/fr/rechercher) | National discovery portal to departmental and municipal archives; civil and parish registers, censuses, military recruitment, notarial and probate records vary by department. |
| [Archives de Paris: civil registers](https://archives.paris.fr/archives-numerisees/etat-civil-de-paris/etat-civil-a-partir-de-1860/actes-detat-civil) | Search by arrondissement, act type, year and act number from annual or decennial tables. For earlier destroyed registers check reconstructed acts. Read [document intake](#ref-document-intake--follow-marginal-annotations-to-later-records) before interpreting margin notes; current online coverage and later-added notes may differ. |
| [Italian Ministry of Culture: Antenati portal guide](https://www.territori.san.beniculturali.it/sistemi-e-portali/antenati) | Civil-registration collections by historical comune; search index and original registers, including attachments where held. |
| [State Archive of Salerno](https://archiviodistatosalerno.cultura.gov.it/ricerche/ricerche-anagrafiche) | Southern Italian genealogical research and military levy lists; look for birth town, paternal and maternal names in surviving records. |
| [PosterCosenza](https://postercosenza.cultura.gov.it/ricerca-anagrafica/) | Cosenza State Archive named-person search; use town and name variants and retrieve original conscription/civil references. |
| [State Archive of Messina military district](https://asmessina.cultura.gov.it/patrimonio-archivistico/elenco-dei-fondi-e-strumenti-di-ricerca/distretto-militare) | Military rolls and inventories organized by birth cohort. Check actual years and gaps; consult affiliated towns and sibling records. |
| [Spanish Archives PARES](https://pares.cultura.gob.es/) | Search state archives, emigration, military, notarial, administrative and colonial collections; local civil and parish registers may be held separately. |
| [Portugal DGLAB Digitarq announcement](https://adstr.dglab.gov.pt/2025/04/01/aviso-digitarq-nova-versao/) | Entry point for current Portuguese archival catalog; route to district archives, parish registers and passport/emigration collections. |
| [CBG WieWasWie](https://cbg.nl/wiewaswie-whowaswho/) | Netherlands historical civil, church and population records; use underlying archive citation. |
| [Open Archives](https://www.openarchieven.nl/) / [public API documentation](https://www.openarchieven.nl/api/docs/?lang=en) | Search Dutch and participating neighboring archival datasets, including civil and church records. Keep name and location separate in structured searches; verify original link and dataset. |

<a id="ref-international-archives--united-kingdom-ireland-and-nordic-countries"></a>

## United Kingdom, Ireland and Nordic countries

| Resource | Record classes and use |
|---|---|
| [UK National Archives family history guides](https://www.nationalarchives.gov.uk/help-with-your-research/research-guides/?research-category=family-history) | Census, military, migration, wills, courts, occupations and older records. The GRO and local archives hold many civil/parish records. |
| [England and Wales General Register Office guidance](https://www.gov.uk/research-family-history) | Historical birth/death indexes and certificate routes; verify access and fees. |
| [Scotland's People](https://www.scotlandspeople.gov.uk/index.php/search-records) | Civil registration, old parish registers, censuses, wills/testaments and related records; indexes and paid images have different conditions. |
| [National Archives of Ireland census](https://nationalarchives.ie/collections/search-the-census/) | Surviving census schedules, especially 1901/1911; original images and townland/street clues. |
| [Irish Genealogy](https://www.irishgenealogy.ie/) | Civil and selected church registrations; check privacy windows, date coverage and denomination. |
| [Tithe Applotment Books](https://titheapplotmentbooks.nationalarchives.ie/search/tab/home.jsp) / [Griffith's Valuation guide](https://askaboutireland.ie/reading-room/history-heritage/irish-genealogy/what-is-griffiths-valuati/) | Nineteenth-century occupier/land evidence useful when census or parish records are missing; occupancy changes not automatic descent. |
| [PRONI Will Calendars](https://www.proni.gov.uk/will-calendars) / [Valuation Revision Books](https://www.proni.gov.uk/valuation-revision-books) | Northern Ireland probate and successive valuation books, including townland, names and changes of occupancy. Distinguish grant, death and will dates; follow original holding. |
| [PRONI family and local history](https://www.proni.gov.uk/family-and-local-history-archives) | Church, estate, tax, manuscript and other archival paths for Ulster and related migration. |
| [Swedish National Archives digital research room](https://statensarkiv.se/digitala-forskarsalen/) | Church records, household material and other archival collections; follow households and address/location changes. |
| [Norway Digitalarkivet](https://www.digitalarkivet.no/en/) | Census, parish records and migration sources; consult searchable transcripts or digitized images and verify farm names as locations rather than fixed surnames. |
| [Danish National Archives Arkivalieronline](https://arkivalieronline.rigsarkivet.dk/en/collection/theme/1) / [censuses](https://arkivalieronline.rigsarkivet.dk/en/collection/theme/2) | Church registers and census schedules organized by parish and year; inspect images and linked holdings. |

<a id="ref-international-archives--canada-latin-america-and-oceania"></a>

## Canada, Latin America and Oceania

| Resource | Record classes and use |
|---|---|
| [Library and Archives Canada](https://www.canada.ca/en/library-archives.html) | Census, passenger/border entries, military personnel, naturalization and genealogy guides. Provincial archives hold many birth, marriage and death records. |
| [Mexico FamilySearch record collections](https://www.familysearch.org/en/search/collection/list?cqs=M%C3%A9xico) | Digitized and indexed Mexican civil registration and Catholic parish records by state and locality; search collection ranges and archival provenance. |
| [Brazil National Archives foreign-arrival records](https://www.gov.br/arquivonacional/pt-br/servicos/acervos/copy_of_acervos-mais-consultados/entrada-de-estrangeiros) | Immigration records and arrival routes; use port/date, nationality and variants; civil records are locally held. |
| [Argentina National Archive historical immigration inquiry](https://www.argentina.gob.ar/interior/archivo-general-de-la-nacion/consulta-de-antecedentes-migratorios) | Official historical immigration research route, subject to stated access; distinguish request service from open database. |
| [CEMLA immigrant search](https://www.cemla.com/buscador) | Argentina arrival indexes; verify actual voyage and original record, including alternate spelling. |
| [National Archives of Australia RecordSearch](https://www.naa.gov.au/help-your-research/getting-started/recordsearch-overview) | Immigration, naturalization, military, passenger, personal and administrative files. State/territory registries hold many vital certificates. |
| [Archives New Zealand family history](https://www.archives.govt.nz/discover-our-stories/family-history-resources) | Migration, probate, military, government and other archival holdings. Follow [life-events guide](https://www.archives.govt.nz/research-guidance/research-guides/identity/life-events) for register custodians. |

<a id="ref-international-archives--israel-asia-and-africa-selected-starting-points"></a>

## Israel, Asia and Africa: selected starting points

Israel and Jewish diaspora research also rely on the [original Jewish and wartime directory](#ref-resource-catalog), which includes Yad Vashem, Central Zionist Archives, JDC, cemetery and library portals.

| Resource | Record classes and use |
|---|---|
| [Israel State Archives](https://www.archives.gov.il/) | Government, immigration and administrative catalog holdings. Search Hebrew as well as historical place and former name; some files are restricted. |
| [Central Archives for the History of the Jewish People](https://www.nli.org.il/en/discover/archives/cahjp) | Jewish communities around the world, communal records, family papers and historical collections; use the actual archival references. |
| [National Archives of India Abhilekh Patal](https://nationalarchives.nic.in/en/online-records-national-archives-india/abhilekh-patal?language_content_entity=en) | Catalog and selected digitized historical government papers; colonial and regional institutional records may require another repository. |
| [National Archives of Japan Digital Archive](https://www.digital.archives.go.jp/?lang=en) | Government documents and historical collections. Family registers (koseki) have separate eligibility rules; this is not an open koseki search. |
| [Chinese jiapu collection guide](https://www.familysearch.org/en/help/helpcenter/chinese-genealogy-books-frequently-asked-questions) | Family lineage books: search clan, ancestral locality and characters; check edition, generation names and other sources before attaching a lineage. |
| [Philippines FamilySearch collections](https://www.familysearch.org/en/search/collection/list?cqs=Philippines) | Civil and church-record indexes/images by locality and period; access varies. Follow original creator and geographic coverage. |
| [Singapore Archives Online](https://www.nas.gov.sg/archivesonline/) | Government files, photographs, maps, oral histories and Straits Settlements records; use exact archival references. |
| [National Archives and Records Service of South Africa](https://www.nationalarchives.gov.za/index.php/search-collections) | National/provincial archive collection discovery, including government and estate-related series; consult regional custodians and access limits. |

<a id="ref-international-archives--worldwide-discovery"></a>

## Worldwide discovery

For additional national, regional and community-specific collection routes, see the [expanded country directory](#ref-expanded-country-directory), and the [collection links by research question](#ref-collection-links). Dan Munz’s linked January 1, 2027 directory covers 116 countries and territories. These are starting points, not confirmed record-level coverage.

- [FamilySearch Catalog](https://www.familysearch.org/en/search/catalog): place-based discovery for civil, church, court, census and other records in many countries; collection or film coverage is not a guarantee of remote access.
- For countries not specifically listed, retrieve the official national/regional archive and civil-registration directory, then use local-language archive titles and historical geography. Search original institutions and available digitized catalogs; disclose gaps rather than promising worldwide completeness.
- For colonial-era and enslaved, displaced or Indigenous families, search jurisdiction-specific archives, estate/probate and community sources with care. Records created by authorities may contain inaccurate or imposed names and categories. Treat community identity as distinct from archival classification and respect access rules.


---

<a id="ref-jewish-genealogy"></a>

<a id="ref-jewish-genealogy--jewish-family-history-research-names-graves-migration-and-missing-relatives"></a>

# Jewish family-history research: names, graves, migration and missing relatives

Apply when relevant; Jewish communities differ across region, religious practice, period, language and legal jurisdiction. None of these patterns proves an individual's identity or ancestry by itself. Start with [research coverage](#ref-research-coverage), [identity resolution](#ref-identity-resolution), and [source directory](#ref-resource-catalog). The [international archives](#ref-international-archives) guide locates the historical record-creating jurisdictions.

<a id="ref-jewish-genealogy--a-practical-identity-checklist"></a>

## A practical identity checklist

- **Read Hebrew gravestones.** An inscription often supplies the father's Hebrew given name. Transcribe the complete stone and photograph (if permitted), including Latin and Hebrew lines, dates and relationships, before interpreting. בן (ben, son of), בת (bat, daughter of), or ב״ר (often child of Reb) can identify a father; words for wife/spouse and titles must be read in context. Do not mistake an honorific, priestly/Levite designation or formula for a surname or father. A stone may have been erected later and its informant can be mistaken. Verify the father against birth/marriage records, sibling stones or other sources. Record cemetery, section, row/plot, stone location and source image; when only a burial index is available, label it as such. Use [JewishGen tombstone guide](https://www.jewishgen.org/InfoFiles/Tombstones.html), [JOWBR](https://www.jewishgen.org/databases/cemetery/) and local cemetery registers.
- **Retain all name forms.** Search literal observed Yiddish, Hebrew, German, Polish, Hungarian, Russian, and later English or Hebraized names, plus locality-appropriate languages such as Ladino, Arabic or Romanian. Generate bounded phonetic and script variants; search both name orderings, diacritics, patronymics, double given names, nicknames, religious/civil/maiden forms. For example Yaakov, Jakob, Jakub, Jákob/Jakab and Jack are plausible search forms in different contexts. János is usually the Hungarian form of John rather than Jacob; only use it as a candidate alias if contextual evidence supports it. A person can use unrelated secular and religious names; do not equate them automatically. [JewishGen given names](https://jewishgen.org/databases/givennames/hebnames.htm) and [Names of the Jews](https://www.jewishgen.org/InfoFiles/namfaq0.htm) are discovery guides, not proof.
- **Check maternal surnames.** Where religious marriages were not recorded or recognized by civil authorities, children could be listed under their mother's surname or be described as born outside a civil marriage, despite a religious union. Search civil birth entries under the mother's maiden name, both parents, later marriage/legitimation amendments, banns and religious registers. Do not infer paternity, illegitimacy in a family or intent from a surname or official classification.
- **Use naming patterns cautiously.** In many Ashkenazi families a child's name recalls a deceased relative; practices vary (e.g. naming after living relatives in some traditions). Reused given names can help generate hypotheses for siblings and prior generations but are never proof. Multiple children can bear the same name when an earlier child died.
- **Pre-surname records.** Fixed hereditary names were imposed or adopted at different periods and under different laws, often in parts of Central and Eastern Europe in the late eighteenth or nineteenth centuries. Before fixed names, use patronymics, occupation, locality, house number, community/family register, spouse, witnesses and siblings. Don't invent a standardized surname for someone whose record shows only a given name and father.
- **Dates.** The Hebrew calendar day starts at sunset. For an event near sunset or with unknown time, preserve both date systems and adjacent Gregorian possibilities. Distinguish death, burial, birth, circumcision, registration, religious ceremony, civil marriage and filing dates. Hebrew year numerals may omit the thousands and Jewish dates may be transcribed imperfectly. Check the [Jewish calendar guide](https://jewishgen.org/InfoFiles/m_calint.htm) and independently confirm candidate date conversions. For Russian/European records check Julian vs Gregorian where historically appropriate. A small discrepancy calls for review, not silent correction or automatic rejection.
- **Places, addresses and networks.** Build a locality table with each historical name, script, historical border and district/parish/registry responsible at the event date. Search town, exact address, witnesses, spouse, siblings, congregation, burial society, school and occupation as well as surname. Family ties need proof even when people share an address or town.

<a id="ref-jewish-genealogy--region-and-record-strategy"></a>

## Region and record strategy

| Target | Start here |
|---|---|
| Global Jewish genealogy | FamilySearch; JewishGen (country and community databases, cemetery and synagogue records); Ancestry; Geni/MyHeritage trees as clues; BillionGraves and Find a Grave; historic newspapers. Obtain the original or cite the index honestly. |
| Holocaust and postwar missing persons | Yad Vashem names and documents, including search by **Page of Testimony submitter** (search a known relative who may have submitted several pages); Arolsen Archives/DP files; USHMM; USC Shoah Foundation testimony; Yizkor books/necrology; JDC and Red Cross tracing; postwar emigration and compensation files. |
| Poland and Galicia | JRI-Poland; Gesher Galicia; Polish State Archives and civil/religious marriage records, including mother-surname entries and later marginal amendments. |
| Lithuania, Belarus, Ukraine and former Russian Empire | LitvakSIG; JewishGen regional indexes; Routes to Roots; national and Jewish-community registers, patronymic/revision lists and adjacent jurisdictions. |
| Germany | Mapping the Lives; Bundesarchiv online memorial book; local Stolpersteine projects; GEDBAS (tree clues); Archivportal-D Wiedergutmachung (restitution/compensation) finding aids and original files where accessible; state archives. |
| Terezín and the Protectorate | Holocaust.cz victim and document collections: transport lists, Terezín registrations, death register entries. Read the underlying original. |
| Hungary and former Hungary | JewishGen, Hungaricana, Hungarian National Archives, FamilySearch local civil/religious registers. Account for postwar border changes. |
| Israel and Mandatory Palestine | Israel State Archives, IGRA All Israel Database, Atlit clandestine immigration research center, Gravez, local burial societies, National Library of Israel, Central Zionist Archives. For missing relatives also check tracing archives; prepared inquiries require approval. |
| Emigration | Passenger manifests, departure and arrival lists, naturalization and immigration files, emigrant siblings, landsmanshaft (hometown society) records including burial sections, memorials, minutes and membership lists; cemetery lot cards, community press and directories. |

For specific entry points, access notes and official source links consult [resource catalog](#ref-resource-catalog) and [international archives](#ref-international-archives). No site is exhaustive; a matching surname or an entry in several derivative databases still needs identification.

<a id="ref-jewish-genealogy--holocaust-record-interpretation"></a>

## Holocaust record interpretation

Perpetrator documents were produced by a persecuting administrative system, not neutral vital records. Some camp death records give invented dates, times or causes, and many deaths were unrecorded. Preserve reported values as **recorded**, not necessarily actual. Compare prisoner number and identity, contemporary arrival and transport records, surviving witness accounts, later tracing, memorial and other independent evidence. Check the [Arolsen Archives death-register e-Guide](https://eguide.arolsen-archives.org/en/archive/details/death-register-entry-for-deceased-concentration-camp-prisoners/) for record purpose and documented unreliability. An official death entry may establish that a death was registered, while the cause and precise date remain unreliable. Never infer death merely from a summons, missing registration, deportation order, absence or failed postwar search. Similarly, a survivor list entry does not prove every later event.

Write about people who were murdered, persecuted, displaced or whose fates remain unknown with precision and dignity. Do not dramatize or invent thoughts, motives or suffering; factual historical context and carefully attributed testimony are appropriate. Distinguish victims' testimony, perpetrator claims and historian synthesis.

<a id="ref-jewish-genealogy--before-declaring-a-dead-end"></a>

## Before declaring a dead end

For each unresolved claim, attempt at least five materially different and relevant avenues where available: (1) names/script and date variants, (2) original historical civil/religious and neighboring jurisdiction records, (3) sibling/parent/spouse/associate records, (4) alternate record classes such as school, work, burial, military or directory, and (5) later immigration, testimony/tracing, land or probate sources. Vary record creators rather than counting five spellings of one query. Record these independently, including blocked/unsearched routes with reason. If fewer than five genuinely applicable avenues can be attempted, explain the constraints; don't claim exhaustiveness. Check [advanced discovery](#ref-advanced-discovery) for substitute routes.

If a useful record remains inaccessible, draft a concise inquiry in the archive's working language and an accurate translation for the researcher. Include only relevant deceased-person details, exact date ranges, historical place, collection/file/folio/act identifiers, specific record sought, and an explicit no-cost/no-action-without-approval constraint where applicable. State whether you need a catalog lookup or actual copy and ask about access/fees; **never send it without explicit user approval**. Do not include living relatives' identifying information in letters or public output. If the user has authorized free accounts, use existing authorized access or create a free account only when needed, using the minimum required information and no payment method or paid trial. Do not subscribe to marketing or submit family data for account creation. Standard CAPTCHA/human verification may be completed once only with the user’s permission and the site/tool’s permitted procedure; stop on the first rejection or block and never retry, circumvent, evade or abuse. If account access requires user verification, payment or a block remains, stop that route, give the exact page, what’s required and the next action; do not bypass. Record it as not searched (blocked) or partial if some pages genuinely were inspected; keep working on other available routes.


---

<a id="ref-newspapers-and-directories"></a>

<a id="ref-newspapers-and-directories--newspapers-directories-address-based-census-and-occupational-research"></a>

# Newspapers, directories, address-based census and occupational research

When a birth or marriage record is blocked, look for independently created local records. A person's name, a neighborhood, a relative's married name, an occupation, and a recurring directory identifier can unlock a family branch. This works for any heritage, not just Jewish communities.

<a id="ref-newspapers-and-directories--community-newspapers-and-notices"></a>

## Community newspapers and notices

- Search general local press as well as religious, immigrant-language, community, trade and neighborhood publications. Use the country's historical spelling, original script, maiden and married surnames, initials, patronymics, relatives, businesses and street names. Test both full-name ordering and individual words near a known place.
- Search separately for death and funeral notices, memorial notices, condolence announcements, marriage announcements, community society reports, shop advertisements, court notices, school lists and trade news. Jewish shiva notices may list siblings and their married surnames even when an obituary does not. A later obituary may independently anchor a parent's name, hometown, spouse, displacement route and occupation. Clearly attribute what the notice itself says; verify with another record and check whether two publications copied the same family notice.
- Search each discoverable relevant issue and its attached PDF or scanned page, not just the publisher's website. When OCR is poor, browse the issue around the date and section, inspect column headings and nearby pages, and try spelling/character variants. A text extraction is not visual inspection. Record issue date, volume/number, printed page, image/PDF frame, column or table row, exact URL and extraction/inspection type.
- Context matters: a surname in the place name, congregation, hometown association or business sign is not proof of kinship. A storefront photograph establishes a business at an address and time, not the identities of its proprietors. Find contemporaneous advertisements, legal registration, trade notices or a directory that names the owners. Deeds show property ownership, not necessarily business ownership or occupancy; search the local business-certificate or assumed-name files as well as corporate registries and property records. For a historical synagogue or congregation, look at its dated bulletins and memorial-donation lists; determine who is speaking and whose relationship is described before assigning any kinship.
- Save originals or page crops only within access and reproduction terms. Keep restrictions, attribution and original locator; use link-only citation if reproduction is barred. Obituaries and shiva listings can identify living relatives and current addresses; do not publish them or use them for locating living people.

<a id="ref-newspapers-and-directories--from-a-name-hit-to-a-verified-clipping"></a>

## From a name hit to a verified clipping

1. **Build a coverage table.** Use one row for each publication, town, date window, language and edition. Record what you actually inspected, the number of readable issues, gaps, rate or access limits and any selection rule. For a weekly insert, confirm its weekday in dated issues. Sample that weekday across a run and check holiday changes, irregular publication and supplements. Report a sample as a sample. Split searches by place and period when several people are working together.
2. **Use the right finding aid.** For example, try [Jagiellonian Digital Library](https://jbc.bj.uj.edu.pl/) for Kraków newspapers and dated supplements, [ANNO](https://anno.onb.ac.at/) for Austrian papers and commercial notices, [Compact Memory](https://sammlungen.ub.uni-frankfurt.de/cm) for German-language Jewish periodicals and [the Aufbau index](https://www.calzareth.com/aufbau/search.html) for New York family notices. Follow the index date into the [Leo Baeck Institute collection](https://archive.org/details/aufbau). Digitized bound volumes may show facing pages in a single frame. Verify title, issue, edition and printed date on the scan. An archive mirror and the library’s original represent one publication.
3. **Look for forms a literal search misses.** In Polish try the surname stem with case endings and historical forms such as -owi, -owej and -ówna. The last often indicated an unmarried daughter. Treat this as a linguistic clue. A courtesy title such as WP. can look like initials. In German try older spellings of occupational terms. Search common-noun surnames with a first name or business, and inspect the language before attributing a match. For Yiddish search original script and multiple phonetic spellings. Check a known occurrence before interpreting a miss.
4. **Read the full unit.** Start one item above and finish one below. Inspect headings on earlier pages, indents, punctuation and column breaks. In a children’s correspondence column, a question can close the previous reply and a name can stand alone. Do not assign a nearby poem or puzzle by proximity. Store a context crop and a readable detail when permitted, with the original scan, hash, bounding box, issue citation and page link. Keep transcription, translation and assessment separate.
5. **Build a dated chain.** Search the next several issues after a death. A first condolence may say only “our director.” Later notices can give the employee’s name, relationship or society. Keep the first notice provisional. For ads, compare the same trade name and phone in consecutive editions and verify any address change against dated directories. A shop address, a reply address and a residence have different meanings.
6. **Separate publication from identification.** Record what the paper printed, the case for a match, conflicting details and the next discriminating check. A name and a city can fit several families. Two contributors on the same page need not have met. A speech, a notice and a law may refer to the same event. Check origin before counting independent sources. Put unlinked names in a lead list outside the pedigree.

<a id="ref-newspapers-and-directories--optional-local-ocr-review"></a>

### Optional local OCR review

The [press search helper](https://github.com/anihakutin/genealogy-research-skill/blob/main/genealogy-research/scripts/press_search.py) accepts UTF-8 plain text obtained with permission. From the skill folder run, for example, `python scripts/press_search.py --term Nordfeld --term Nordfeldówna issues/*.txt > private-review.jsonl`. Keep this output private. Each row records the file, search time, exact terms, available SHA-256 and a status. It folds case and diacritics, checks whole words and joins some visibly hyphenated line breaks. Context stays in the original spelling. A block is separated by form feeds and line numbers start at one within it. Neither is a verified page number. Inspect the page image for each candidate, including apparent joins across columns.

The helper flags common error responses and blanks. Check file completeness separately against the archive inventory. A file omitted by the shell pattern cannot be counted. A legible fragment may still be truncated. Run a known positive from the same title through the same process, inspect a few misses and log independent coverage in the research ledger. A no-match result concerns only the given text and terms. Never infer a person’s absence from it.

<a id="ref-newspapers-and-directories--historical-directories-and-civil-indexes"></a>

## Historical directories and civil indexes

Phone books and address directories have different coverage. A phone book may omit unlisted households, people without a phone, or a business listed under a different name. A reverse-address book may locate tenants even when the name is misspelled. Inspect the heading and edition's abbreviation key for street-number shorthand, directional streets and listings spanning columns. Record printed page and viewer frame separately. Compare adjacent years: exact name plus a recurring historical telephone listing, address, occupation, or spouse may connect two listed records. An address change alone does not establish the date of a move; it may be a business, shared line or stale listing. Never call a historical number or use it for locating living people.

Alphabetical index images are often organized by initial surname letters, half-year, borough, bride/groom, or phonetic codes. Determine which sorting scheme applies before searching. For US Soundex-style indexes, calculate the code for every variant with the repository's rules; visually locate the entire code group and name range, including adjacent frames, supplements and crossed-out or handwritten entries. Different spellings may have the same code, and coding errors are possible. Verify a known entry in the same group or explicit beginning/end boundaries; distinguish sampled and complete group inspection. OCR failure is not a negative search. If a surname is absent, also try its alternate code and the other spouse's index. Particular localities may maintain separate city, county and state indexes, so verify legal coverage rather than assuming the statewide index includes the city.

<a id="ref-newspapers-and-directories--address-first-census"></a>

## Address-first census

When the name index fails, use the oldest reliably remembered street or house number, historic ward/district map, and neighboring intersections to locate the enumeration district(s). A street boundary can occur in several districts; check both sides, names/number changes and relevant year. For the 1950 U.S. census, NARA publishes state-level JSON enumeration descriptions, official maps and population schedule image locators in its public [open data guide](https://www.archives.gov/developer/1950-census). Select the relevant county/district from the catalog or metadata, then inspect the original pages and address/household columns (including continuations and out-of-order supplements) via allowed access. Its JSON is a finding aid, not a people index. Use an official download route and avoid unnecessary bulk downloads; stop on access failures and log unread images. A neighboring address or name is only a lead. Corroborate age, family composition, birthplace and occupation.

A street-specific search can be performed by the user or agent without requiring a paid genealogy subscription:
1. Identify the historical address and approximate residence year from records or attributed family testimony.
2. Find the relevant ED description and map, recording all candidate districts.
3. Identify the page/frame and address columns, review all relevant household rows, and compare occupation and birthplace with the candidate.
4. Log precisely which pages and house ranges were actually read, which were blocked, and why. Do not represent a list of EDs as an exhaustive census read.

<a id="ref-newspapers-and-directories--occupational-and-community-association-records"></a>

## Occupational and community association records

Start with the trade and time/place rather than the name alone. Trade directories, city/business licenses, factory inspection reports, labor union locals, membership and benefit records, employment ads, apprenticeship records, trade magazines and corporate filings may provide employer names, work addresses and links to migration or relatives. Use city directories and census occupation terms (e.g. cutter, tailor, garment worker, neckwear) to find alternative vocabulary. Unions and factories are distinct organizations; a collection about a trade is not proof of individual employment or membership. Find the responsible organization, exact archival collection and applicable access conditions. Do not contact unions, employers, archives, or living relatives or pay without specific authorization.

Hometown societies (landsmanshaftn), religious congregations, burial societies and community yearbooks can connect immigrant neighborhoods to European or other towns. Find the original membership/plot or society record, verify the individual and distinguish affiliation from ancestry.

<a id="ref-newspapers-and-directories--practical-discovery-resources"></a>

## Practical discovery resources

| Source | Use and limits |
|---|---|
| [NYPL Jewish newspapers online guide](https://libguides.nypl.org/jewishnewspapers/onlinenewspapers) / [non-English NYC press](https://libguides.nypl.org/nycnewspapers/nonenglishlanguage) | Find press in English, Yiddish, Hebrew and other languages, local titles, microfilm and licensed holdings. Access and publication dates vary. |
| [National Library of Israel historical Jewish press](https://www.nli.org.il/en/discover/newspapers/jpress) / [Forward](https://www.nli.org.il/en/newspapers/?a=cl&cl=CL1&l=en&sp=frw) / [Der Tog](https://www.nli.org.il/en/newspapers/dertog) | Search or browse digitized periodicals and variant spellings; consult issue and page, not only OCR. |
| [Flatbush Jewish Journal](https://www.flatbushjewishjournal.com/) / [Boro Park 24](https://www.boropark24.com/) | Local community announcements and obituaries, potential historical family relationships; respect publisher rights, privacy and access. |
| [NYPL Brooklyn telephone/address directory holdings](https://libguides.nypl.org/telephone/brooklyn) / [Manhattan holdings](https://libguides.nypl.org/c.php?g=1068095&p=7777035) / [historical business research](https://libguides.nypl.org/familybusinessresearch/citydirectories) | Locate annual name/address and business listings, including microform or on-site volumes. |
| [Brooklyn Public Library family history guide](https://www.bklynlibrary.org/cbh/collections/research-guides/family-history-genealogy) | Discover digitized and physical city and telephone directories, neighborhood newspapers and other research collections. |
| [Internet Archive Brooklyn telephone directory collection discovery](https://archive.org/search?query=title%3A%28Brooklyn+Telephone+Directory%29) | Search public original scans by title, edition and year; use the viewer frame and printed page. Read pages visibly; text extraction may have column-order mistakes. |
| [Reclaim the Records NYC marriage license index](https://www.reclaimtherecords.org/records-request/2/) / [NYC marriage index 1950 onward](https://www.nycmarriageindex.com/) / [NY State outside NYC](https://www.reclaimtherecords.org/records-request/9/) / [New Jersey index](https://www.reclaimtherecords.org/records-request/16/) | Public marriage index scans and selected structured data, not full certificates. Browse chronological/name or Soundex group where applicable; NYC and NY State are different series. |
| [1950 US Census open data](https://www.archives.gov/developer/1950-census) / [official search](https://1950census.archives.gov/search/) / [Unified ED Finder](https://www.stevemorse.org/census/unified.html) | District descriptions, original schedule images and historical street-based search, with source-specific access and coverage. |
| [NYC ACRIS public property records](https://www.nyc.gov/site/finance/property/acris.page) / [NYC Open Data real-property legals](https://data.cityofnewyork.us/d/8h5j-fqxa) / [Manhattan County Clerk business certificates](https://www.nycourts.gov/courts/1st-judicial-district/new-york-county-clerks-office/business-department) | Trace legal parcels and property owners separately from sole proprietors or general partnerships using local business certificates. Availability, historical coverage and fees vary; no request without consent. |
| [Cornell Kheel ACWA records](https://rmc.library.cornell.edu/EAD/htmldocs/KCL05619.html) / [textile and garment guide](https://guides.library.cornell.edu/francesperkins/textileunions) / [NYU Tamiment union ephemera finding aid](https://findingaids.library.nyu.edu/tamwag/pe_019/) | Occupational sources, including historical labor/garment records and manufacturer directories. Check access and whether named worker records survive. |
| [Center for Jewish History landsmanshaft records guide](https://libguides.cjh.org/genealogyguides/landsmanshaftn/locating_records) / [Jewish Genealogical Society of New York](https://jgsny.org/) | Hometown associations, burial and local genealogy pathways. |
| [archival.name Kraków/Podgórze censuses](https://archival.name/krakow/censuses/) / [Galicia directories](https://archival.name/galicia/directories/) / [regional collection guide](https://archival.name/galicia/) | Search digitized census, address/trade/directories, house lists and conscript finding aids, including links to originals. Automated transcriptions and linked family suggestions are leads, not independent proof. |

These sources are starting points and do not imply complete coverage, free access to every record, or authorization to reproduce material.


---

<a id="ref-research-coverage"></a>

<a id="ref-research-coverage--research-coverage-and-durable-search-ledger"></a>

# Research coverage and durable search ledger

"No stones left unturned" is an auditable coverage goal, not a promise that records exist. For each open question, state search space, what was actually inspected, unresolved barriers, and the next highest-yield route.

For archive selection, use [research website directory](#ref-resource-catalog) and [international archival coverage](#ref-international-archives). When an initial search stalls, apply [advanced discovery](#ref-advanced-discovery) to trace emigrant siblings, alternate spellings, unindexed documents and substitute record classes.

<a id="ref-research-coverage--build-a-plan"></a>

## Build a plan

Construct a timeline of known anchors and historical jurisdictions. Determine which institutions created relevant records at that date and which repository holds the originals now. Work out where a person could be recorded independently (birth, marriage, family, death, census, residence, religion, school, occupation, war, displacement, immigration, citizenship, burial). Rank routes by discriminatory value, availability, relevance and user budget. Search exact current and historical locality names, parish/district and neighboring registers, not just country.

Start from one proven event and move in both directions. Inspect original images and companion records (marriage banns/attachments; household registers; page backs; an application followed by issue/approval/rejection/receipt; file serial; arrival and departure; death register and interment). Trace record identifiers across repositories. Note address translation and boundary shifts.

| Research question | First-line evidence | Additional routes |
|---|---|---|
| Parents, siblings, maiden name | Birth, baptism/circumcision or religious registers, original marriage and death records | Banns and attached birth certificates, family/household/census, probate, guardianship, siblings' birth acts, gravestones, school entry, property records |
| Residence, occupation | Population registers, censuses, directories, address cards, school/employer records | Tax, business/professional licenses, trade directories, community dues, newspapers, witnesses, mapping historical addresses |
| Migration, border crossing | Original passenger lists, visas, naturalization petitions, border and arrival lists | Alien-registration/A-files, departure manifests, passport applications, sponsorship records, consulate files, family member's immigration papers |
| Wartime whereabouts | Registration, identity card file, residence records, work permits, ghetto/camp lists | Transport rosters with status/destination, local archives, labor files, refugee/DP registration, tracing inquiries, relief registers, testimonies and family correspondence |
| Death, survival, burial | Contemporary death register, burial record, cemetery/grave image, survivor testimony | Hospital/camp death registers, probate, obituaries, repatriation, displaced persons/missing inquiries and memorial testimony; a memorial alone may report presumed death |
| Earlier generations, historical lineage | Contemporary civil/religious registers and archival deeds | Published genealogies, rabbinic/community histories, local historiography and manuscripts as leads; prove each generational link |

<a id="ref-research-coverage--jewish-and-european-wartime-research-when-relevant"></a>

### Jewish and European wartime research (when relevant)

Use official source descriptions and current interfaces. Search the original civil and religious repositories for the locality; national/regional archives may hold the ledger even if an index appears elsewhere. Relevant discovery starting points:
- [Yad Vashem collections](https://www.yadvashem.org/collections): victim and survivor name records, Pages of Testimony, individual and group documents; expand linked collection and distinguish a record's stated status from death.
- [USHMM Holocaust Survivors and Victims Database](https://www.ushmm.org/remember/resources-holocaust-survivors-victims/database-of-holocaust-survivor-and-victim-names) and [collections](https://collections.ushmm.org/): index name record IDs, source collection, archival reference and source original. Check alternate-name and related-person entries, then original access.
- [Arolsen Archives](https://collections.arolsen-archives.org/en/search/): incarceration, forced labor, displaced persons, emigration, postwar tracing. Search spelling/transliteration and dates; compare record group and file ID; distinguish materialized index from scan.
- [JDC Archives](https://archives.jdc.org/): refugee and emigration records, relief/missing-family correspondence, postwar resettlement.
- [JewishGen](https://www.jewishgen.org/), [JRI-Poland](https://www.jri-poland.org/), [Gesher Galicia](https://www.geshergalicia.org/): indexes, historical town pages, records and research aid; verify originals where possible.
- [Jewish Historical Institute](https://www.jhi.pl/en/), [Polish State Archives](https://www.szukajwarchiwach.gov.pl/), [IPN](https://ipn.gov.pl/): collections and finding aids, government/civil records; search the original Polish/German terminology and collection number.
- [FamilySearch catalog](https://www.familysearch.org/search/catalog), local vital-record offices, national archives and historical libraries: locate films/books/pages, coverage, access conditions. Check lawful viewing options and public alternatives.
- [Central Zionist Archives](https://www.zionistarchives.org.il/en/), Red Cross/restoring-family-links agencies, national libraries and digitized newspapers: postwar search submissions, notices, immigration and refugee paths.
- [US National Archives](https://www.archives.gov/), immigration and naturalization indexes, congressional records, state/city registers, cemetery registers and newspaper archives: evidence of identity and migration, not automatic proof of permanent status or arrival.

Repositories change policies, fees, interfaces and coverage. Verify access at use. No archive is universally complete. Search prewar and postwar both even when the last record is wartime. Keep missing persons as unknown unless evidence proves fate. A transport *order* or application denial isn't a completed transport; a later issuance or receipt may change the timeline, and still doesn't establish later survival.

<a id="ref-research-coverage--collateral-and-geography"></a>

### Collateral and geography

If parents' event year is absent, search a sibling or cousin with a surviving year, a spouse's marriage, a parent's death or burial, school records or census. Cross-check same-address relatives rather than attach every occupant. Search both sides of a renamed/divided locality and historic jurisdictions. When a town's birth ledger is missing, find duplicates (civil/religious copy, district archive, marriage attachment) rather than infer parentage. Trace those who survived, relocated, submitted testimony or searched for relatives without presuming family consent for contacting living people.

<a id="ref-research-coverage--search-execution-and-auditing"></a>

### Search execution and auditing

For each pass create a matrix with questions as rows; windows/collections/variants or jurisdictions as columns; mark `not searched`, `searched-match`, `searched-no-match`, `partially searched`, `access blocked`, `not applicable`. Capture:
- stable search ID, target ID or claim, investigator/date, repository/collection and link;
- exact query and variant(s), filters, period, place, index vs original, pages/rolls/files inspected, known-positive control query and actual result for negative searches (or why not verifiable), results with exact locators;
- scope/coverage gaps, blocked reason (login, fee, missing year, network error, no scans, item restricted, unindexed), and next action or condition;
- candidate exclusions with reasons. A failed search is not a zero result. An empty search on an unindexed or incomplete collection is not absence.
- corroboration dependencies and date checked. Don't repeat unchanged negatives unless new index releases, new aliases, new location or a source correction justify it.

Record collection range versus actual range inspected. For a huge unindexed ledger, narrow via alphabetical index, act number, date range, or film; report partial coverage. If a site fails, verify ordinary access, try an authorized alternative repository/catalog or request route, and record the limitation. Follow actual tool and service authorization rules. Do not circumvent restrictions or guess hidden endpoints.

Apply the [controlled-negative and page-read workflow](#ref-research-integrity); record pages actually inspected separately from files downloaded. When multiple researchers work independently, share the baseline IDs and ledger; assign nonoverlapping question/collection slices and one researcher per provider; stop that provider for all researchers at the first access block; require returned sources, negative results and conflicts; aggregate after verifying each result. Do not combine confidence by counting agents, especially when they accessed the same underlying index. Reconcile recurring researchers' work by search ID/coverage.

<a id="ref-research-coverage--closure-and-follow-ups"></a>

### Closure and follow-ups

Close a question only when the proposition is supported at the necessary specificity or explicitly abandoned by the owner. Distinguish a finished search pass from a solved identity. Before declaring a dead end, try five genuinely distinct, relevant research angles where accessible, documenting each. If fewer than five can reasonably be inspected, report the unsearched routes and why; do not claim an exhaustive negative. If a promising collection is not accessible online, record the exact archive/call number, specific page or individual reference, fields and requested copy; prepare an accurate, limited inquiry in the archive’s working language and a translation in the researcher’s language, for explicit approval before sending. No fees, external communications, submissions or postings without explicit approval. Authorized free account creation and sign-in are permitted within service rules; never require a card or paid subscription, and stop if authentication needs the user. A human-verification challenge may be attempted once only if user, site and tools permit; stop at the first rejection or access block with no retry or bypass. If a login, verification, payment or service outage blocks the route, provide the exact page, requirement and specific user step; mark it not searched (access blocked), or partially searched only if actual records were inspected. If approved, track the request, receipt, expected response and no-duplicate follow-up. Keep separate stages: sent, received, incomplete intake, case registered/queued, search result, quote awaiting approval, and record received/inspected. A case registration or waiting-time notice is not evidence that a search was performed or a record located. Save the case reference, stated queue and next permitted follow-up privately; wait through the indicated queue without duplicate requests while pursuing other sources. Check the receiving office’s current requirements before drafting: for example, [Gdańsk State Archive](https://gdansk.ap.gov.pl/pl/top/zalatwianie_spraw) describes required requester identity/address, purpose, and a narrowly scoped search, and [Kalisz State Archive](https://www.kalisz.ap.gov.pl/zalatw-swoja-sprawe/chce-zamowic-kwerende) describes quotes and variable waiting times. Requirements and charges differ by office and request type. Disclose only necessary requester details with explicit permission; if the office requests an address, do not infer or reuse a previously disclosed address for another recipient. Separate obtaining a free locator or cost estimate from commissioning a paid search. Respect office closures, time zones and holiday schedules. Follow user preference for continuing indefinitely; use a reasonable periodic fresh-source pass, stop if requested, and notify only meaningful new evidence or an actionable blocker. A pending external response is a blocker, not permission to stop digital research.


---

<a id="ref-research-integrity"></a>

<a id="ref-research-integrity--research-integrity-interviews-controls-and-independent-review"></a>

# Research integrity: interviews, controls and independent review

This guide incorporates methods inspired by [Paper Trail](https://github.com/nachoiacovino/skills/tree/9a9be07684e10a620a16ce75a9b9b12787850ffe/skills/paper-trail), by Nacho Iacovino (MIT). It strengthens rather than replaces the identity-resolution, consent and five-angle rules in this skill.

<a id="ref-research-integrity--begin-with-the-family-not-a-search-engine"></a>

## Begin with the family, not a search engine

For a new tree with insufficient anchors, collect information in small conversational batches (one to three questions). Ask what outcome matters, inspect existing documents and tree exports, and then ask for one deceased relative's name, approximate date and locality, or an equivalent unique record identifier. Preserve how the family actually says or spells the name. Ask open questions instead of proposing an answer; label any prompted answer and the informant's firsthand versus secondhand knowledge. Ask about maiden names, siblings, work, moves, places of worship and family papers only when material. Let a person skip sensitive subjects. Never collect living relatives' details beyond the private name/relationship allowance.

Read back the starting facts briefly, with source and uncertainty; ask for corrections. If there is a usable anchor, start searching without delaying for a complete pedigree. If none exists, prepare a short unsent message for a knowledgeable relative, in their language with translation, asking three to five focused questions. Keep existing family files private and reuse the existing workspace; do not send or publish without approval.

Work from the nearest adequately identified deceased ancestor toward earlier generations. Recent death records, obituaries, burial inscriptions and migration documents may reveal the exact home town and therefore the correct older registers. Do not leap over an unsupported parent-child link.

<a id="ref-research-integrity--control-a-negative-search"></a>

## Control a negative search

A zero hit only has meaning when the search method demonstrably works in the relevant collection.

1. Establish the exact collection, date/locality coverage, query fields, filters, index/scan access and any gaps.
2. Select a positive control: a record already known to appear in that collection from its own page or trustworthy locator, preferably a similar date, locality and script.
3. Search for the control using the same method and comparable filters as the target. Record the control query, actual result and exact locator. Do not substitute a different database or a broad known surname hit.
4. If the control fails or cannot be established, report unverified/unsearchable coverage, not an evidentiary absence. If the control succeeds, log a scoped no-match, not an exhaustive claim that no record exists. Avoid repeated searches with unchanged scope.
5. For manual registers use the correct volume, period, page range or yearly index; verify completeness and legibility. No-match requires a documented coverage boundary and, where feasible, a known entry demonstrating that the route works. Keep partial and missing pages explicit.

Example (fictional): Births, Exampletown 1880–1885, searched index for A. Example, 0 results. Control B. Sample (known act 18, 1882) retrieved with the same filters. The searchable index was tested; individual unindexed pages were not inspected. This does not rule out a birth in the town.

**Downloaded is not examined.** Maintain an actual-read ledger, one entry per examined page or frame, including relevant text or what was actually on the page, the locator, date, reader and legibility. A page count derived from a PDF or finding aid is not a count of pages read. Keep unread downloads separately. For every negative claim specify whether the reader checked only an index, actual images or another layer. Do not write boilerplate pretending a page was read.

<a id="ref-research-integrity--optional-local-ledger-helper"></a>

### Optional local ledger helper

The no-code workflow can use a private table or conversation log. For coding environments, `scripts/research_log.py` validates one entry and appends it to an explicitly selected private JSONL ledger; it rejects `no_match` without an actual positive-control result and locator, and page entries without an observation. It validates required fields, not the truth of the observations. Use one coordinator for writes, and keep the ledger outside the public repository.

Fictional search entry (adapt to the actual investigation):

```json
{"kind":"search","id":"s1","researcher":"reader","repository":"Example archive","collection":"Births","locator":"Book 123","target":"A. Example","query":"A. Example","filters":"1880–1885","coverage":"yearly index only","observation_type":"index","status":"no_match","control_retrieved":true,"control_query":"B. Sample","control_result":"found act 18","control_locator":"Book 123 act 18","control_scope":"same collection and dates"}
```

Save as a private JSON file and run `python scripts/research_log.py --ledger /private/path/ledger.jsonl /private/path/entry.json` from the skill folder. For a page observation use kind `page`, id, researcher, repository, collection, locator, page, observed_content and legibility. For blocked or partial searches use the corresponding status plus limitation and next_step. Do not invent a control to satisfy validation.

<a id="ref-research-integrity--independent-transcription-and-adversarial-review"></a>

## Independent transcription and adversarial review

For a high-impact or difficult-to-read document (especially the only support for a proposed parent link), ask another authorized reader/model to transcribe the relevant page without the expected person's name, hypothesis, first transcript or suggestive file name. Use a neutral local working copy, keep the original and provenance key privately, and remove metadata on the copy only where appropriate. Names written on a page remain visible. Metadata stripping is not anonymization; do not send private or restricted records to another provider or person without authorization. If no independent reader is available, mark that limitation and ask the user to inspect the disputed handwriting.

Reconcile the readings by comparing the original pixels, handwriting elsewhere in the book, marginal annotations, language and archival context. If differences remain, preserve both readings and the uncertainty. Never use a vote of models as proof. Assign a skeptical reviewer to try to falsify the strongest proposed matches: identify namesakes, competing families, chronology conflicts, derivative copies and evidence that would distinguish them. Review each parent-child edge, not the reputation or number of records for the person. Retain this project's two meaningful corroborating details beyond the name and requirement for independent support where possible.

Read marginalia, backlinks, document reverse sides and distinct contemporaneous copies; copies can contain added facts, but their shared origin is not independent corroboration. Do not exclude a candidate solely on an unreliable date discrepancy without examining plausible explanations and conflicting identity details.

<a id="ref-research-integrity--coordinate-researchers-without-multiplying-archive-requests"></a>

## Coordinate researchers without multiplying archive requests

Partition by unresolved question and independent collection, not by opening multiple sessions against the same provider. Share a private baseline, search/page ledger and stable IDs. Before accessing a provider, coordinate a single researcher for that provider, honoring its terms, rate limits and official access methods. Other researchers can read already obtained, authorized local pages offline without additional site traffic. A lead reconciles evidence and approves changes; researchers do not independently merge or publish.

Use a common access-status ledger (provider, owner, scope, last request, permitted next step). On the **first** rejection, rate limit, access block or explicit site restriction, all researchers stop accessing that route and log the reason. No timed retry, different account/browser/address, hidden API or parallel session to evade a block. Resume only through an explicitly permitted route after the access problem is legitimately resolved. A permitted verification challenge can be attempted once only with user/site/tool permission; stricter provider rules take precedence. No access lock or delay is itself authorization.

<a id="ref-research-integrity--audit-an-existing-tree-and-prioritize-the-weakest-link"></a>

## Audit an existing tree and prioritize the weakest link

Use a private GEDCOM export or existing structured data. Trace parent edges from the focal person using stable identifiers; check missing parents, references, cycles, dates and citations. Flag approximate dates, different calendars and nonbiological relationships for human review, not automatic deletion. A matching source ID without page/event specificity is not proof, and even a shared act citation must be read. Rank by closeness to the focal person and number of downstream ancestral claims that depend on that edge. Fix the highest-impact unresolved relationship first. Record what was strengthened, weakened, excluded or still unknown. For GEDCOM, the optional local `scripts/audit_gedcom.py` makes a read-only triage report; it does not validate paternity or historical truth. For native JSON, use the existing bundle validator.

When considering a paid record, first state exactly which proposition the record may resolve, what it would likely contain, whether a free alternative exists, and how a negative result should be reported. Ask before spending or commissioning any search. For all final reports distinguish the newly supported claims, new leads, falsified assumptions, verified search coverage, blockers and the single highest-yield next source.

<a id="ref-research-integrity--optional-related-projects"></a>

## Optional related projects

Paper Trail credits these further method/tool projects; they are discovery leads, not verified archive collections or dependencies. Review their current documentation, license, privacy and service limits before adopting a method or installing anything:
- [genealogy-harness](https://github.com/grod220/genealogy-harness): independent verification workflows.
- [genealogy-toolkit](https://github.com/Tracery-Genealogy/genealogy-toolkit): search controls.
- [genealogy-research](https://github.com/sliday/genealogy-research): proof levels and handwriting workflows.
- [autoresearch-genealogy](https://github.com/mattprusak/autoresearch-genealogy): archive guides.
- [agentic-genealogy](https://github.com/kravtsovd/agentic-genealogy): research planning for the former USSR and paid-record decision criteria.
- [Found](https://github.com/0xBreadguy/found): family-site publication patterns. Independently review any public sharing before release.

No third-party scripts are required for the no-code workflow.


---

<a id="ref-resource-catalog"></a>

<a id="ref-resource-catalog--research-website-directory"></a>

# Research website directory

A practical directory based on the repositories, catalogs, indexes and source leads exercised during a multibranch Central/Eastern European Jewish family-history research project. These are general-purpose entry points, not a family's personal records. Some yielded original records, some indexes or historical context, and some were promising but inaccessible or returned no match. Do not imply that every site was exhaustively searched or that every listed result was validated. Availability, record rights, search scope, and fees change: verify the current service before use.

For targeted searches, see [collection links by research question](#ref-collection-links), including cemetery surveys, passenger lists, notarial books and refugee files.

For broader country-by-country coverage, including US federal/state archives, the Russian Empire, Europe, Canada, Latin America, Oceania and selected Asian and African sources, consult [international archival coverage](#ref-international-archives). For difficult searches and migration bridges, consult [advanced discovery](#ref-advanced-discovery).

For Jewish and other community newspapers, telephone/address directories, marriage-index scans, street-based census searches and union records, see the [newspapers and directories guide](#ref-newspapers-and-directories).

For Jewish-specific name patterns, gravestone interpretation, calendar and religious-marriage discrepancies, see [Jewish family-history research](#ref-jewish-genealogy).

<a id="ref-resource-catalog--1-holocaust-wartime-and-displaced-person-records"></a>

## 1. Holocaust, wartime and displaced-person records

| Website | What to search / how to use |
|---|---|
| [Yad Vashem Digital Collections](https://collections.yadvashem.org/en/names) / [documents](https://collections.yadvashem.org/en/documents) | Search victims, survivors, Pages of Testimony, identity-card lists, transport and work registers, original scans. Open the source collection underneath an index; identify the informant and date; also search by Page of Testimony submitter for other relatives. A status of "not stated" is not death. |
| [US Holocaust Memorial Museum name database](https://www.ushmm.org/remember/resources-holocaust-survivors-victims/database-of-holocaust-survivor-and-victim-names) and [collection search](https://collections.ushmm.org/) | Search exact and alternate given names, birth date/place, source lists, index record IDs, linked household members, occupation, ID card and file numbers. Card approval, scheduled appointment, issuance and physical pickup are distinct events. |
| [USHMM Search Names](https://www.ushmm.org/remember/resources-holocaust-survivors-victims/database-of-holocaust-survivor-and-victim-names/search-names) | Combine surname and place with variants, then compare results against exact spellings. Inspect every page within the reported scope. Record the person ID, source ID and original list title. A broad category such as “Victim” can appear on a survivor list. A name hit may concern a relative. Require separate evidence for death or kinship. |
| [USHMM Holocaust Encyclopedia](https://encyclopedia.ushmm.org/) | Historical timelines, contemporaneous persecution, records context and documented deception; not individual ancestry proof. |
| [Arolsen Archives search](https://collections.arolsen-archives.org/en/search/) / [research](https://arolsen-archives.org/en/archive/research/) / [inquiries](https://arolsen-archives.org/en/archive/inquiry/) | Camp, forced-labor, transport, displaced-person, postwar search inquiries, and original files; save exact object, document and person identifiers. |
| [JDC Names Index](https://names.archives.jdc.org/) / [JDC Archives](https://archives.jdc.org/) | Refugee cards, emigration, relief, displaced-person, tracing and correspondence. The source card or folder is more informative than the index; check terms before reproducing scans. |
| [JDC immigration to Eretz Yisrael research guide](https://archives.jdc.org/genealogical-resources-on-immigrants-to-eretz-yisrael/) | Describes indexed 1944–1949 JDC-assisted immigration lists and additional collection routes. Check the underlying list, dates, coverage and family details; not every immigrant received JDC assistance. |
| [Auschwitz-Birkenau Memorial victim database](https://victims.auschwitz.org/en/victims) | Camp and victim index; absence is not evidence of survival. Cross-check date, birthplace, number and source. |
| [Mauthausen Memorial Room of Names](https://raumdernamen.mauthausen-memorial.org/) | Camp death and memorial records; match more than a name, compare original registry or death list. |
| [YIVO archives](https://archives.yivo.org/) | Collection catalog, archival papers, images, Jewish community and wartime history. Verify item-level access. |
| [Holocaust Museum LA digital finding aids](https://lamoth.libraryhost.com/) | Contemporary documents including regulations and historical context. Search by document subject and collection; not a universal names index. |
| [Jewish Historical Institute](https://www.jhi.pl/en/collections/inventories) | Finding aids for Jewish councils, relief, postwar testimonies, personal records and correspondence. Search collection titles and download their attached PDF inventories; some include personal and geographic indexes not searched by the collection catalog. Record unit and former signature; locate original separately. |
| [Institute of National Remembrance (Poland)](https://ipn.gov.pl/) / [English](https://eng.ipn.gov.pl/) / [Straty.pl](https://straty.pl/) | Wartime studies, victim lists, archival references, investigations, historical legal/administrative context. Index and scholarship may point to distinct original archive files. |
| [IPN Indeks Represjonowanych](https://indeksrepresjonowanych.pl/) / [Eastern archive and internal index guidance](https://ofiary.ipn.gov.pl/ofi/ofiary-represji-sowieckich/6145%2COfiary-represji-sowieckich.html?poz=1) | Polish citizens affected by Soviet occupation, imprisonment, deportation or exile. Search name variants, patronymics, dates and former localities; capture the underlying archival signatures. The public index is a subset of a much larger internal research database, not a complete list of victims. A public no-hit does not establish absence. Consider an authorized archive inquiry or related Polish/Soviet records. |
| [Central Zionist Archives](https://www.zionistarchives.org.il/en/) / [Open Jerusalem archives directory](https://archives.openjerusalem.org/) | Immigration and missing-relatives tracing bureau records. Find collection codes and inquire if unindexed; distinguish an unsuccessful request from confirmed death. |
| [Magen David Adom](https://www.mdais.org/en) / [ICRC archives](https://www.icrc.org/en/archives) | Potential historical family-tracing channels; verify current archive procedure, scope and cost before a specifically authorized contact. |
| [ISPMN Romania](https://www.ispmn.gov.ro/) | Historical scholarship and published lists of wartime survivors and deportees from northern Transylvania; distinguish the underlying questionnaire from later publication. |
| [EHRI research portal](https://portal.ehri-project.eu/) | Archive and collection discovery for Holocaust research; search archival institutions and document groups, then consult the repository itself. |
| [USC Shoah Foundation Visual History Archive](https://sfi.usc.edu/vha/access) / [public testimonies](https://sfi.usc.edu/full-length-testimonies) | Survivor and witness testimonies; search public access or institutional holdings, cite interview ID, segment/time and speaker. Some recordings require account or institution access. |
| [Holocaust.cz victims](https://www.holocaust.cz/en/database-of-victims/) / [digitised documents](https://www.holocaust.cz/en/database-of-digitised-documents/) | Terezín and related persecution records, transport and death documents. Distinguish index from original and documented from falsely recorded cause/date. |
| [Mapping the Lives](https://mappingthelives.org/) | Nazi-era persecution and residence records including historical address search; check source group and exact identifiers. |
| [Bundesarchiv online memorial book guide](https://www.bundesarchiv.de/nachricht/ns-verfolgung-von-juedinnen-und-juden-erweiterte-funktionen-im-online-gedenkbuch/) | German Jewish persecution and memorial records; follow the archive's current online book and associated original sources. |
| [Stolpersteine](https://www.stolpersteine.eu/en/search) | Memorial stones and biographical research; also look for local municipal/community projects. A memorial is not an original civil record. |
| [Archivportal-D Wiedergutmachung person search guide](https://cms.archivportal-d.de/de/aktuelles/wiedergutmachung/suche-nach-personen-im-themenportal-wiedergutmachung) | German restitution/compensation file discovery, including claims after the war; locate responsible archive and original file, subject to access restrictions. An index listing is not permission to see the file. |
| [JewishGen Yizkor book database](https://www.jewishgen.org/yizkor/database.html) / [necrology](https://www.jewishgen.org/databases/Yizkor/) | Memorial books, towns and named members; compare actual book page and date with original records and informant. |

<a id="ref-resource-catalog--2-civil-records-historical-locality-census-and-archive-catalogs"></a>

## 2. Civil records, historical locality, census and archive catalogs

| Website | What to search / how to use |
|---|---|
| [FamilySearch Full-Text Search](https://www.familysearch.org/en/search/full-text) / [Historical Records](https://www.familysearch.org/en/search/) | Distinct transcript-based and indexed searches. Use names and keywords, DGS, locality and year filters; check the original and scope. See [FamilySearch discovery guide](#ref-familysearch) for access constraints and catalog/image routes. |
| [FamilySearch Catalog Learning Center](https://www.familysearch.org/en/help/helpcenter/familysearch-catalog-learning-center) / [Center finder](https://locations.familysearch.org/) | Locate film and item, identify viewing restrictions and legitimate on-site options when records cannot be viewed remotely. |
| [Polish national archives: Szukaj w Archiwach](https://www.szukajwarchiwach.gov.pl/) | Civil/religious registers, municipal records, identity cards, residence registrations, city files, maps, property records. Search Polish collection titles, historic place spelling, archival signature and scan number. |
| [National Archives in Kraków](https://ank.gov.pl/) / [Archiwalne Opowieści exhibits](https://archiwalneopowiesci.ank.gov.pl/) | Direct archive collection guides and digitized research exhibitions that often demonstrate what an original file contains. Comparative examples establish procedures, not facts about another person. |
| [JRI-Poland](https://jri-poland.org/) / [legacy interface](https://legacy.jri-poland.org/) | Jewish birth, marriage, death and census indexes by historic town; locate act, book and original. Check login and access requirements; use archival image locator where present. |
| [JewishGen](https://www.jewishgen.org/) / [KehilaLinks](https://kehilalinks.jewishgen.org/) / [discussion groups](https://groups.jewishgen.org/g/main) | Jewish regional indexes, Hungary/Slovakia/Poland databases, original local school and community lists, Yizkor books, genealogy inquiries and Holocaust data. Family trees and community reconstructions need corroboration. |
| [Gesher Galicia](https://www.geshergalicia.org/vital-records/) / [All Galicia Database](https://search.geshergalicia.org/) | Galicia vital records, town indexes, marriage banns and related historical collections. Check date coverage and archive references. |
| [Dan Hirschberg's Kraków genealogy collection (UCI)](https://www.ics.uci.edu/~dhirschb/genealogy/Krakow/) / [original scans](https://www.ics.uci.edu/~dhirschb/extra_html/) | Compiled Kraków Jewish family data and original civil-book scans. Read the exact act, amendment, column and page; don't treat compiled families as independently proven. |
| [GenBaza](https://genbaza.pl/) | Polish archival vital-record image collections, particularly when catalogs lack searchable individual data. Access varies. |
| [Romanian National Archives: Descoperă](https://descopera.arhivelenationale.ro/) | Romanian civil registers from former Hungarian jurisdictions; find archival book indexes then actual folio, page and act in multipart scans. A partial PDF is not a searched register. |
| [archival.name](https://archival.name/) / [Kraków/Podgórze censuses](https://archival.name/krakow/censuses/) / [Galicia directories](https://archival.name/galicia/directories/) | Historic registers, household censuses and address/trade directories across Central and Eastern Europe, including original archival scan locators. Verify automated transcriptions and coverage; do not merge by suggested relationships. |
| [HungarianRecords](https://hungarianrecords.com/) | Gazetteer and local register pointers for historical Hungary/modern Romania, Slovakia or Ukraine. Verify historical district rather than present border. |
| [Hungaricana](https://library.hungaricana.hu/) | Historic maps, censuses, archives and localities; useful where a historic town was divided by new borders. |
| [Slovakia Ministry of Interior / State Archives](https://www.minv.sk/) | State archive inventories, birth/marriage registers, national census holdings, archival access and current fee schedules. Obtain file/film reference before requesting an original. |
| [Bratislava State Archive inventories](https://www.minv.sk/?zoznam_AP1) and [reading room](https://www.minv.sk/?badatel-studium-1) | In the two-volume *Zbierka cirkevných matrík* (208–209), check the registration district, affiliated villages and denomination. Read across page breaks. Record separate inventory numbers and year spans for births, marriages and deaths. Compare the exact volume with the FamilySearch catalog and ask the archive about access where necessary. |
| [Slovak Family History Library register survey](https://iabsi.com/gen/public/fhl_cirkevena%20matrika_2007.htm#Jewish) | This 2007 survey lists dates first, then denomination, town and district. Verify the table row visually. The overall span can include gaps and several record types. An inventory number is distinct from a FamilySearch film or image group number. |
| [Hungarian WWII military loss database](https://iivh-katonahoseink.militaria.hu/kereses) | Compare birthplace, birth year and mother’s recorded birth name. Check cross-references to probable duplicate files before counting individuals. Distinguish capture and missing dates from deaths. |
| [Slovakiana census forms](https://www.slovakiana.sk/en/census-forms) / [National Cultural Centre access guidance](https://www.nocka.sk/scitanie-obyvatelstva-1930-online/) | The November 2022 announcement describes free access to unredacted 1930 sheets; 1939 and 1940 sheets were released in redacted form. Search historic locality, street, house number, spelling and neighboring households; inspect actual pages and both sides where available. A locality-only search is not a name-level search. For redacted sheets, record the box and sheet identifier and check current National Archive access and copy conditions before requesting anything. |
| [Slovak genealogy census guide (IABSI)](https://iabsi.com/gen/public/) | Historic county, town and FamilySearch film locators; use as finding aid rather than proof. |
| [Slovak Nation's Memory Institute (ÚPN)](https://www.upn.gov.sk/) | Wartime Jewish census and business-liquidation records, indexed by town and name. Match proprietor, spouse, trade, address and relatives before linking identities. |
| [Historical Hungarian and Slovak records via FamilySearch](https://www.familysearch.org/search/catalog) | Find census, civil/religious registers, original microfilms, indexing completeness and image-access restrictions. Check image groups and items, not just surname search. |
| [Polish heritage register](https://zabytek.pl/en/) | Historical buildings and places, photographs or catalog entries; supports location context, not proof of residence. |
| [Jagiellonian University: Jewish Kraków](https://shoahkrakow.uj.edu.pl/en/) | Historical research and digitized local material. If a search returns no matches and control searches also fail, mark incomplete or unverified coverage. |
| [Polish Government gazette archive](https://dziennikustaw.gov.pl/) | Trade and commercial registration announcements, name/partnership changes, historic legal notices, including court missing-person notices in regional publications. Check business partners, court reference and exact date. |
| [Polish Ministry of Finance: international property compensation lists](https://www.gov.pl/web/finanse/wykazy-nieruchomosci-odszkodowanych-na-podstawie-ukladow-indemnizacyjnych) | International claims after nationalization. Read appendix provenance, date, claim and decision numbers, and property references. A list derived from the same commission file is not independent evidence of ownership. Check responsible archives for original exhibits. |
| [Polish Geoportal: cadastral data (EGiB)](https://www.geoportal.gov.pl/pl/dane/ewidencja-gruntow-i-budynkow-egib/) | Current building and parcel identifiers, geometry and data coverage. Use as a locator for municipal historic numbering and land registers; not evidence of historical ownership or residence. |
| [Małopolska Genealogical Society](https://www.mtg-malopolska.org.pl/) | Genealogy and digitized historical telephone/address directories; match street, trade and date, not just family name. |
| [Zeydele town guides](https://zeydele.com/towns/) | Locality discovery and pointers; independently validate any historical or genealogical assertion. |

<a id="ref-resource-catalog--3-immigration-citizenship-and-united-states-records"></a>

## 3. Immigration, citizenship and United States records

| Website | What to search / how to use |
|---|---|
| [US National Archives (NARA)](https://www.archives.gov/research) / [catalog](https://catalog.archives.gov/) | Passenger manifests, alien registration forms, A-files, naturalization petitions, census, correspondence and microfilm. A petition index alone does not establish arrival, citizenship or the petition contents. |
| [NARA Alien Files (A-Files)](https://www.archives.gov/research/immigration/aliens) | Individual immigration case files created beginning in April 1944. The dated August 2025 holdings update covers some people born through 1925 at Kansas City and San Francisco, with substantial gaps (the older FAQ on the same page gives earlier birth-year limits). Search the catalog for the name, aliases and A-number; confirm the National Archives Identifier and holding office before requesting. An unsuccessful catalog search is not proof no file was created; the record may still be with USCIS. Recheck current custody, access and copy fees. Some files include redacted third-party information. |
| [NARA Alien Registration (AR-2) Forms](https://www.archives.gov/research/immigration/alien-registration-ar-2) | Separate registration series, August 1940–March 1944, including names used, birth and arrival details, occupation, address and registration number. Later A-Files may sometimes include the original form; search the AR-2 series when an A-File is absent. Self-reported arrival information is not a passenger manifest. Check the catalog and current request rules before committing to copy costs. |
| [1950 US census](https://1950census.archives.gov/search/) | Household names, ages, residence, birthplace and occupations; review original census sheet and surrounding households. |
| [USCIS Genealogy](https://www.uscis.gov/records/genealogy) / [FOIA](https://www.uscis.gov/foia) | Historical immigration and naturalization records; confirm custody, exact file number, fees and consent before a request. |
| [USCIS developer information](https://developer.uscis.gov/) | API and records-access documentation, not unrestricted personal-file retrieval. |
| [NARA Foreign Claims Settlement Commission (RG 299)](https://www.archives.gov/research/holocaust/finding-aid/civilian/rg-299.html) / [catalog](https://catalog.archives.gov/) | Property or financial compensation claims, affidavits, legal and citizenship evidence; search name indexes, claim and decision numbers and precise containers. Files may not be digitized. The existence of a claim is not proof of identity, ownership or an award. |
| [GovInfo](https://www.govinfo.gov/) | Historical Congressional Record, statutes and immigration relief/private legislation, full page scans and publication dates. Distinguish authorization to immigrate from actual arrival or admission. |
| [eCFR](https://www.ecfr.gov/) | Applicable regulations and access context; verify current requirements. Not an individual-record source. |
| [NYC Historical Vital Records](https://a860-historicalvitalrecords.nyc.gov/search) / [NYC Open Data](https://data.cityofnewyork.us/) | Original city vital-record search and public indexes where available. Verify borough/year, certificate numbers and name variations. |
| [German Genealogy Group indexes](https://www.germangenealogygroup.com/records-search/naturalizations.php) | New York area naturalization and other indices; use petition/certificate locator to retrieve the original. |
| [New York Death Index](https://newyorkdeathindex.com/) | Death-index entries, including name and date; cross-check cemetery, official vital record or obituary. |
| [Internet Archive](https://archive.org/) | Digital marriage-index scans, historical newspapers and books. Search by year, borough and surname range; inspect image pages, not only OCR. |
| [Ancestry](https://www.ancestry.com/) | Collection descriptions and indexes (including USHMM partner datasets); may require subscription. Do not pay or bypass restrictions without authorization. |

<a id="ref-resource-catalog--4-israel-cemeteries-burial-and-community-sources"></a>

## 4. Israel, cemeteries, burial and community sources

| Website | What to search / how to use |
|---|---|
| [Chabad Library, Sefer HaChassidim cards](https://chabadlibrary.org/chasidim/c.html) and [family booklet index](https://chabadlibrary.org/tshurot.pdf) | Select the first Hebrew letter of the surname. Read the original card’s printed field labels alongside the handwriting. Compare parents, birthplace, study history and household. An adjacent card may only share a surname. Keep addresses, signatures and living relatives private. A booklet title and Hebrew date can lead to correspondence and editorial notes. |
| [Haifa Chevra Kadisha](https://kdh.org.il/) | Burial and grave records, parent names, dates, sometimes immigration details. Verify same identity through exact dates and spouse/parents. |
| [Jerusalem cemetery search](https://kadishaj.com/search) | Burial information and grave locator; verify Hebrew name, father's name and date. |
| [Gravez](https://gravez.me/) | Israeli grave locator; check original image and cemetery record for Hebrew names and relationships. |
| [Viznitz cemetery](https://viznitzck.com/) / [Satmar cemetery](https://satmarck.com/) | Monsey-area cemetery and yahrzeit records, plot reference, Hebrew name and sometimes gravestone images. Verify correct cemetery and person. |
| [Jewish Community of Kraków cemeteries](https://gwzkrakow.pl/en/cemeteries/) | Official burial site context and cemetery contacts; obtain original grave/registration where available. |
| [National Library of Israel](https://www.nli.org.il/en) | Historical newspapers, Hebrew books, manuscripts, catalog entries, rabbinic bibliography and community histories; inspect editions and actual folios. |
| [Center for Jewish Art, Hebrew University](https://cja.huji.ac.il/) | Jewish art, manuscripts, memorial/printed-object catalog and iconography. Confirm edition, date and title; not lineage proof. |
| [Avotaynu](https://avotaynuonline.com/) | Jewish genealogy research methods and archive guides, including tracing collections. Secondary guidance, not a primary act. |
| [JewishGen Worldwide Burial Registry (JOWBR)](https://www.jewishgen.org/databases/cemetery/) / [Hebrew tombstone guide](https://www.jewishgen.org/InfoFiles/Tombstones.html) | Search historic Hebrew names, fathers' names, dates and cemetery/plot, then inspect original stone and burial record. |
| [BillionGraves](https://billiongraves.com/) | Headstone photos and transcriptions, where available GPS identification; verify inscriptions and avoid publishing precise private information. |
| [Find a Grave](https://www.findagrave.com/) | Contributor memorials, cemetery entries and photographs. The image/inscription and a contributor's inferred relationship have different evidentiary weight. |
| [Atlit clandestine immigration center (official site)](https://www.shimur.org/sites/atlit-detention-camp/?lang=en) / [Maapilim database](https://www.maapilim.org.il/) | Research center and database of clandestine immigrants, activists and volunteers; verify remote access, draft a lookup request for approval if not publicly searchable. |
| [IGRA All Israel Database](https://genealogy.org.il/AID/) / [collection directory](https://genealogy.org.il/list-of-databases-with-descriptions/) | Israeli and Mandatory Palestine immigration, marriage, missing-relatives and other named-person indexes; free registration required for search, and some images require paid membership. Verify collection-specific access and original repository. |
| [JewishGen KehilaLinks](https://kehilalinks.jewishgen.org/) | Search by town and landsmanshaft/n (hometown societies): burial societies, community records, migration associations, membership and memorial publications. |

<a id="ref-resource-catalog--5-historical-books-local-press-secondary-leads-and-discovery"></a>

## 5. Historical books, local press, secondary leads and discovery

| Website | What to search / how to use |
|---|---|
| [Jagiellonian Digital Library](https://jbc.bj.uj.edu.pl/) | Digitized Polish newspapers, books and directories; exact page and text box, independently confirm similar names. |
| [Deutsche Biographie](https://www.deutsche-biographie.de/) | Biographical authority and scholarly references; record conflicting dates from different references instead of silently choosing one. |
| [Meorei Galicia](https://meoreigalicia.com/) | Rabbinic/Hasidic biographical collection; verify links between generations via original genealogical sources. |
| [HebrewBooks](https://hebrewbooks.org/) | Historical Hebrew edition scans, memorial pages and rabbinic books; verify edition/year, page and Hebrew naming patterns. |
| [Geneanet](https://www.geneanet.org/) / [AncientFaces](https://www.ancientfaces.com/) | Community trees and memorial profiles: treat as hints; seek original acts. |
| [BoroPark24](https://www.boropark24.com/) / [VINnews](https://vinnews.com/) / [Monsey Luach](https://monseyluach.com/) / [Community Connections](https://issue.thecommunityconnections.com/) | Local obituaries, burial/yahrzeit notices, community interviews and history. Verify family relationship and identity; family reports may be firsthand but dates can vary. |
| [ShulCloud](https://www.shulcloud.com/) | Individual synagogue publications and newsletters (when public). Use actual synagogue/publication as source, not the hosting service alone. |
| [Bidspirit](https://il.bidspirit.com/) / [Winners Auctions](https://winners-auctions.com/) / [Genazym](https://www.genazym.com/) | Historical book, manuscript, letter and signed-responsum images/catalogs. Use to locate primary artifacts; independently verify provenance, attribution, edition and rights. No purchase needed for basic research. |
| [Academia.edu](https://www.academia.edu/) / [Scribd](https://www.scribd.com/) | Secondary publications and hosted copies; seek the publisher's version or original edition and honor access conditions. |
| [PagePlace](https://www.pageplace.de/) / [Flipdocs](https://www.flipdocs.com/) | Publisher preview or digitized publication delivery, not authoritative names indexes; identify actual book, article, edition, page and copyright/reproduction terms. |
| [Jewish community news and blogs](https://bshch.blogspot.com/) | Unverified community notices are leads, not authoritative records. Verify attribution, identity, dates and original records before use. |
| [Geni](https://www.geni.com/) / [MyHeritage](https://www.myheritage.com/) | Contributor family trees are clues; historical-record collections may include primary source images and indexes. Distinguish them, verify originals and do not assume subscription access. |
| [GEDBAS](https://genealogienetz.de/gedbas/suche) | German genealogical database and contributed pedigrees; inspect the stated sources rather than infer relationships. |

Some original scan URLs use document delivery hosts (e.g. Yad Vashem assets, JDC names assets, public AWS/Flipdocs and ShulCloud file hosting). They are not independent sources. Do not publish temporary signed URLs, full personal record URLs, private inbox links, original files with unclear rights or access tokens. Prefer a stable repository catalog entry and exact public locator.

<a id="ref-resource-catalog--practical-search-sequence"></a>

## Practical search sequence

1. Start with a known original record and its exact locator. Build a candidate identity profile without assuming a name variant is a deliberate change.
2. Locate the historical jurisdiction and both pre/postwar administrative systems. Use public indexes and neighboring registers.
3. Search family members, maiden names, alternate transliterations, religious names, exact dates of birth, old addresses, school/work records and stable file numbers.
4. Check original scans (including handwritten signatures or receipt slips) and independent record-creation processes.
5. Search later migration, naturalization, burial, refugee/emigration and postwar tracing records. A missing person is not automatically deceased.
6. If a catalog entry is inaccessible, retain the precise reference and a search ledger. An empty/timeout/restricted result is not a negative finding. Use a free, authorized request only after appropriate confirmation.
7. Revisit periodically for new records, aliases and tools. Update this directory with a useful verified resource, its actual coverage and access limits, not a list of speculative URLs.

Public family research does not require publishing family data to this repository. Keep evidence and contribution queue private by default; share historical facts and original previews only with permission appropriate to the intended audience.
