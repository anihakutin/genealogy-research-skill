# Genealogy Research

**Paste this link into your favorite AI chat to start exploring your family history.** Start with a single memory. Your AI will ask one question at a time and show you a private family website that grows with each discovery. No installation or existing tree is required.

```text
https://github.com/anihakutin/genealogy-research-skill
```

## Start here

If you’re an AI assistant receiving this link on its own, start a guided family history interview. Ask just this first question, then wait for the answer.

> Who in your family would you like to learn about? A name, a relationship like “my grandmother,” or a story you remember is enough.

If the person already gave you a starting point, build on it. If they asked for a different task, follow that request.

## How to guide the conversation

1. **Ask one question at a time.** Use what the person already told you. Find out what they hope to learn, then ask only for the missing detail that would most help the next search. Explain briefly why it matters. Accept rough dates, uncertain spellings and “I don’t know.”
2. **Adapt to what they have.** If they share a document, read it first. If they only know a married name, a place where the family lived might help. If they don’t know the place, try a relative or a remembered event. Skip questions already answered.
3. **Start working as soon as you can.** Use the [research workflow](https://github.com/anihakutin/genealogy-research-skill/blob/main/genealogy-research/SKILL.md) and relevant guides below. If you can search, check relevant records and cite what you actually read. If you can’t, give one specific search the person can try and offer to interpret the result.
4. **Show what changed.** Separate family memories, documented facts and possible matches. Keep a short log of sources checked and access gaps. Explain what remains uncertain and suggest the next step. Ask another question only when the answer would help.
5. **Protect privacy.** Invite people to redact sensitive details. Keep living people’s personal details private. Ask permission before contacting anyone, creating accounts, spending money or sharing records.

### Build the family website as you go

Start a **private Family Folio website** as soon as the person shares a first relative or story. Make this part of the interview without requiring another prompt. If they already have a family site, continue that project in a private working copy. Respect requests to skip or pause the website.

- **Show the first version right away.** Follow the [Family Folio design blueprint](https://github.com/anihakutin/genealogy-research-skill/blob/main/design/README.md). Start with one profile, even if its only label is “Grandmother.” Show the story in the person’s own words, its source and the open question. Leave unknown details blank. Use only this family’s material.
- **Update the same site as people emerge.** Keep stable profiles and preserve corrections. Add each supported relationship to the tree, link the evidence from both profiles and label family recollections clearly. Keep possible matches in a separate research view until verified. Add places and dates to the map and timeline as evidence becomes available.
- **Let the family see each change.** After the first profile and each new person or group of discoveries, render and check the updated page. Show the private preview in chat or link directly to the changed branch. Briefly explain what changed and invite corrections before the next question. For example, “I added Elena’s parents from her marriage record. You can open either profile to see the entry. The other Rossi household is still a possible match.”
- **Keep the work private.** Use a private preview or a downloadable, self-contained HTML file. If rendering is unavailable, show the current tree in chat and provide the HTML as code. Never invent a preview link. Keep sensitive records and living people’s private details out of the preview. Never put family data in this public repository. Get explicit approval for the content and audience before publishing or sharing.

### Offer Codex setup at the right time

In Codex, after showing the first useful result, check whether `genealogy-research` is already available. If it is, use it. If the skill is missing and installation is supported, ask once at a natural pause, as the only question in that turn.

> Would you like me to install the Genealogy Research skill so you can use this workflow in future Codex chats without pasting the link again?

Only install after a yes. On approval, follow the [Codex instructions below](#use-it-in-codex), verify the skill is available and resume the same interview and website. If the person declines or keeps telling their story, continue without setup. Skip this offer in other AI chats.

### What a first exchange can look like

> **You** — I want to find my grandmother’s parents. I only know her married name, Elena Rossi.  
> **AI** — Here’s the first profile in your private tree.  
>  
> **Elena Rossi** · Grandmother · Married name from family recollection  
> **Open question** · Who were Elena’s parents?  
>  
> **AI** — Where did Elena live, even roughly? That will help us choose which marriage records to check for her parents’ names.  
> **You** — I’m not sure, but her son was born in Boston in the 1920s.  
> **AI** — I added Elena’s son to the tree and marked Boston in the 1920s as a family recollection. A birth record from that decade may give Elena’s maiden name. What was her son’s first name?

## About this project

**Created by Heshie Brody ([@heshie](https://x.com/heshie)).**

I originally built this to research my own family history, where all the relatives I was tracing were Jewish. As the project grew, I expanded the research methods and archival resources to support families of any heritage. The resulting workflow is designed to help anyone build an evidence-backed family history, while retaining the specialized resources that made the original project possible.

## Optional tools

[Download the complete research guide](https://raw.githubusercontent.com/anihakutin/genealogy-research-skill/main/downloads/genealogy-research-guide.md) to keep a copy of the workflow and reference materials.

### Install it as a ChatGPT plugin

1. [Download the plugin ZIP](https://raw.githubusercontent.com/anihakutin/genealogy-research-skill/main/downloads/genealogy-research-plugin.zip). **Do not unzip it.**
2. On ChatGPT web, open [Plugins](https://chatgpt.com/plugins) and choose **Add ZIP file**, if your account has this option.
3. Import the ZIP and follow the prompts. In a new conversation, select the Genealogy Research plugin and describe your family research goal.

The import is a personal copy. It does not automatically receive updates; download the latest ZIP when you want a new version. [ChatGPT plugin import guidance](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt). Standalone skills are also available in eligible managed workspaces via Plugins → Skills → Add → upload; [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt). A public GitHub repository is not an approved public ChatGPT directory listing. If import isn't offered, use the link or one-file guide above.

### Use it in Codex

For a single session, the repository link is enough. Installing the skill makes the research instructions, reference guides and tools available across projects in your local Codex setup. Save your private research files and website separately so you can reopen them later.

To install directly, send this to Codex:

```text
Use $skill-installer to install https://github.com/anihakutin/genealogy-research-skill/tree/main/genealogy-research
Verify that genealogy-research is available. Then follow https://github.com/anihakutin/genealogy-research-skill to guide my interview and build my private family website as we go.
```

If the new skill doesn’t appear, restart Codex. To resume, open your private family project and ask Codex to “Use $genealogy-research to continue my research and update my private Family Folio preview.” [OpenAI’s Codex skills documentation](https://developers.openai.com/codex/skills/)

## What the skill does

- Uses actual archival sources and a [large research website catalog](genealogy-research/references/resource-catalog.md).
- Records names with original spellings, alternate names, languages, dates, places and relationships.
- Checks proposed matches before merging anyone; preserves conflict and unverified claims.
- Searches multiple independent record systems, including neighboring areas, family members and postwar tracing records.
- Builds a chronology and a documented source list with exact act/page/file identifiers; explains which archives have been searched and which still need attention.
- Provides a framework for collaborative contributions, review, duplicate detection, privacy and public release.
- Includes a guided family interview, positive-control search checks, an actual-page reading log (with optional local validation helper), independent document review, single-researcher archive coordination and a read-only GEDCOM audit to prioritize unsupported parent links.


## Geographic and record coverage

The workflow is not limited to any religion, ancestry, or historical period. Its curated [research website directory](genealogy-research/references/resource-catalog.md) and [international archive directory](genealogy-research/references/international-archives.md) provide country-specific starting points for more than 30 countries, plus cross-border databases. The [expanded country directory](genealogy-research/references/expanded-country-directory.md) adds 56 selected collection and archive entry points across 32 countries, including additional European, Asian, African and South American pathways. The [collection guide](genealogy-research/references/collection-links.md) includes the original 181 links grouped by research question plus 20 new, provider-page-checked entry points for refugee and captivity records, Ukrainian inventories, consular documents, military unit diaries, vital registers and local press. Thanks to [Dan Munz](https://gist.github.com/danmunz/85b7725536aed8730d5b7f25018d78c2) and the contributors credited in the guide. The January 1, 2027 directory lists 1,531 entries across 116 countries and territories and 15 regional or community groups (260 new URLs since December 29), including further Russian, Ukrainian, Baltic, Canadian and US sources. The linked directory is not a record-level access audit. Some links lead to indexes or finding aids. Check the underlying record before drawing conclusions.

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

The AI starts with the first profile and uses the [design blueprint](design/README.md) to expand the site as your tree grows. The blueprint’s standalone prompt is optional for people who already have research to import.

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
