# Genealogy Research Skill

An evidence-first agent skill for researching family lineages, preserving archival sources, resolving names across languages and times, reviewing collaborative contributions, and publishing accurate family-history stories. Built around the principle that evidence should drive the tree, not the other way around.

## Use it

The installable skill is the `genealogy-research/` directory. Add the directory to the skills location of a compatible agent-skills client (e.g. your Codex skills folder), or upload/reference the directory according to your ChatGPT workspace's supported skill workflow. The entry point is [SKILL.md](genealogy-research/SKILL.md). Ask:

> Use the genealogy-research skill. Start from my uploaded records, establish an evidence-backed tree, trace each branch and resolve conflicting identities. Keep original source locators, a coverage ledger, and unresolved leads. Show distinct historical events and cite them. Don't publish sensitive records or invent missing family links.

This repository contains instructions and an optional portable evidence format/validator; it is not a hosted genealogy platform, crawler, or authorization to contact archives. The [collaborative product guidelines](genealogy-research/references/collaboration-and-release.md) describe an implementation for a larger system.

## Files

- `genealogy-research/SKILL.md` — research loop and guardrails.
- `references/` — evidence intake, identity matching, research coverage, collaboration/publication, narrative and data model.
- `scripts/validate_bundle.py` — standard-library structural integrity and visibility checks; not a proof engine.
- `tests/` — synthetic fixture and regression tests.

```bash
python genealogy-research/scripts/validate_bundle.py tests/fictional_bundle.json
python -m unittest discover -s tests
```

All test evidence is fictional. Do not commit real family records, private notes or account credentials to this repository.
