# Advanced discovery when a direct search stalls

Read with [identity resolution](identity-resolution.md), [research coverage](research-coverage.md), and [international archives](international-archives.md). Apply only relevant steps, retaining a log of actual coverage. Inspiration and additional technical paths: [Genealogy Agent Skills by Jacob Cuthbertson (ItIsCuthNotCup)](https://github.com/ItIsCuthNotCup/genealogy-agent-skills), especially its US census/vital, Italy, Ulster, surname and open-archive modules. This guide independently describes and adapts useful research strategies; it does not bundle or execute that project's code. Its optional tools are external, independently maintained and subject to the upstream license and service terms.

## Reconstruct a spelling history, not a single preferred spelling

Start with spellings actually recorded, including literal handwriting, signed names, clerk spellings, maiden names, married names, aliases, religious names and search-index errors. Generate bounded candidates by era, language, likely transcription error and record creator. For example, diacritics lost in English, phonetic matching, joined patronymic particles, transliteration from Cyrillic or Hebrew, regional spelling and OCR confusions. Preserve the evidence spelling unchanged; attach each generated variant as a query hypothesis. Search surname and locality separately where the interface supports it. Search a rare spouse or sibling without the target surname when needed.

Do not assert an intentional name change just because two names differ. For immigration, compare original departure/arrival documents, later naturalization or name-change records, and the [NARA explanation of immigration name changes](https://narations.blogs.archives.gov/2009/12/18/family-history-friday-the-real-scoop-about-name-changes-in-immigration-records/); a common story about Ellis Island is not evidence of what occurred to a specific person. Surname etymology and regional clustering guide searches but cannot prove an ancestor. Prefer names written by the person where authenticity and context are clear; a signature still does not establish a motive.

## Use records in a destination country to identify origins

1. Assemble a household and migration timeline from manifests, censuses, marriage certificates, death certificates, passports, naturalization files, draft registration and directories. Identify the immigrant's siblings, spouse, witnesses and contacts in the arrival country and the old home.
2. Compare documents for surviving siblings and married sisters, including later records whose informants knew their origins. A single sibling's original marriage application may give a parent's maiden name or specific village absent from the direct ancestor's death certificate. Keep the informant and event date attached to each clue. A later document may be wrong.
3. Use that location to search the correct historical overseas jurisdiction and contemporaneous records. Compare full birth date, parents, place and independently supported relationships. A census birth country often refers to a changing border, not a village; the 1950 US schedules do not supply an exact ancestral village for everyone.
4. Verify the bridge ancestor by ancestor. Do not extend a sibling's parents to someone with disputed sibling or half-sibling status. If the alleged emigrant sibling is unverified, treat this as a parallel hypothesis.

Additional US paths: [NARA 1950 Census](https://1950census.archives.gov/search/) and [developer dataset](https://www.archives.gov/developer/1950-census) for original enumeration sheets; [SSA deceased-person SS-5 guidance](https://www.ssa.gov/faqs/en/questions/KA-02585.html) for requests where authorized, subject to redactions and fees; [NARA manifest annotation guide](https://www.archives.gov/research/immigration/passenger-manifest-annotations) for later file references. Use exact district, page, line, file number, certificate number and date. Do not equate a petition, draft registration or manifest annotation with an event whose completion requires a later record.

## Replace a missing record class

| Blocked route | Try instead |
|---|---|
| Birth register missing or inaccessible | Marriage attachments/banns; sibling's birth or marriage, religious duplicate, household list, conscription, passport, or naturalization. |
| Southern Italian civil register or historic town has no online match | Regional state archive military levy/roll inventories (Salerno, Cosenza, Messina), historic parent comune before a municipal division, Catholic parish copies, male siblings' records. Read the register fields and cite original; male-only cohorts cannot represent the entire population. |
| Irish pre-registration/census or probate gap | PRONI wills and valuation revisions, Tithe Applotment, Griffith's Valuation, parish or estate records and precise townland. In Scotland use testament and parish holdings; a shared Ulster/Scottish surname is context, not a proven migration or parent. |
| Original surname not indexed | Use exact dates, addresses, occupation/employer, spouse, witnesses, household neighbors, enumeration district, original alphabetic register and textual searches in local books. |
| Death not documented | Cemetery interment and lot registers; funeral notices, probate/guardianship and succession, hospital or institutional files, later family reports, migration and missing-person records. A plot owner/occupant may not be related. |
| Alleged prominent/royal ancestor | Require every parent-child bridge; locate actual primary deeds, court papers or correspondence before attaching notable biographies. A title or a similar name in a published pedigree is not proof. |

## Efficient document search

For a long scanned alphabetical index, establish the actual sort key and alphabet boundaries first. Where ordering is consistent, manually inspect middle pages and narrow the page range; use OCR only as assistance. Some registers restart by year, sex, district, maiden surname or spelling group; in that case subdivide or scan each relevant range rather than perform a single binary search. Examine neighboring pages around an apparent hit or insertion point, verify the handwriting, record pages inspected and distinguish partial coverage from no match. Do not promise a deterministic search time or completeness based on OCR alone.

Search inside digitized books and city directories when a provider supports full-text OCR; metadata search alone will miss names inside pages. Try a rare name with a place, business, spouse, or known address; search business name and street address independently. Cite the page and edition after viewing the scan. An OCR snippet is only a lead. In an unindexed household census, narrow using enumeration district maps, street directories, employer or nearby relatives rather than the full population.

Check the providers' current public APIs and documented usage before programmatic access. For example, [Open Archives API](https://www.openarchieven.nl/api/docs/?lang=en) documents structured search, and [NARA catalog API](https://www.archives.gov/research/catalog/help/api) has its own access requirements. The linked external repository provides optional specialists and CLIs; review their implementation, permissions, network behavior and license before separate authorized use. Do not assume any endpoint remains stable or that bulk downloading is permitted. Respect rate limits, back off when throttled and use approved UI or catalog alternatives when blocked.

## Family-and-community reconstruction

When exact matches fail, compare historical witnesses, sponsors, neighbors, boarders, estate transactions and shared burial lots. Rare middle names and correlated moves may suggest a family connection; test alternatives against original records. Keep association as its own relationship type or research note until direct kinship is supported. No genetic-data collection, upload or living-person contact without appropriate consent. Do not force a connection just because a historical neighborhood, clan or community was small.

The existing individual-assertion evidence statuses are the authority in this skill; do not replace them with external letter grades or combine review by counting agents. A research plan can narrow the next archive without turning any hypothesis into a family-tree fact.
