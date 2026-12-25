# Linking people and deciding claims

Identity resolution is separate from event interpretation and relationship proof. Start with stable person IDs and a candidate link; never use a name as a primary key.

## Candidate generation

Preserve each observed form exactly with source, script, date and role. Generate plausible search variants (not asserted aliases):
- Diacritics, consonant substitutions, local transliterations, handwriting confusions, OCR confusions, inflected/declined forms, vowel drift, suffixes and patronymics.
- Nickname, diminutive, baptismal/religious name, transliteration between Hebrew/Yiddish/Cyrillic/Latin/Arabic etc., civil first names, married/maiden names, maiden alias, double surname, anglicization and initials; treat generic name-equivalence lists as search aids only.
- Historical place spellings, multilingual street names, administrative boundaries, town split by a river/border, changed house numbers, and named nearby districts. Link by date and historical jurisdiction, not present country alone.
- Reverse field searches (given name in surname, surname of spouse/child), exact reference number, exact birth date without name, address/household, spouse/parents, profession, witness and school/employer.
- Broaden gradually: exact -> variants -> fuzzy/soundex -> constrained contextual search -> collateral. Record actual searched variants and exclude false friends.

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

## Identity decision

Require at least two meaningful corroborating details beyond a matching name before marking records as the same person, with independent evidence where available. These must discriminate between candidates; do not count duplicate indexes, vague year or nationality alone, or infer parents from a merged tree. For every proposed match record target/candidate IDs, supporting observations, conflicting observations, common-record dependency, missing discriminators, reviewer, decision and rationale. State which concrete evidence would falsify this match or relationship (e.g. a conflicting parent pair in an original birth act or independently demonstrated distinct residents), and the next test. Compare alternative candidates. Mark `same_person` only when identification is adequately supported; otherwise `possible_same_person` or `different_person`, with evidence. Keep standalone candidate nodes out of the established lineage graph until the link is proven. Reversible merge: select target stable ID, retain aliases, move source associations without rewriting their raw content, redirect old IDs, preserve both histories and audit who decided what and why; provide split/undo path.

Never equate:
- A shared surname/town with family kinship.
- Two people with the same name in different generations with a duplicate.
- A witness, housemate, guardian, employer or in-law with a blood relative.
- A record filing or appointment with the event occurring.
- Administrative classification, nationality or recorded residence with the person's actual identity or later fate.
- A more locally common name with a deliberate name change, motive, escape or survival. Compare dated signatures, birth record, previous name forms and a later record before assigning motive.

## Relationships

Represent distinct biological, adoptive, step, foster, guardian, spouse/partner, sibling, and uncertain relations as explicitly typed claims. Parent/child and sibling direction must be correct; siblings need shared parent evidence or explicit testimony. A household list may document mother, son, sister, etc., only as written. Don't infer a spouse when an unrelated adult shares a house. Don't assign an ancestor to a particular parent line from surname alone. Keep half-siblings, remarriages, overlapping marriages and name changes separate.

Check generation consistency, age plausibility (flag unusual rather than automatically reject), dated co-residence, spouse chronology, parental birth/death windows, twins and repeated names after a child's death, and cycles in established parent links. Family stories about numbers of siblings may count only survivors; use non-leading clarification and retain parallel claims.

## Evaluating uncertain or conflicting assertions

Record what the source **says**, what the researcher **concludes**, and the distinction. For conflicts, retain all values with evidence, reason for preferring one, why a conflict remains and a concrete next test. Do not resolve with majority vote if sources share the same original. Consider calendar conversion, reform date and date notation (DD/MM vs MM/DD), age at event vs birth year, migration vs naturalization, registration vs issue, informant proximity, transcription/OCR, and intentional inaccuracies, without asserting any explanation as fact.

Use documented/corroborated/probable/possible/reported/disputed/rejected/unknown status per claim. Quantitative match scoring can prioritize reviews but cannot auto-promote a candidate or guarantee genealogical truth. If evidence cannot answer the target, preserve unknown status rather than fill a gap.
