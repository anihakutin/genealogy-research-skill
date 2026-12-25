#!/usr/bin/env python3
"""Validate a v1 evidence bundle. This does not verify historical facts or consent."""
import argparse
import datetime
import json
import re
import sys
from collections import Counter, defaultdict

COLLECTIONS = ("people", "artifacts", "sources", "places", "assertions", "relationships", "events", "matches", "searches", "submissions", "reviews")
STATUSES = {"documented", "corroborated", "probable", "possible", "reported", "disputed", "rejected", "unknown"}
RIGHTS = {"authorized", "public_domain", "link_only", "restricted", "unknown"}
VIS = {"private": 0, "shared": 1, "public": 2}
KINDS = {"original", "image", "index", "transcript", "testimony", "secondary", "family", "catalog"}
REVIEW = {"approved", "pending", "rejected"}
OUTCOMES = {"searched-match", "searched-no-match", "partially-searched", "access-blocked", "not-searched", "not-applicable"}
DECISIONS = {"possible_same_person", "same_person", "different_person"}
STRONG = {"documented", "corroborated"}


def validate(data):
    errors = []
    def err(where, msg):
        errors.append(f"{where}: {msg}")
    if not isinstance(data, dict):
        return ["bundle must be an object"]
    if data.get("schema_version") != 1:
        err("bundle", "schema_version must equal 1")
    tables = {}
    all_ids = set()
    for collection in COLLECTIONS:
        rows = data.get(collection)
        tables[collection] = {}
        if not isinstance(rows, list):
            err(collection, "must be an array")
            continue
        for i, row in enumerate(rows):
            where = f"{collection}[{i}]"
            if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"].strip():
                err(where, "missing nonempty id")
                continue
            id_ = row["id"]
            if id_ in all_ids:
                err(where, f"duplicate id {id_}")
            all_ids.add(id_)
            tables[collection][id_] = row
            if row.get("visibility") not in VIS:
                err(id_, "invalid visibility")

    def required(row, *keys):
        for key in keys:
            if key not in row or row[key] is None or row[key] == "":
                err(row["id"], f"missing {key}")

    def ref(row, id_, table):
        if not isinstance(id_, str) or id_ not in tables[table]:
            err(row["id"], f"missing {table} reference: {id_!r}")
            return
        target = tables[table][id_]
        if VIS.get(row.get("visibility"), -1) > VIS.get(target.get("visibility"), -1):
            err(row["id"], f"more visible than linked {table} object {id_}")
        return target

    def refs(row, key, table):
        arr = row.get(key, [])
        if not isinstance(arr, list):
            err(row["id"], f"{key} must be an array")
            return
        seen = set()
        for id_ in arr:
            if isinstance(id_, str):
                if id_ in seen:
                    err(row["id"], f"duplicate {key} entry {id_}")
                seen.add(id_)
            ref(row, id_, table)

    def date(row, value):
        if not isinstance(value, dict) or value.get("precision") not in {"day", "month", "year", "range", "unknown"} or not isinstance(value.get("text"), str):
            err(row["id"], "invalid date object")
            return
        if value["precision"] == "unknown":
            if value.get("start") is not None or value.get("end") is not None:
                err(row["id"], "unknown date must have null bounds")
            return
        try:
            start = datetime.date.fromisoformat(value["start"])
            end = datetime.date.fromisoformat(value["end"])
            if start > end:
                err(row["id"], "reversed date interval")
            if value["precision"] == "day" and start != end:
                err(row["id"], "day precision requires identical bounds")
            if value["precision"] == "month":
                if start.day != 1 or start.month != end.month or start.year != end.year or (end + datetime.timedelta(days=1)).day != 1:
                    err(row["id"], "month precision requires complete calendar month")
            if value["precision"] == "year" and (start.year != end.year or (start.month, start.day, end.month, end.day) != (1,1,12,31)):
                err(row["id"], "year precision requires complete calendar year")
        except (KeyError, TypeError, ValueError, OverflowError):
            err(row["id"], "invalid date bounds")

    def evidence(row, claim=True):
        required(row, "rationale", "review")
        if row.get("review") not in REVIEW:
            err(row["id"], "invalid review")
        if claim and row.get("status") not in STATUSES:
            err(row["id"], "invalid status")
        entries = row.get("evidence")
        if not isinstance(entries, list):
            err(row["id"], "evidence must be an array")
            return
        support = False
        for item in entries:
            if not isinstance(item, dict):
                err(row["id"], "invalid evidence entry")
                continue
            source = ref(row, item.get("source_id"), "sources")
            if item.get("relation") not in {"supports", "contradicts", "context"} or not item.get("locator"):
                err(row["id"], "evidence requires relation and locator")
            if source and item.get("relation") == "supports":
                support = True
        if (row.get("status") in STRONG or row.get("decision") in {"same_person", "different_person"}) and not support:
            err(row["id"], "documented claim or decided match requires supporting source")
        if row.get("visibility") == "public" and row.get("review") != "approved":
            err(row["id"], "unreviewed public claim")

    hashes = {}
    for row in tables["people"].values():
        required(row, "display_name", "living_status")
        if row.get("living_status") not in {"living", "deceased", "unknown"}:
            err(row["id"], "invalid living_status")
        if row.get("visibility") == "public" and row.get("living_status") != "deceased":
            err(row["id"], "living or unknown-status public profile needs separate consent policy")
    for row in tables["artifacts"].values():
        required(row, "label", "sha256", "rights")
        h = row.get("sha256")
        if not isinstance(h, str) or not re.fullmatch("[0-9a-f]{64}", h):
            err(row["id"], "invalid SHA-256")
        elif h in hashes:
            err(row["id"], f"duplicate artifact hash; canonical artifact {hashes[h]}")
        else:
            hashes[h] = row["id"]
        if row.get("rights") not in RIGHTS:
            err(row["id"], "invalid rights")
        if row.get("visibility") == "public" and row.get("rights") not in {"authorized", "public_domain"}:
            err(row["id"], "public artifact requires explicit reproduction rights")
        if row.get("derivative_of"):
            ref(row, row["derivative_of"], "artifacts")
    source_graph = defaultdict(list)
    for row in tables["sources"].values():
        required(row, "title", "kind", "locator", "rights")
        if row.get("kind") not in KINDS or row.get("rights") not in RIGHTS:
            err(row["id"], "invalid source kind or rights")
        if row.get("visibility") == "public" and row.get("rights") not in {"authorized", "public_domain", "link_only"}:
            err(row["id"], "public source requires publication or link-only rights")
        refs(row, "artifact_ids", "artifacts")
        if row.get("underlying_source_id"):
            if ref(row, row["underlying_source_id"], "sources"):
                source_graph[row["id"]].append(row["underlying_source_id"])
    for row in tables["places"].values():
        required(row, "name")
    for row in tables["assertions"].values():
        required(row, "subject_id", "predicate")
        if "value" not in row:
            err(row["id"], "missing value")
        ref(row, row.get("subject_id"), "people")
        if row.get("event_id"):
            ref(row, row["event_id"], "events")
        if "date" in row:
            date(row, row["date"])
        evidence(row)
    parent_graph = defaultdict(list)
    for row in tables["relationships"].values():
        required(row, "type")
        a, b = row.get("from_id"), row.get("to_id")
        from_person, to_person = ref(row, a, "people"), ref(row, b, "people")
        if a == b:
            err(row["id"], "self relationship")
        if row.get("type") in {"parent_of", "biological_parent_of", "adoptive_parent_of"} and row.get("status") in STRONG and row.get("review") == "approved" and from_person and to_person:
            parent_graph[a].append(b)
        if "date" in row:
            date(row, row["date"])
        evidence(row)
    for row in tables["events"].values():
        required(row, "type", "date")
        if not row.get("participant_ids"):
            err(row["id"], "event must have participants")
        refs(row, "participant_ids", "people")
        date(row, row.get("date"))
        if row.get("place_id") is not None:
            ref(row, row["place_id"], "places")
        evidence(row)
    decided = defaultdict(set)
    for row in tables["matches"].values():
        a, b = row.get("left_id"), row.get("right_id")
        left, right = ref(row, a, "people"), ref(row, b, "people")
        if a == b or row.get("decision") not in DECISIONS:
            err(row["id"], "invalid identity match")
        if row.get("review") == "approved" and left and right and row.get("decision") in DECISIONS:
            decided[tuple(sorted((a,b)))].add(row["decision"])
        evidence(row, False)
    # Check transitive approved identity equivalence classes as well as direct pair contradictions.
    roots = {id_: id_ for id_ in tables["people"]}
    def root(x):
        while roots[x] != x:
            roots[x] = roots[roots[x]]
            x = roots[x]
        return x
    for (a,b), decisions in decided.items():
        if "same_person" in decisions:
            roots[root(a)] = root(b)
    for (a,b), decisions in decided.items():
        if "different_person" in decisions and root(a) == root(b):
            err("matches", f"conflicting approved identity decisions for {a} and {b}")
    for row in tables["searches"].values():
        required(row, "question", "repository", "collection", "query", "coverage", "outcome", "checked_at", "next_step")
        if row.get("outcome") not in OUTCOMES:
            err(row["id"], "invalid search outcome")
        if row.get("outcome") == "searched-match" and not row.get("result_source_ids"):
            err(row["id"], "matching search requires results")
        if row.get("outcome") == "searched-no-match" and row.get("result_source_ids"):
            err(row["id"], "no-match search contains matching sources")
        refs(row, "result_source_ids", "sources")
    for row in tables["submissions"].values():
        required(row, "submitted_at", "contributor_ref", "consent", "status")
        consent = row.get("consent")
        if not isinstance(consent, dict) or any(not isinstance(consent.get(k), bool) for k in ("research", "publish")):
            err(row["id"], "consent requires research and publish booleans")
        if row.get("visibility") != "private":
            err(row["id"], "raw submissions are private")
        refs(row, "artifact_ids", "artifacts")
    for row in tables["reviews"].values():
        required(row, "target_id", "decision", "reviewer_ref", "reviewed_at", "rationale")
        if not isinstance(row.get("target_id"), str) or row["target_id"] not in all_ids:
            err(row["id"], "unknown review target")
        if row.get("visibility") != "private":
            err(row["id"], "raw review records are private")

    def cycle_check(graph, where):
        visiting, done = set(), set()
        def visit(node):
            if node in visiting:
                err(where, f"cycle at {node}")
                return
            if node in done:
                return
            visiting.add(node)
            for child in graph.get(node, []):
                visit(child)
            visiting.discard(node)
            done.add(node)
        for node in graph:
            visit(node)
    cycle_check(source_graph, "sources")
    cycle_check(parent_graph, "relationships")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle")
    args = parser.parse_args()
    try:
        with open(args.bundle, encoding="utf-8") as f:
            errors = validate(json.load(f))
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Validated structural and visibility checks. Historical accuracy and publication consent require review.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
