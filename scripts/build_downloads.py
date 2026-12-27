#!/usr/bin/env python3
"""Build reproducible no-code downloads from the canonical skill and manifest."""
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
skill = root / "genealogy-research"
plugin = root / "plugin"
downloads = root / "downloads"
downloads.mkdir(exist_ok=True)
manifest = json.loads((plugin / "plugin.json").read_text())
name = manifest["name"]
assert manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
interface = manifest["extensions"]["com.openai"]["interface"]
assert len(interface["displayName"]) <= 30
assert len(interface["shortDescription"]) <= 30
assert (skill / "SKILL.md").is_file()
for key in ("logo", "composerIcon"):
    assert (plugin / interface[key]).is_file()
files = [(p.relative_to(plugin).as_posix(), p) for p in sorted(plugin.rglob("*")) if p.is_file()]
files += [("skills/genealogy-research/" + p.relative_to(skill).as_posix(), p)
          for p in sorted(skill.rglob("*")) if p.is_file() and "__pycache__" not in p.parts]
with ZipFile(downloads / "genealogy-research-plugin.zip", "w") as z:
    for path, src in sorted(files):
        info = ZipInfo(name + "/" + path, date_time=(2026, 12, 25, 0, 0, 0))
        info.compress_type = ZIP_DEFLATED
        info.external_attr = (0o100755 if src.suffix == ".py" and src.stat().st_mode & 0o100 else 0o100644) << 16
        z.writestr(info, src.read_bytes())
with ZipFile(downloads / "genealogy-research-plugin.zip") as z:
    assert z.testzip() is None
    assert name + "/plugin.json" in z.namelist()
    assert name + "/skills/genealogy-research/SKILL.md" in z.namelist()

intro = """# Genealogy Research — one-file ChatGPT guide

Upload this file into an ordinary ChatGPT conversation and ask it to follow the research workflow. You do not need to run code. Start with a person, question, or documents you are comfortable sharing. Ask for a cited family history, coverage ledger, and unresolved questions. Do not publish sensitive family records in public repos or chats.

This file consolidates the skill and its reference guides for use without a plugin. Section links in the original skill refer to the corresponding headings below. The optional validator, controlled-search ledger and GEDCOM audit helpers, and fictional fixtures are in the GitHub repository; they are not required for ordinary research.

Created by Heshie Brody ([@heshie](https://x.com/heshie)). The project originated in research into his own Jewish family history and has been expanded to support families of any heritage.

Source: https://github.com/anihakutin/genealogy-research-skill

"""
parts = [intro, (skill / "SKILL.md").read_text()]
for p in sorted((skill / "references").glob("*.md")):
    parts.extend(["\n\n---\n\n", p.read_text()])
(downloads / "genealogy-research-guide.md").write_text("".join(parts))
print("Built", downloads / "genealogy-research-plugin.zip", "and one-file ChatGPT guide")
