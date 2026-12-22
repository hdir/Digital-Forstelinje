"""Validate PROV-O front matter in Markdown files (historical model).

Checks each file against .llm/data/historikk/metadata-schema.prov.json and the graph rules
in .llm/data/historikk/metadata-schema.prov.md that JSON Schema cannot express, including
stakeholder-category rules for consultation responses. Kept only to check records before
they are migrated to DF sidecars; use validate_df_metadata.py for new metadata.

Usage:
    py validate_prov_metadata.py <file-or-directory> [...]
"""

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

import yaml
from jsonschema import Draft202012Validator, FormatChecker

REPO_ROOT = Path(__file__).resolve().parents[3]
SCHEMA_PATH = Path(__file__).resolve().parent / "metadata-schema.prov.json"

ENTITY_REFS = ("wasDerivedFrom", "hadPrimarySource", "wasQuotedFrom", "wasRevisionOf",
               "alternateOf", "specializationOf", "hadMember")
CREATOR_ROLE = "http://purl.org/dc/terms/creator"

# Built-in jsonschema format checks for date-time/uri need optional extras; define them here.
format_checker = FormatChecker()


@format_checker.checks("date-time", raises=ValueError)
def _is_date_time(value):
    if not isinstance(value, str):
        return True
    if "T" not in value.upper():
        raise ValueError("missing time component")
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00")).tzinfo is not None


@format_checker.checks("date", raises=ValueError)
def _is_date(value):
    if not isinstance(value, str):
        return True
    dt.date.fromisoformat(value)
    return len(value) == 10


@format_checker.checks("uri")
def _is_uri(value):
    if not isinstance(value, str):
        return True
    parsed = urlparse(value)
    return bool(parsed.scheme) and bool(parsed.netloc or parsed.path) and " " not in value


def read_front_matter(path: Path):
    text = path.read_text(encoding="utf-8-sig")
    if not text.startswith("---"):
        return None
    lines = text.splitlines()
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return yaml.safe_load("\n".join(lines[1:i])) or {}
    raise ValueError("front matter has no closing '---'")


def parse_time(value):
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, TypeError, ValueError):
        return None


def graph_errors(doc: dict, md_path: Path) -> list[str]:
    errors = []
    entities = {e.get("id"): e for e in doc.get("entities") or [] if isinstance(e, dict)}
    agents = {a.get("id"): a for a in doc.get("agents") or [] if isinstance(a, dict)}
    activities = {a.get("id"): a for a in doc.get("activities") or [] if isinstance(a, dict)}

    seen = set()
    for kind in ("entities", "agents", "activities"):
        for obj in doc.get(kind) or []:
            oid = obj.get("id") if isinstance(obj, dict) else None
            if oid in seen:
                errors.append(f"duplicate id '{oid}'")
            seen.add(oid)

    def check(refs, target, kind, where, label):
        if refs is None:
            return
        for ref in refs if isinstance(refs, list) else [refs]:
            if ref not in target:
                errors.append(f"{where}.{label}: '{ref}' is not a defined {kind}")

    focus = doc.get("focus")
    if focus not in entities:
        errors.append(f"focus '{focus}' is not a defined entity")

    for eid, entity in entities.items():
        where = f"entity '{eid}'"
        check(entity.get("wasAttributedTo"), agents, "agent", where, "wasAttributedTo")
        for qa in entity.get("qualifiedAttribution") or []:
            check(qa.get("agent"), agents, "agent", where, "qualifiedAttribution.agent")
        check(entity.get("wasGeneratedBy"), activities, "activity", where, "wasGeneratedBy")
        check(entity.get("wasInvalidatedBy"), activities, "activity", where, "wasInvalidatedBy")
        for rel in ENTITY_REFS:
            check(entity.get(rel), entities, "entity", where, rel)
        local_path = (entity.get("metadata") or {}).get("localPath")
        if isinstance(local_path, str) and not (REPO_ROOT / local_path).exists():
            errors.append(f"{where}.metadata.localPath: '{local_path}' does not exist")

    focus_path = ((entities.get(focus) or {}).get("metadata") or {}).get("localPath")
    if isinstance(focus_path, str) and (REPO_ROOT / focus_path).resolve() != md_path.resolve():
        errors.append(f"focus entity localPath '{focus_path}' does not point to this Markdown file")

    focus_entity = entities.get(focus) or {}
    if (focus_entity.get("metadata") or {}).get("document_type") == "consultation_response":
        where = "consultation_response"
        creators = [agents.get(qa.get("agent")) for qa in focus_entity.get("qualifiedAttribution") or []
                    if isinstance(qa, dict) and qa.get("hadRole") == CREATOR_ROLE]
        categories = [a.get("stakeholder_category") for a in creators if isinstance(a, dict)]
        if not categories or None in categories:
            errors.append(f"{where} requires creator agents with stakeholder_category")
        originals = [entities.get(ref) for ref in focus_entity.get("wasDerivedFrom") or []]
        response_activities = [activities.get(o.get("wasGeneratedBy")) for o in originals
                               if isinstance(o, dict)]
        if not any(isinstance(a, dict) and a.get("used") for a in response_activities):
            errors.append(f"{where} requires an original entity generated by an activity "
                          "that used the document responded to")

    for aid, agent in agents.items():
        check(agent.get("actedOnBehalfOf"), agents, "agent", f"agent '{aid}'", "actedOnBehalfOf")

    for aid, activity in activities.items():
        where = f"activity '{aid}'"
        check(activity.get("used"), entities, "entity", where, "used")
        check(activity.get("wasAssociatedWith"), agents, "agent", where, "wasAssociatedWith")
        check(activity.get("wasInformedBy"), activities, "activity", where, "wasInformedBy")
        for qa in activity.get("qualifiedAssociation") or []:
            check(qa.get("agent"), agents, "agent", where, "qualifiedAssociation.agent")
            check(qa.get("hadPlan"), entities, "entity", where, "qualifiedAssociation.hadPlan")
        start, end = parse_time(activity.get("startedAtTime")), parse_time(activity.get("endedAtTime"))
        if start and end and start > end:
            errors.append(f"{where}: startedAtTime is after endedAtTime")
    return errors


def collect(paths: list[Path]) -> tuple[list[Path], int]:
    files, missing = [], 0
    for p in paths:
        if p.is_dir():
            files.extend(sorted(p.glob("*.md")))
        elif p.is_file():
            files.append(p)
        else:
            print(f"ERROR {p}: not found")
            missing += 1
    return files, missing


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("paths", nargs="+", type=Path, help="Markdown files or directories (non-recursive)")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    validator = Draft202012Validator(
        json.loads(SCHEMA_PATH.read_text(encoding="utf-8")), format_checker=format_checker)
    focus_files: dict[str, Path] = {}
    agent_categories: dict[str, tuple[str, Path]] = {}
    files, failed = collect(args.paths)
    valid = skipped = 0

    for md in files:
        try:
            doc = read_front_matter(md)
        except (ValueError, yaml.YAMLError) as exc:
            print(f"ERROR {md}: {exc}")
            failed += 1
            continue
        if doc is None:
            print(f"SKIP  {md}: no front matter")
            skipped += 1
            continue
        if isinstance(doc, dict) and "focus" not in doc and "id" in doc:
            print(f"SKIP  {md}: legacy metadata-schema.json front matter (not PROV)")
            skipped += 1
            continue

        errors = [f"{'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}"
                  for e in validator.iter_errors(doc)]
        if isinstance(doc, dict):
            errors += graph_errors(doc, md)
            focus = doc.get("focus")
            if isinstance(focus, str) and focus in focus_files:
                errors.append(f"focus id '{focus}' is also used by {focus_files[focus]}")
            elif isinstance(focus, str):
                focus_files[focus] = md
            for agent in doc.get("agents") or []:
                if not isinstance(agent, dict) or not isinstance(agent.get("stakeholder_category"), str):
                    continue
                aid, category = agent.get("id"), agent["stakeholder_category"]
                previous = agent_categories.setdefault(aid, (category, md))
                if previous[0] != category:
                    errors.append(f"agent '{aid}' has stakeholder_category '{category}' "
                                  f"but '{previous[0]}' in {previous[1]}")
        if errors:
            failed += 1
            print(f"ERROR {md}")
            for err in errors:
                print(f"      - {err}")
        else:
            valid += 1
            print(f"OK    {md}")

    print(f"\n{valid} valid, {failed} with errors, {skipped} skipped")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
