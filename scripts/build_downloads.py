#!/usr/bin/env python3
"""Build reproducible no-code downloads from the canonical skill and manifest."""
import json
import posixpath
import re
from urllib.parse import urlsplit, quote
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

This file consolidates the skill and its reference guides for use without a plugin. Use the linked reference contents below to navigate the complete guide. Links to optional repository files open GitHub. The optional validator, controlled-search ledger and GEDCOM audit helpers, and fictional fixtures are in the GitHub repository; they are not required for ordinary research.

Created by Heshie Brody ([@heshie](https://x.com/heshie)). The project originated in research into his own Jewish family history and has been expanded to support families of any heritage.

Source: https://github.com/anihakutin/genealogy-research-skill

"""
# Standalone guide navigation is separate from the ordinary plugin file layout.
# Scope the rewrite to inline Markdown links outside fenced code. Existing
# external links and the canonical sources themselves remain unchanged.
repo_url = "https://github.com/anihakutin/genealogy-research-skill/blob/main/"
references = sorted((skill / "references").glob("*.md"))
documents = {p.relative_to(root).as_posix(): p.read_text() for p in references}
skill_key = (skill / "SKILL.md").relative_to(root).as_posix()
documents[skill_key] = (skill / "SKILL.md").read_text()
anchors = {key: ("skill-workflow" if key == skill_key else "ref-" + Path(key).stem)
           for key in documents}

def outside_fences(lines):
    fence = None
    for line in lines:
        marker = re.match(r"^[ ]{0,3}(`{3,}|~{3,})(.*)$", line)
        if marker:
            token = marker[1]
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence) and not marker[2].strip():
                fence = None
            yield line, False
        else:
            yield line, fence is None

def slug(heading):
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")

# Resolve existing document fragments to explicit, document-scoped IDs.
sections = {}
for key, body in documents.items():
    counts = {}
    sections[key] = {}
    for line, plain in outside_fences(body.splitlines()):
        heading = re.match(r"^#{1,6} (.+)$", line) if plain else None
        if heading:
            base = slug(heading[1])
            count = counts.get(base, 0)
            counts[base] = count + 1
            fragment = base if count == 0 else f"{base}-{count}"
            sections[key][fragment] = anchors[key] + "--" + fragment

link_pattern = re.compile(r"(?<=\]\()([^\s()]+)(?=\))")
def rewrite_link(match, origin):
    target = match[1]
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or target.startswith("/"):
        return target
    key = posixpath.normpath(posixpath.join(posixpath.dirname(origin), parsed.path)) if parsed.path else origin
    if key in anchors:
        if parsed.fragment:
            if parsed.fragment not in sections[key]:
                raise ValueError(f"Missing guide heading: {origin}: {target}")
            return "#" + sections[key][parsed.fragment]
        return "#" + anchors[key]
    if not (root / key).is_file():
        raise ValueError(f"Missing repository link: {origin}: {target}")
    return repo_url + quote(key) + ("#" + parsed.fragment if parsed.fragment else "")

def render_document(key):
    content = [f'<a id="{anchors[key]}"></a>\n\n']
    counts = {}
    for line, plain in outside_fences(documents[key].splitlines(keepends=True)):
        if plain:
            heading = re.match(r"^#{1,6} (.+)$", line.rstrip("\n"))
            if heading:
                base = slug(heading[1])
                count = counts.get(base, 0)
                counts[base] = count + 1
                fragment = base if count == 0 else f"{base}-{count}"
                content.append(f'<a id="{sections[key][fragment]}"></a>\n\n')
            line = link_pattern.sub(lambda m: rewrite_link(m, key), line)
        content.append(line)
    return "".join(content)

parts = [intro, "## Contents\n\n", "- [Research workflow](#skill-workflow)\n"]
for p in references:
    key = p.relative_to(root).as_posix()
    title = documents[key].splitlines()[0].removeprefix("# ")
    parts.append(f"- [{title}](#{anchors[key]})\n")
parts.extend(["\n---\n\n", render_document(skill_key)])
for p in references:
    parts.extend(["\n\n---\n\n", render_document(p.relative_to(root).as_posix())])
(downloads / "genealogy-research-guide.md").write_text("".join(parts))
print("Built", downloads / "genealogy-research-plugin.zip", "and one-file ChatGPT guide")
