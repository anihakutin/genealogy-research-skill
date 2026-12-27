# Family Folio design blueprint

**Live inspiration:** [Family Folio](https://family-folio-83e74.heshiebee.chatgpt.site). The owner has made the example publicly accessible. The reusable demo and screenshots in this repository use deliberately fictional family data and illustrative document placeholders; never copy the live family's records, photographs, or personal details into a new project.

## Copy-and-paste prompt (no coding required)

After you have researched and reviewed your family records with the genealogy-research skill, attach or point ChatGPT/Codex to this design blueprint and say:

> Build a mobile-first family-history web app inspired by the Family Folio example at https://family-folio-83e74.heshiebee.chatgpt.site and the accompanying design screenshots. Use my own reviewed genealogy data and only my authorized documents. Reproduce the fan-chart layout with sibling wedges in a separate color, one full-screen map with a playable year slider and collapsible records, a searchable archive with date sorting, place and type filters and local copies of authorized clippings, chronological narrative, and an unresolved research view. Give every person, source, event, and view a stable shareable URL. Make it accessible and work equally well on mobile and desktop. Do not copy the example family's data or treat research hypotheses as facts. Use the design tokens and page specifications in this folder. Keep the site private until I explicitly choose what to share. Test it on desktop and mobile and give me a link.

The research skill is the evidence discipline; this blueprint is the presentation system. The two should work independently. A static prototype can use browser-local data for a single editor. A real collaborative product requires authenticated workspaces, private originals, review queues and an explicit public projection.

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

Named values are in [tokens.json](tokens.json).

## Page schema

### 1. Family Tree (default)

- Default to a **radial fan** above the selected root. Ancestors extend outward by generation in a 210° fan (about -1.84 to +1.84 radians from vertical). Inner radius 53 chart units, ring pitch 85, annulus width 84; recalculate responsive fit based on canvas size. Support 2–6 generations and alternate tree view. Use SVG with clickable, focusable wedges.
- The selected person's parents fill the left and right first-ring sectors; a branch inherits its grandparents' palette. For each ancestor's allotted wedge, split that sector into the direct ancestor plus documented siblings on the same ring; amber siblings are explicitly labeled. Parents of the direct ancestor retain the full ancestral parent span. Do not mistake a sibling for another ancestor or overwrite a direct parent route. Half-siblings only share a documented parent; denote that distinction. Include children below root in a selected focus if they are authorized for viewing.
- Keep unknown slots blank or labeled unknown, not placeholder invented people. Don't attach candidate nodes as proven relatives. If two profiles might be the same person, show a clear question mark and alternative source links, not an automatic merge.
- Legend: direct line, siblings, possible overlap. Pan with mouse/touch, keyboard arrows, zoom/pinch and reset. Controls to change root, depth, chart/tree; no duplicate colored sidebar cards. A selected wedge opens a profile sheet with name, aliases, date/place precision, relationships, evidence, photo and notes.

### 2. Person detail and source detail

- Right-side overlay on wide screens, full-height sheet on mobile. Top actions: copy link, close. Display monogram or specifically authorized portrait; full name with historical aliases, vital facts and source-specific uncertainty.
- Tabs: overview, sources, relations. Source cards show an actual authorized image preview or clearly labeled index preview; fallback to a text card with exact catalog/collection/folio/page. Separate original record from later interpretation and family recollection. Clicking an image opens a dark full-screen pan/zoom viewer; provide original link and exact source locator. Each unique preview is displayed once.
- Never fabricate a photo or scanned historical document. The design demo uses visibly labeled synthetic placeholders instead of false archival material.

### 3. Map & timeline

Use one full-screen view. The [desktop example](screenshots/timeline.jpg) and [mobile example](screenshots/map-mobile.jpg) show the same fictional year. Keep the active year when selecting a place, and provide a way back to all its events.

- Give the place and region menus their own grid. Keep the pin at 18px and each menu 44px tall. Allow both columns to shrink. Keep the records panel 12px below the picker on desktop. On phones, dock it above the timeline with a 10px gap. Scroll only the contents of long records and let readers collapse the panel.
- Set one slider stop per recorded year, plus an overview. Align labels to their actual stops and count records at each stop. Offer a year menu, previous, play, pause and next controls. Pause on manual navigation. Provide a chronological list for keyboard use and dates that lack coordinates.
- Mark a route only when the sources link the stops. Distinguish approximate journeys from documented locations. A reported historical spelling can be recorded while its modern location remains unresolved.
- Keep tap targets clear of system safe areas. The demo uses a single 86px bar on desktop, a 122px two-row control on phones and a compact 72px landscape bar.

#### All events

- One canonical event per row, not a row per source. Group rows by era and date, show actual date once if several distinct events occur on that day. Do not merge an appointment, approval, issue or actual event just because dates match.
- Wide screens use a 120px right-aligned date column, left-aligned serif event headings and a fine vertical rule in the content column. Narrow screens use roughly 68px for date and the remainder for content. Max width 800px, no fixed row heights. Inline person and source links plus a labeled dated preview where authorized.
- Era navigation anchors; start at earliest reliably supported generation. Distinguish approximate years, conflicting dates, planned vs occurred actions, and unresolved fate.

### 4. Artifacts / Sources

- Responsive document gallery and source-tab views. Desktop grid auto-fill minimum 185–210px, phone two columns when readable; allow a single column for very narrow devices.
- Thumbnails are document-first, not decorative cards. Label title, date, provenance, image type (original, index, translation), permissions and source note. Preview size around 180px high desktop, 125px phone, object-fit: contain; never crop away important text. Exact-duplicate hashes alias one gallery entity, preserve multiple citations.

- Search people, titles, places and text. Combine date ordering with place and record-type filters. Provide a useful empty state. For each newspaper item, store the permitted clipping with its issue date, page and column. Check each linked file offline. Identify index-only references explicitly when copies are unavailable.

### 5. Place selection within the map

- The standalone demo embeds [Natural Earth](https://www.naturalearthdata.com/) public-domain geography. Show modern boundaries and identify the geographic precision of each marker. Users can pan, zoom, fit a region, or choose a place from the menu when markers are dense. Keep historical spellings, modern names and the jurisdiction at the date of the event separate.
- Display documented points; do not invent actual travel routes. Exact private residential locations of living people are excluded from public view. A city-center coordinate should not be described as the person's home.

### 6. Summary / story

- Chronological, factual recount with generous editorial space; no invented thoughts/dialogue. Include historically sourced context and explicitly labeled reasoned inference. Direct quotes only when sourced and permitted. Person names and references are clickable. Inline galleries pair relevant photographs/documents and leave source chips directly beneath the narrative paragraph.
- Desktop headline in large serif, narrative about 684px wide, small letter-spaced ochre era captions, thin section separators. Phone narrative about 18px, images remain in controlled two columns or stack when required.

### 7. Research

- Research dashboard is not an alternate family tree. Show open questions, candidate identities, source gap, coverage ledger, recent checks and next steps. Distinguish no match, access blocked, not searched, partially searched and verified candidate. Preserve provenance and status; don't simply list speculative names as descendants.

## State and URL routing

Canonical public view URLs support query params and normal reload/back-forward behavior. Suggested routes:

- `?view=tree&root=p1&style=fan&levels=4`
- `?view=map&year=1913`
- `?view=artifacts&tab=sources&source=s1`, `?view=artifacts&tab=gallery&document=d1`
- `?view=map&year=1913&place=London`
- `?view=summary`, `?view=research`
- `?view=tree&person=p1&profileTab=sources`

Only use stable opaque IDs, not names as keys. A share link must not grant access to a private object. Support keyboard-operated navigation and visible hover/focus contrast. Respect browser back/forward. Deep links resolve after refresh and reject unknown or unauthorized IDs gracefully. In a static single-user app, version migrations must preserve locally edited user fields; export/import users' archives explicitly. In a collaborative system, use the skill's data contract, per-workspace access, transactional edits and auditable merge rollback.

## Implementation and acceptance

- Start with the [self-contained fictional UI demo](demo.html) and the design tokens. This is a representative visual mockup, not a production data store or an archival record viewer.
- Build your own evidence-backed data model using the [skill contract](../genealogy-research/references/data-contract.md). Validate duplicate keys, reference integrity, parent cycles, conflicting identities, living-person visibility, media rights, and source/event deduplication.
- On desktop verify chart fits, side sheet and gallery scroll independently, and deep links work. On mobile verify 44px tap targets, safe area, menu visibility, chart pan/zoom, no horizontal overflow, and text contrast on all active/hover/focus states. Test keyboard navigation and reduced motion.
- Authenticate and review public visibility separately from research. Test logged-out public URLs for approved content and confirm no user private data is serialized to public assets. Include attribution for maps/source images and respect archive conditions.


## Running the standalone demo

Download [demo.html](demo.html) and open it locally. Choose **Map & timeline** to follow the fictional family or **Artifacts** to filter the sample records. Legacy timeline and places links open the combined map. All data and graphics are embedded.

To regenerate the seven example images, install the Python Playwright package and Chromium, then run `python scripts/capture_demo.py` from the repository root. Set `CHROMIUM_PATH` to use an existing Chromium executable. The script tests the desktop, portrait and landscape layouts, keyboard profile opening, playback, archive filters and the sample newspaper reader. It uses only the fictional demo.
