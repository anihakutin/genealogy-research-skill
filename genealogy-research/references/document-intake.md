# Evidence intake and document handling

## Minimal intake

Ask the contributor for **what they have**, not a completed pedigree. For living or possibly living relatives, ask only for name and relationship; do not solicit personal details, disclose them in archival letters, or include them in public output. Accept a name, photographed note, scanned document, family account, link, photo album, cemetery inscription or oral-history audio/transcript. Ask the submission owner what relationship, person, source, or event it may concern; approximate era and location; how they acquired it; whether they consent to private research storage and separately public display. Optional alternate names, known relatives, language, places of residence, occupation, migration and burial details are powerful disambiguators. Unknown is valid; never require people to guess.

Store the original submission untouched, with submitter scope/owner, receipt date, attribution, rights and consent, original filename, MIME type, SHA-256, byte size, and acquisition URL/date when external. Uploads can contain private or restricted information; do not assume that an upload permits external disclosure or publication. Preserve multiple pages, back sides, envelopes, attached notes, stamps, seals and marginalia. Connect them into one document logically; keep page identifiers and sequence.

## Source record

Capture:
- Creator/informant; issuing institution, source type and purpose (identity card, school record, residence register, civil birth, immigration form, testimony, notice, burial inscription).
- Repository, collection/fonds, series, archival signature, record/act/registration number, roll, file, folio, page (printed and PDF if different), frame, row/column, item/person IDs, original URL and retrieval date.
- Date as recorded, event date if available, date type and precision, place name as written plus resolved locality ID.
- Language/script, condition, transcription author, transcript fidelity, ambiguity markers and translation.
- Source lineage: original, official certified copy, image of an original, transcription, index, derivative tree, abstract, secondary history, or family recollection. Link copies to their underlying source process.
- Rights metadata: public-domain or permission evidence, attribution requirements, link-only, restricted, or unknown. No assumption based on the age of the event.

## Reading difficult records

1. Verify the page/card and whether there are other pages. Read nearby table headings, abbreviations and continuation pages. Crop for inspection without altering the original. Rotate for legibility if needed; preserve original and label edited working copy.
2. Transcribe **literally**, including diacritics, original dates, scripts, overwritten/crossed-out text, stamps, blank fields and uncertain letters. Use brackets for uncertain readings, e.g. `[W?lber]`; distinguish true blank from illegible/missing. Record line/page. Do not silently correct or make up words from an expected family story.
3. Translate separately; retain specific administrative terms and explain their historical meaning. Have a second reader check ambiguous names/date or a material claim without supplying your inferred reading where feasible; see the [independent transcription workflow](research-integrity.md). Prefer a native-language reference for obscure terms.
4. Extract individual assertions. Separate printed boilerplate, handwritten variable content, administrative stamps, application approvals, scheduled dates, and later annotations. A crossed-out notice is not proof of its cancellation unless the administrative meaning is established. A blank reporting date is not a receipt.
5. Compare extracted details to known records: signatures, exact dates, household members, witness addresses, occupation, document numbers. Use original spelling in evidence and normalized text for lookup. Do not make face identification definitive from visual similarity alone.
6. Save the verified original privately where authorized, and cite public index facts appropriately. A catalog listing of a 100-page collection is not inspection of all pages. If a scan cannot be retrieved, say why and store precise request details.

## Follow marginal annotations to later records

Read the full margins of civil and religious registers even when the indexed event is already known. A later note may point to a marriage, death, adoption, legal name change, correction, or judicial declaration in a different locality or record series. Transcribe the note separately from the original entry, preserving its position, author/authority if stated, reference number, and uncertain words. Distinguish the event date, original registration date, later decision/transcription date, and date the note was added; do not assume these coincide. Use the referenced act or judgment to test the claim. A recorded or judicially declared death may not establish the actual date, place or circumstances of death. The note and the act it summarizes may derive from the same underlying authority.

Check the historical rules for the jurisdiction: annotations were introduced at different times, and older scans may predate later additions. The [Archives de Paris civil-register guide](https://archives.paris.fr/archives-numerisees/etat-civil-de-paris/etat-civil-a-partir-de-1860/actes-detat-civil) distinguishes act dates from event dates; its [illustrated research guide, printed pp. 27–31](https://archives.paris.fr/image/302956/12147678?crop=centre&download=1&force-inline=&format=pdf&region=full&size=%21800%2C800#page=27) explains marginal references and specifically warns that notes added after digitization may be absent online. A blank margin is not proof no later event occurred. If the annotation is missing or cropped, look for the later record independently or ask about an authorized complete copy; do not infer that an older online image is current.

## Source and media duplication

Compute exact hashes of local files where supported. Group identical bytes or clearly identical scans under a canonical artifact ID without discarding alternate URLs/accessions, provenance, captions, or user-uploaded originals. Near-identical crops/quality variants need human review; don't treat them as independent evidence. Distinct pages or documents with same date, surname, serial references or visual layout are not duplicates. Use parent document/page relationships where appropriate. Group source cards by underlying record; cite independent sources in the same event rather than duplicating the event.

Generate public thumbnails from authorized materials only. Redact on derivatives, never originals. A preview should display document type, date, repository, and whether it is an original, screenshot of index, or illustration. If no lawful preview is available, use a neutral text card and original link. Do not recreate archival documents with generated imagery or give generated portraits the appearance of originals.
