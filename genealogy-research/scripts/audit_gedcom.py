#!/usr/bin/env python3
"""Read-only GEDCOM ancestor triage. Findings are review prompts, never proof.

Inspired by Nacho Iacovino's Paper Trail audit workflow (MIT; see README).
This implementation is deliberately conservative about dates and citations.
"""
import argparse
from collections import defaultdict, deque
import json
from pathlib import Path
import re

LINE = re.compile(r"^(\d+)\s+(?:(@[^@]+@)\s+)?([A-Z_][A-Z0-9_]*)(?:\s+(.*))?$")
SINGLE_YEAR = re.compile(r"(?:(?:\d{1,2} )?(?:JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC) )?(\d{3,4})$", re.I)

def read_tree(path):
    raw = Path(path).read_bytes()
    data = raw.decode("utf-16") if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else raw.decode("utf-8-sig")
    records, stack = {}, []
    for number, line in enumerate(data.splitlines(), 1):
        if not line.strip():
            continue
        m = LINE.match(line.strip())
        if not m:
            raise ValueError(f"Unsupported GEDCOM line {number}; export UTF-8 or UTF-16 GEDCOM")
        level, ref, tag, val = int(m[1]), m[2], m[3], m[4] or ""
        node = {"tag": tag, "value": val, "children": []}
        if level == 0:
            stack = [node]
            if ref:
                if ref in records:
                    raise ValueError(f"Duplicate cross-reference {ref}")
                records[ref] = node
        else:
            if level > len(stack):
                raise ValueError(f"Skipped level at GEDCOM line {number}")
            stack = stack[:level]
            stack[-1]["children"].append(node)
            stack.append(node)
    return records

def children(node, tag):
    return [n for n in node["children"] if n["tag"] == tag]

def values(node, tag):
    return [n["value"] for n in children(node, tag)]

def year(node, tag):
    ds = [d for n in children(node, tag) for d in values(n, "DATE")]
    if len(ds) != 1:
        return None
    # Exclude estimates, ranges, dual years and explicitly different calendars.
    match = SINGLE_YEAR.fullmatch(ds[0].strip())
    return int(match[1]) if match else None

def exact_citations(node):
    found, todo = set(), [node]
    while todo:
        n = todo.pop()
        if n["tag"] == "SOUR" and n["value"].startswith("@"):
            for page in values(n, "PAGE"):
                if page.strip():
                    found.add((n["value"], page.strip()))
        todo.extend(n["children"])
    return found

def audit(records, root):
    people = {k:v for k,v in records.items() if v["tag"] == "INDI"}
    families = {k:v for k,v in records.items() if v["tag"] == "FAM"}
    if root not in people:
        raise ValueError("Focal ID is not an individual in this GEDCOM")
    reverse = defaultdict(set)
    for f, node in families.items():
        for child in values(node, "CHIL"):
            reverse[child].add(f)
    edges, issues, gen, todo = [], [], {root:0}, deque([root])
    parents = defaultdict(set)
    while todo:
        c = todo.popleft()
        node = people[c]
        explicit = {n["value"]:n for n in children(node, "FAMC")}
        for f in sorted(set(explicit) | reverse[c]):
            fam = families.get(f)
            if not fam:
                issues.append({"kind":"missing_family","child":c,"family":f})
                continue
            # Unspecified pedigree is not proof of a biological link.
            ped = values(explicit[f], "PEDI") if f in explicit else []
            pedigree = ped[0] if ped else "unspecified"
            for role in ("HUSB","WIFE"):
                for p in values(fam, role):
                    if p not in people:
                        issues.append({"kind":"missing_parent","child":c,"parent":p,"family":f})
                        continue
                    parents[c].add(p)
                    a,b = exact_citations(node),exact_citations(people[p])
                    shared = sorted((s,pg) for s,pg in a & b if records.get(s,{}).get("tag")=="SOUR")
                    edge = {"child":c,"parent":p,"family":f,"generation":gen[c],
                            "pedigree":pedigree,"shared_page_citations":shared,
                            "family_has_page_locator":bool(exact_citations(fam)),
                            "review":"inspect shared citation" if shared else "no shared individual source/page locator"}
                    edges.append(edge)
                    if p not in gen:
                        gen[p]=gen[c]+1
                        todo.append(p)
                    # Chronology is a prompt, not a verdict; exclude explicit non-birth links.
                    if pedigree.lower() in ("birth","unspecified"):
                        cb,pb,pd=year(node,"BIRT"),year(people[p],"BIRT"),year(people[p],"DEAT")
                        if cb is not None and pb is not None and cb-pb < 12:
                            issues.append({"kind":"parent_age_review","child":c,"parent":p,"years":cb-pb})
                        if cb is not None and pd is not None and cb-pd > 1:
                            issues.append({"kind":"parent_death_before_birth_review","child":c,"parent":p})
    def ancestors(p):
        found, pending=set(),[p]
        while pending:
            n=pending.pop()
            if n not in found:
                found.add(n); pending.extend(parents[n])
        return found
    for p in gen:
        if any(p in ancestors(q) for q in parents[p]):
            issues.append({"kind":"ancestor_cycle","person":p})
        birth,death=year(people[p],"BIRT"),year(people[p],"DEAT")
        if birth is not None and death is not None and (death < birth or death-birth > 110):
            issues.append({"kind":"life_dates_review","person":p,"birth_year":birth,"death_year":death})
    for edge in edges:
        edge["ancestors_on_side"]=len(ancestors(edge["parent"]))
    edges.sort(key=lambda e:(e["generation"],bool(e["shared_page_citations"]),-e["ancestors_on_side"],e["child"],e["parent"],e["family"]))
    return {"root":root,"ancestors":len(gen)-1,"parent_edges":edges,"issues":issues,
            "limitation":"Source/page overlap is a triage clue, not proof; approximate/unsupported dates omitted; no records changed."}

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("gedcom",type=Path)
    cli.add_argument("--root",required=True,help='Individual cross-reference, e.g. "@I1@"')
    args=cli.parse_args()
    try:
        result=audit(read_tree(args.gedcom),args.root)
    except (OSError,UnicodeError,ValueError) as e:
        cli.exit(2,f"{e}\n")
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
