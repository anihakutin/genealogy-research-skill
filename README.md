# Genealogy Research

**Created by Heshie Brody ([@heshie](https://x.com/heshie)).**

Trace your family history using ChatGPT, with a method designed to find original documents, distinguish similarly named people, identify missing relatives, and show what evidence proves each link.

**No programming required.** You can use it with uploaded documents, family stories, old photographs, or a few names and places.

I originally built this to research my own family history, where all the relatives I was tracing were Jewish. As the project grew, I expanded the research methods and archival resources to support families of any heritage. The resulting workflow is designed to help anyone build an evidence-backed family history, while retaining the specialized resources that made the original project possible.

## Start here

### Option 1 — Use it in an ordinary ChatGPT chat

1. [Download the genealogy research guide](https://raw.githubusercontent.com/anihakutin/genealogy-research-skill/main/downloads/genealogy-research-guide.md). Save the file on your device (if it opens as text, use Save As).
2. Open a new ChatGPT conversation and attach the guide, along with the records you are comfortable sharing.
3. Copy and paste this message:

> Use the attached genealogy research guide as your workflow. Start with the family information I provide. Ask only for missing details that matter, search the relevant archives, verify links between people, preserve citations and uncertainties, and keep a coverage log. Keep my uploaded records private unless I explicitly ask to share them.

Start with one person or question. For example: "My grandmother was born around 1920 in Kraków. I only know her married name. Help me find her parents." The guide includes a linked contents list and working links between its embedded references, so the single file is also easy to read on its own. The guide works as a conversation attachment, not an automatically installed skill. Actual web research depends on tools available in your chat.

### Option 2 — Install it as a ChatGPT plugin

1. [Download the plugin ZIP](https://raw.githubusercontent.com/anihakutin/genealogy-research-skill/main/downloads/genealogy-research-plugin.zip). **Do not unzip it.**
2. On ChatGPT web, open [Plugins](https://chatgpt.com/plugins) and choose **Add ZIP file**, if your account has this option.
3. Import the ZIP and follow the prompts. In a new conversation, select the Genealogy Research plugin and describe your family research goal.

The import is a personal copy. It does not automatically receive updates; download the latest ZIP when you want a new version. [ChatGPT plugin import guidance](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt). Standalone skills are also available in eligible managed workspaces via Plugins → Skills → Add → upload; [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt). A public GitHub repository is not an approved public ChatGPT directory listing. If import isn't offered, use Option 1.

### Option 3 — Use it in Codex

Open the repository in Codex and say: "Use the genealogy-research skill in this repository to guide the family research." You can also install the `genealogy-research/` skill directory using your Codex skills workflow.

## What the skill does

- Uses actual archival sources and a [large research website catalog](genealogy-research/references/resource-catalog.md).
- Records names with original spellings, alternate names, languages, dates, places and relationships.
- Checks proposed matches before merging anyone; preserves conflict and unverified claims.
- Searches multiple independent record systems, including neighboring areas, family members and postwar tracing records.
- Builds a chronology and a documented source list with exact act/page/file identifiers; explains which archives have been searched and which still need attention.
- Provides a framework for collaborative contributions, review, duplicate detection, privacy and public release.
- Includes a guided family interview, positive-control search checks, an actual-page reading log (with optional local validation helper), independent document review, single-researcher archive coordination and a read-only GEDCOM audit to prioritize unsupported parent links.


## Geographic and record coverage

The workflow is not limited to any religion, ancestry, or historical period. Its curated [research website directory](genealogy-research/references/resource-catalog.md) and [international archive directory](genealogy-research/references/international-archives.md) provide country-specific starting points for more than 30 countries, plus cross-border databases. The [expanded country directory](genealogy-research/references/expanded-country-directory.md) adds 56 selected collection and archive entry points across 32 countries, including additional European, Asian, African and South American pathways. For even wider discovery, it links to [Dan Munz’s resource directory](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2), which lists 1,089 entries across 110 countries and territories and 15 regional/community groups. Thanks to Dan for aggregating resources, including those from this project and four other genealogy repositories. The skill preserves the contributing repository links on each selected entry. External entries are discovery leads, not verified access to every individual record.

| Region | Included research routes |
|---|---|
| United States | Federal censuses through 1950, immigration and naturalization, passports, military, land, newspapers, state and county vital/probate records, Freedmen's Bureau and tribal-roll finding aids. |
| Russia, former Russian Empire and USSR | Russian archival fonds, Imperial metric/revision records, WWI and Soviet WWII archives; Ukrainian, Belarusian, Lithuanian, Latvian and Estonian regional repositories. |
| Central and Eastern Europe | Poland, Hungary, Slovakia, Czechia, Romania, Austria and historic Galicia: civil and religious registers, census, military, local archives and historical jurisdiction guides. |
| Western and Southern Europe | Germany, France, Italy (including Salerno, Cosenza and Messina military records), Spain, Portugal and the Netherlands, with neighboring cross-border collections. |
| UK, Ireland and Nordics | England and Wales, Scotland, Northern Ireland, Republic of Ireland, Sweden, Norway and Denmark; parish/civil records, census, probate, land valuation and migration. |
| North and South America, Oceania | Canada, Mexico, Brazil, Argentina, Australia and New Zealand: immigration, military, census, provincial/state and local civil or church sources. |
| Israel, Asia and Africa | Israel, India, Japan, China, Philippines, Singapore and South Africa, including national archival portals, selected civil/parish and family-book collections, and Jewish diaspora records. |
| Holocaust and displacement, worldwide | Yad Vashem, USHMM, Arolsen, JDC, local and national archives, displaced-person files, refugee migration and postwar tracing. |

**Coverage means research pathways, not universal digitization or a guaranteed match.** The skill distinguishes searchable indexes, original records, finding aids and request-only material. Many archives are partial, restricted or require a local-language search. It also guides researchers to additional repositories not listed for a country. No account or paid subscription is required to read the guide; individual repositories may have separate access conditions. With the researcher’s permission, the skill can use or create free archive accounts, and complete a permitted verification challenge once. It stops immediately at a rejection, access block, payment requirement or site-policy restriction, and never bypasses those controls.

### When a search hits a dead end

The [advanced discovery guide](genealogy-research/references/advanced-discovery.md) covers tracing emigrant siblings to discover their home village, reconstructing spelling variants, searching alternate record classes and unindexed documents, and investigating historical town boundaries, witnesses and neighbors. It also covers property compensation claims, cadastral and historical house-number crosswalks, land/notarial files, and surname indexes hidden inside archival PDF inventories. Multiple catalogs derived from the same original do not count as independent evidence. These strategies never override the requirement to document each relationship.

For further specialized tools, see [Genealogy Agent Skills](https://github.com/ItIsCuthNotCup/genealogy-agent-skills) by Jacob Cuthbertson ([@ItsCuthulhu](https://x.com/ItsCuthulhu)), which inspired additional US census, Southern Italian, Ulster-Scots, archive-search and surname research pathways. Its independent CLI tools are optional; this package does not bundle them, and the no-code ChatGPT workflow still works without installing anything.

### Research integrity and FamilySearch

Inspired by [Paper Trail](https://github.com/nachoiacovino/skills/tree/main/skills/paper-trail) by **Nacho Iacovino** (MIT; reviewed [source revision](https://github.com/nachoiacovino/skills/tree/9a9be07684e10a620a16ce75a9b9b12787850ffe/skills/paper-trail)), v1.5 adds [research integrity](genealogy-research/references/research-integrity.md): a non-leading interview, known-positive controls for negative results, verification of actually read pages, independent transcription without suggested readings, skeptical reviewers, and coordinated archive access. The [FamilySearch guide](genealogy-research/references/familysearch.md) covers indexed records, full-text search, catalog and image browsing, exact film/DGS locators and on-site access alternatives. The optional read-only GEDCOM audit flags unsupported parent links and chronology issues for review. Our stricter two-detail identity requirement, first-block stopping rule and private-by-default workflow remain intact. Thanks to Nacho for gathering and documenting these practical methods; Paper Trail also links to this project and credits other genealogy researchers.

### Local newspapers, directories and occupations

Version 1.6 adds [a practical newspaper search](genealogy-research/references/newspapers-and-directories.md#from-a-name-hit-to-a-verified-clipping). Learn to read across columns, recognize inflected surnames and compare notices across several issues. The optional [press search script](genealogy-research/scripts/press_search.py) checks local OCR files and keeps missing or unreadable text separate from searches that returned no matches.

The [newspaper and directory research guide](genealogy-research/references/newspapers-and-directories.md) expands the US and Jewish resource coverage with local newspaper notices, historic telephone and reverse-address directories, immigration neighborhoods, Soundex marriage indexes, street-based 1950 census searches, union records and community societies. Search early and late editions, confirm names and addresses against original scans, and keep modern relatives and restricted materials out of public outputs.

### Jewish family-history specialization

The [Jewish research guide](genealogy-research/references/jewish-genealogy.md) explains how to interpret Hebrew gravestones, find patronymics and maternal surnames, reconcile Hebrew dates and historical jurisdictions, search across Yiddish/Hebrew and European-language variants, and use Holocaust testimonies, compensation archives and postwar tracing. It also sets a five-angle minimum before declaring a dead end, distinguishes blocked collections from genuine negatives, and asks for an archive-letter draft in the local language plus translation before any approved outreach. Living relatives’ identifying details stay out of public outputs and archival correspondence.

## Recreate the Family Folio design

**[Explore the live Family Folio site](https://family-folio-83e74.heshiebee.chatgpt.site).** It is the real design inspiration. The screenshots below are from the included fictional design demo, not copied family records.

After your research is ready, [open the design blueprint](design/README.md), copy the prompt at the top and send it to ChatGPT or Codex with your own approved data. It describes the fan chart, sibling colors, profile sheets, document gallery, mobile navigation, combined map and timeline, chronological narrative and URL sharing. Design tokens and a standalone illustrative HTML demo are provided.

### Example screens

**Family tree:** Four ancestor generations, color-coded branches, amber siblings, and floating navigation.

![Desktop fan chart, using fictional data](design/screenshots/fan-desktop.jpg)

**Profile and evidence:** Person detail, relationships, and source preview cards.

![Person detail sheet](design/screenshots/person-detail.jpg)

**Map & timeline** lets you follow the family through recorded years. Choose a place or region, drag the slider, or play the journey. The example follows a fictional travel diary from Berlin through Paris to London.

![Desktop map with a dated route and two linked records](design/screenshots/timeline.jpg)

<img src="design/screenshots/map-mobile.jpg" width="340" alt="Mobile map with collapsible records and a year slider"/>

**Artifacts** can be searched by name or text, filtered by type and place, and sorted by date. Open a card to read its full fictional sample.

![Source gallery with fictional placeholders](design/screenshots/artifacts.jpg)

**Story:** Chronological editorial narrative with inline sources.

![Historical narrative example](design/screenshots/summary.jpg)

**Phone layout:** Centered navigation and compact controls with key data intact.

<img src="design/screenshots/fan-mobile.jpg" width="340" alt="Mobile family tree mockup using fictional data"/>

The [design blueprint](design/README.md), [design tokens](design/tokens.json), and [synthetic visual demo](design/demo.html) are optional reference material. The demo is illustrative, not a production app or a real genealogy archive. No real family documents or people appear in these screenshots.


## Evidence and privacy

No AI workflow guarantees that every document survives, that every archive is searchable, or that a matching name is the right person. The skill distinguishes a possible lead from a documented fact and does not turn a missing-person search into a death claim. The optional validator tests structural integrity, NOT historical truth.

This public repository contains code, generic research guidance, and fictional examples only. Do not upload private family records, living-person information, or original restricted archive scans in public GitHub issues, commits, or discussions. Keep the family's research and contribution queue private by default.

## For developers and contributors

The authoritative skill entry point is [SKILL.md](genealogy-research/SKILL.md). References include [archival coverage](genealogy-research/references/research-coverage.md), [source websites](genealogy-research/references/resource-catalog.md), [identity resolution](genealogy-research/references/identity-resolution.md), [collaboration guidelines](genealogy-research/references/collaboration-and-release.md) and a [data contract](genealogy-research/references/data-contract.md).

Build the two downloads from the canonical files, or validate the example:
```bash
python scripts/build_downloads.py
python genealogy-research/scripts/validate_bundle.py tests/fictional_bundle.json
python genealogy-research/scripts/audit_gedcom.py tests/fictional_tree.ged --root "@I1@"
python -m unittest discover -s tests
```
