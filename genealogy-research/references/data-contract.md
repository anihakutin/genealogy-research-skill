# Portable genealogy evidence bundle (v1)

Use this model for new research exchanges, or map to the existing project's equivalent fields. It deliberately separates evidence, assertions, identities, relationships, events and reviews. The validator tests structural and visibility invariants, not historical truth. Every ID is a stable workspace-local opaque string. A name is never an identifier.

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

## Example and validation

The synthetic fixture in repository `tests/fictional_bundle.json` demonstrates different name forms, uncertain event, and a rejected match. No real family data. Run:
```sh
python genealogy-research/scripts/validate_bundle.py tests/fictional_bundle.json
python -m unittest discover -s tests
```
Validation catches duplicates, missing references, impossible or malformed date bounds, reviewed claim with no supporting evidence, source cycles, established parent cycles, approved contradictory identity decisions and unsafe public object references. It cannot verify provenance or whether a person actually lived or died. A valid bundle is a candidate for human review, not proof of accuracy or permission to publish.
