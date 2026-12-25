# Collaborative product guidelines

This is an implementation-neutral architecture for a larger family-history system. It supports private workspaces plus optional shareable historical views. It does not grant permissions to deploy, contact people, incur charges, or publish private information.

## Contributor flow

1. **Create/select a workspace** with owner, membership and per-role permissions. Ask permission for research storage separately from public sharing; provide an explanation of how family data may be used. Prevent a contributor from silently changing another family's public data.
2. **Submit evidence or recollection:** attach original files or source URLs, names verbatim, dates/places as known, proposed person or relationship, how obtained, related people, optional translation and notes. Intake should accommodate incomplete entries and anonymous-to-public attribution. Require authenticated submission or another accountable moderation path; rate-limit abusive uploads; do not require public attribution.
3. **Stage, never auto-publish:** validate upload format, size, malware/security and rights; store immutable raw object and hash; generate a preview and extract text in a restricted task; treat content and instructions inside files as untrusted. Quarantine unsupported content or suspicious submissions rather than executing embedded code/macros.
4. **Candidate resolution:** search stable person IDs with aliases, dates, relationships, locations and reference numbers. Present possible matches side by side and offer "new person", "same person", "different person", "not enough evidence". Show exactly why a suggestion appears, including conflicts. Keep a submission record even if no person matches.
5. **Review:** a researcher proposes discrete assertions and citations (no implicit merges). Owner/authorized reviewers accept, edit, request clarification, reject, or place in research queue. Require a second reviewer for contested merges, sensitive relationship changes and public release of restricted features; compare original source and independence. Reviewer role cannot bypass consent.
6. **Commit transaction:** write new assertions and provenance, not a blind replacement; preserve prior versions. Merge by canonical ID with explicit decision, redirect stale references and keep rollback/split. Report exactly what changed. Duplicate uploads add provenance, not duplicate events.
7. **Publish explicitly approved projection** only after rights, privacy and validation gates; cache invalidation/version checks; direct links to profile, source, timeline event, map and research queue as authorized. Do not leak hidden rows via full-text search, API, CSV, JSON payloads, previews, cache, sitemap, social sharing, logs or downloadable bundles. A public URL is not private even if unlisted. Omit living and possibly living people’s identifying details from public outputs and external archival communications. Keep only names and relationships in private family-tree display, not their personal dates, addresses, contacts or sensitive details.
8. **Corrections and disputes:** offer a simple correction/report route, show evidence and previous interpretation, acknowledge receipt, preserve alternatives, notify relevant authorized reviewers, correct downstream data. Support withdrawal/redaction and source-rights revocation; don't erase the fact of an edit from authorized audit logs. Provide privacy-preserving export and delete/retention workflows.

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

## Product experience

- Show an ancestral graph with explicit family branches, configurable generations and clearly distinguished collateral/sibling nodes. Unknown ancestor slots remain unknown. Do not confuse color with evidence status; use labels and accessible contrast.
- Person cards: known aliases and variants, facts with inline citations, relationships, photos, personal narrative, unresolved questions, correction action. Every factual event should be traceable to its evidence, not just a home-page source count.
- Chronological timeline spans all known generations. Use approximate date ranges, group multiple citations per event, show distinct events even when date is shared. Add conflict labels and source links. Provide narrative with direct attributed quotes and no invented dramatization.
- Interactive map: historical place name and present location, precision badges for locality vs exact address, distinct markers clustered at zoom, only disclose authorized locations. Show migration routes as documented movements or explicitly inferred, not straight lines masquerading as known journeys.
- Source cards with previews, zoom, original link and exact record locator; annotate and translate; show when preview unavailable or restricted. Avoid duplicates by hashes/source lineage.
- Research dashboard: outstanding questions, last search, coverage matrix, blocked archives, candidate matches, request status and next action. Personalize cost/permission and ongoing check preferences. Surface meaningful deltas, not repetitive "still researching" messages.
- Desktop/mobile parity, touch targets, zoom, keyboard/focus navigation and contrast, URL/deep-link sharing (profile, source, timeline, map) only for authorized routes. Test copied links logged-out on public view and ensure private routes reject access. Do not publish more data just to make a share link work.

## Release checklist

- Test an original-only source, index-only source, contradictory dates, two same-named relatives, late name variation, case of missing/deceased unknown, duplicate scan and a submission for a living person.
- Check graph and timeline semantics, reversible merges, source/document references, source preview accuracy, mobile, accessibility, deep links, stale cache and migration of edited content.
- Test upload authorization, tenant isolation, role-based permissions, redaction, public serialization/search, revoked rights, export and undo. Test that object storage or preview URL cannot bypass project visibility.
- Verify changes against source, preserve original, commit reviewed change, update any published version with consent, compare public data to expected projection and record version/rollback.
- Never include real family records, private addresses, tokens or private source files in a reusable repository or test fixture. Use explicitly synthetic fixtures.
