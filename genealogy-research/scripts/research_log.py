#!/usr/bin/env python3
"""Validate and append a private, local JSONL search/page ledger entry.

Inspired by Paper Trail's controlled-negative and page-reading logs.
No network access, automatic site visits or family-data publication.
"""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
import sys

STATUSES = {"match","no_match","partial","not_searched","blocked","unverified"}

def required(entry, keys):
    return [k for k in keys if not isinstance(entry.get(k), str) or not entry[k].strip()]

def validate(entry):
    if not isinstance(entry,dict):
        return ["entry must be a JSON object"]
    kind=entry.get("kind")
    common=["id","researcher","repository","collection","locator"]
    if kind=="page":
        # A downloaded file or a planned page is not an actual inspection.
        missing=required(entry,common+["page","observed_content","legibility"])
        return [f"missing nonempty {k}" for k in missing]
    if kind!="search":
        return ["kind must be search or page"]
    missing=required(entry,common+["target","query","filters","coverage","observation_type"])
    errors=[f"missing nonempty {k}" for k in missing]
    status=entry.get("status")
    if status not in STATUSES:
        errors.append("unknown search status")
    if status=="no_match":
        if entry.get("control_retrieved") is not True:
            errors.append("no_match requires an actually retrieved positive control")
        errors.extend(f"missing nonempty {k}" for k in required(entry,["control_query","control_result","control_locator","control_scope"]))
    elif status in ("partial","not_searched","blocked","unverified"):
        errors.extend(f"missing nonempty {k}" for k in required(entry,["limitation","next_step"]))
    return errors

def append(path, entry):
    errors=validate(entry)
    if errors:
        raise ValueError("; ".join(errors))
    # Explicit path, no default public project output. Use one coordinator for writes.
    path=Path(path)
    row={**entry,"logged_at":datetime.now(timezone.utc).isoformat(timespec="seconds")}
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("a",encoding="utf-8") as out:
        out.write(json.dumps(row,ensure_ascii=False)+"\n")

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--ledger",required=True,type=Path,help="Private local ledger outside a public repository")
    cli.add_argument("entry",type=Path,help="JSON file containing one search or page entry")
    args=cli.parse_args()
    try:
        append(args.ledger, json.loads(args.entry.read_text(encoding="utf-8")))
    except (ValueError,OSError) as e:
        cli.exit(2,f"{e}\n")
    print("Entry recorded; correctness of evidence and control still requires human review.")

if __name__=="__main__":
    main()
