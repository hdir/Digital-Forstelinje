"""Write DF-profile metadata sidecars for the collected consultation responses.

Combines <collection>/manifest.json (collection facts), <collection>/conversion-log.json
(conversion times) and <collection>/klassifisering.json (judgement fields: sender type,
stakeholder category, title, abstract, subject, language) into one sidecar per original,
<collection>/input/<name>.metadata.md, following .llm/data/metadata-schema.df.json. The original
is the focus entity; the Markdown conversion is the entity MD-<id>. Also writes a sidecar for the
hearing itself (HORING-NOU-2026-12, hadMember all responses), removes any front matter from the
Markdown files, and writes <collection>/oversikt.md, a table of all responses.

Usage:
    py src/build_horing_metadata.py
"""

import json
import re
import sys
import uuid
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
COLLECTION = REPO_ROOT / "background" / "horing-nou-2026-12"
INPUT_DIR = COLLECTION / "input"
MARKDOWN_DIR = COLLECTION / "markdown"
PREFIX = "HNOU12"
NOU_RECORD = "ANNET-033"
PROV = "http://www.w3.org/ns/prov#"
CREATOR = "http://purl.org/dc/terms/creator"
PUBLISHER = "http://purl.org/dc/terms/publisher"
AGENT_NAMESPACE = uuid.uuid5(uuid.NAMESPACE_URL, "https://github.com/hdir/Digital-Forstelinje/agent")
HOD = {"id": "agent-f97e4e16-8911-5146-bf37-820224e34baa", "type": PROV + "Organization",
       "name": "Helse- og omsorgsdepartementet"}
CONVERTERS = [
    {"id": "agent-788ff7a7-0fe4-5342-b481-42ca53461e0a", "type": PROV + "SoftwareAgent", "name": "Datalab Marker API"},
    {"id": "agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4", "type": PROV + "SoftwareAgent",
     "name": "src/convert_to_markdown.py"},
]
CATALOGER = {"id": "agent-github-copilot", "type": PROV + "SoftwareAgent", "name": "GitHub Copilot"}
FRONT_MATTER = re.compile(r"\A---\r?\n.*?\r?\n---\r?\n", re.S)


def agent_id(key: str) -> str:
    return f"agent-{uuid.uuid5(AGENT_NAMESPACE, key.casefold())}"


def sender_agent(record: dict, number: str, judgement: dict) -> dict:
    if judgement["stakeholder_category"] == "anonym":
        return {"id": agent_id(f"anonym:{record['uid']}"), "type": PROV + "Agent",
                "name": f"Anonym ({number})", "stakeholder_category": "anonym"}
    name = judgement.get("name") or record["sender"]
    return {"id": agent_id(name), "type": PROV + judgement["agent_type"],
            "name": name, "stakeholder_category": judgement["stakeholder_category"]}


def response_id(record: dict, index: int = 1) -> str:
    number = f"{PREFIX}-{record['number']:03d}"
    return number if index == 1 else f"{number}-{index}"


def notes(record: dict, document: dict, judgement: dict, index: int, focus: str) -> str:
    lines = [
        f"Svartype: {record.get('response_type') or 'ikke oppgitt'}.",
        f"Kategori på regjeringen.no: {record.get('registered_category') or 'ikke oppgitt'}.",
        "Står på adresselisten." if record.get("on_address_list") else "Står ikke på adresselisten.",
        f"Kategori: {judgement['category_basis']}",
    ]
    if judgement.get("name") and judgement["name"] != record["sender"]:
        lines.append(f"Avsendernavn på regjeringen.no: «{record['sender']}».")
    if len(record["documents"]) > 1:
        lines.append(f"Dokument {index} av {len(record['documents'])} i samme høringssvar "
                     f"(svar nr. {record['number']:03d}).")
    if not record.get("date"):
        lines.append("Svaret er publisert som direkte fil uten svarside; dato er ikke oppgitt.")
    lines.append(f"Originalen er vedlegget «{document['original_name']}»." if document["kind"] == "attachment"
                 else "Originalen er svarteksten fra svarsiden, lagret som HTML med overskrift og svarinformasjon.")
    lines.append(f"SHA-256: {document['sha256']}.")
    lines.append(f"Tittel, sammendrag, emneord og innspillerkategori er utledet med språkmodell fra MD-{focus} "
                 f"(se CATALOG-{focus}).")
    return " ".join(lines)


def response_sidecar(record: dict, document: dict, index: int, manifest: dict, judgement: dict,
                     log: dict) -> tuple[Path, dict]:
    number = response_id(record)
    focus = response_id(record, index)
    original = REPO_ROOT / document["localPath"]
    markdown = MARKDOWN_DIR / f"{original.stem}.md"
    described = judgement["documents"][original.name]
    sender = sender_agent(record, number, judgement)
    run = log[original.name]

    data = {
        "id": focus,
        "type": "consultation_response",
        "title": described["title"],
        "abstract": described["abstract"],
        "subject": described["subject"],
        "language": described["language"],
        "information_categories": described["information_categories"],
    }
    if record.get("date"):
        data["issued"] = record["date"]
    data |= {
        "accessRights": "web_published",
        "web_published": True,
        "status": "current",
        "metadata_confidence": judgement["metadata_confidence"],
        "notes": notes(record, document, judgement, index, focus),
        "format": document["format"] if document["format"] in {"pdf", "docx", "pptx", "xlsx", "html", "epub"} else "other",
        "localPath": document["localPath"],
        "onlineUrl": document["onlineUrl"],
        "onlineStatus": "verified",
        "generatedAtTime": document["retrievedDate"],
        "qualifiedAttribution": [{"agent": sender["id"], "hadRole": CREATOR},
                                 {"agent": HOD["id"], "hadRole": PUBLISHER}],
        "wasGeneratedBy": f"SVAR-{number}",
        "entities": [{
            "id": f"MD-{focus}",
            "format": "md",
            "localPath": markdown.relative_to(REPO_ROOT).as_posix(),
            "wasDerivedFrom": [focus],
            "wasGeneratedBy": f"CONVERT-{focus}",
            "generatedAtTime": run["endedAtTime"],
        }],
        "agents": [sender, HOD, *CONVERTERS, CATALOGER],
        "activities": [
            {"id": f"SVAR-{number}",
             "label": f"Utarbeidelse av høringssvar til {manifest['hearing']['responds_to']['title']}",
             "used": [NOU_RECORD, manifest["hearing"]["id"]],
             "wasAssociatedWith": [sender["id"]]},
            {"id": f"CONVERT-{focus}",
             "label": "Konvertering til Markdown med Datalab Marker API",
             "used": [focus],
             "wasAssociatedWith": [agent["id"] for agent in CONVERTERS],
             "startedAtTime": run["startedAtTime"], "endedAtTime": run["endedAtTime"]},
            {"id": f"CATALOG-{focus}",
             "label": "Utledning av beskrivende metadata og innspillerkategori fra Markdown",
             "used": [f"MD-{focus}"],
             "wasAssociatedWith": [CATALOGER["id"]]},
        ],
    }
    return INPUT_DIR / f"{original.stem}.metadata.md", data


def hearing_sidecar(manifest: dict, members: list[str]) -> tuple[Path, dict]:
    hearing = manifest["hearing"]
    empty = [f"{r['number']:03d} {r['sender']}" for r in manifest["responses"] if r.get("status") == "no_content"]
    note = (f"Høringsfrist: {hearing['deadline']}. Høringen gjelder {hearing['responds_to']['title']} "
            f"({NOU_RECORD}); svarene viser til den gjennom aktiviteten SVAR-<svar-ID>. "
            f"hadMember lister alle innsamlede originaler. Sist kontrollert: {manifest['last_checked']}.")
    if empty:
        note += f" Svar uten innhold, uten egen post: {', '.join(empty)}."
    data = {
        "id": hearing["id"],
        "type": "other",
        "title": hearing["title"],
        "abstract": (f"Høringssiden til Helse- og omsorgsdepartementet for {hearing['responds_to']['title']}, "
                     "med høringsbrev, adresseliste og publiserte høringssvar."),
        "subject": ["høring", "høringssvar", "helsereform"],
        "language": "nb",
        "information_categories": ["descriptive"],
        "accessRights": "web_published",
        "web_published": True,
        "status": "current",
        "metadata_confidence": "high",
        "notes": note,
        "format": "html",
        "onlineUrl": hearing["url"],
        "onlineStatus": "verified",
        "qualifiedAttribution": [{"agent": HOD["id"], "hadRole": CREATOR},
                                 {"agent": HOD["id"], "hadRole": PUBLISHER}],
        "hadMember": members,
        "agents": [HOD],
    }
    return INPUT_DIR / "horing-nou-2026-12.metadata.md", data


def write_sidecar(path: Path, data: dict) -> None:
    front = yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100)
    path.write_text(f"---\n{front}---\n", encoding="utf-8")


def strip_front_matter(markdown: Path) -> None:
    text = markdown.read_text(encoding="utf-8")
    body = FRONT_MATTER.sub("", text, count=1)
    if body != text:
        markdown.write_text(body.lstrip(), encoding="utf-8")


def overview(manifest: dict, judgements: dict) -> str:
    responses = manifest["responses"]
    counts: dict[str, int] = {}
    for record in responses:
        category = (judgements.get(f"{record['number']:03d}") or {}).get("stakeholder_category", "uten innhold")
        counts[category] = counts.get(category, 0) + 1
    lines = [
        f"# Høringssvar – {manifest['hearing']['responds_to']['title']}",
        "",
        f"Høringsside: <{manifest['hearing']['url']}>. Høringsfrist: {manifest['hearing']['deadline']}. "
        f"Sist kontrollert: {manifest['last_checked']}.",
        "",
        "Filen genereres av `src/build_horing_metadata.py` fra `manifest.json` og `klassifisering.json`. "
        "Originalene ligger i `input/`, med metadata i en sidefil `input/<navn>.metadata.md` etter "
        "DF-profilen (`.llm/data/metadata-schema.df.json`). Markdown uten metadata ligger i `markdown/`. "
        "Høringen har sin egen sidefil, `input/horing-nou-2026-12.metadata.md`.",
        "",
        "Oppdatering med nye svar: bruk prompten `.llm/prompts/oppdater-horingssvar-nou-2026-12.md`.",
        "",
        f"Antall svar: {len(responses)}. Fordeling på innspillerkategori: "
        + ", ".join(f"{name} {count}" for name, count in sorted(counts.items(), key=lambda item: -item[1])) + ".",
        "",
        "| Nr. | Avsender | Kategori | Kategori på regjeringen.no | Dato | Svartype | Dokumenter |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for record in responses:
        judgement = judgements.get(f"{record['number']:03d}") or {}
        documents = ", ".join(
            f"[{Path(d['localPath']).suffix.lstrip('.')}](markdown/{Path(d['localPath']).stem}.md) "
            f"([metadata](input/{Path(d['localPath']).stem}.metadata.md))"
            for d in record["documents"]) or "ingen innhold"
        lines.append(f"| {record['number']:03d} | {judgement.get('name') or record['sender']} | "
                     f"{judgement.get('stakeholder_category', '–')} | {record.get('registered_category') or '–'} | "
                     f"{record.get('date') or '–'} | {record.get('response_type') or '–'} | {documents} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    manifest = json.loads((COLLECTION / "manifest.json").read_text(encoding="utf-8"))
    log = json.loads((COLLECTION / "conversion-log.json").read_text(encoding="utf-8"))
    judgements = json.loads((COLLECTION / "klassifisering.json").read_text(encoding="utf-8"))
    members, missing = [], 0
    for record in manifest["responses"]:
        for index, document in enumerate(record["documents"], start=1):
            name = Path(document["localPath"]).name
            judgement = judgements.get(f"{record['number']:03d}")
            if not judgement or name not in judgement["documents"] or not (log.get(name) or {}).get("markdown"):
                print(f"  SKIP {name}: mangler klassifisering eller konvertering")
                missing += 1
                continue
            path, data = response_sidecar(record, document, index, manifest, judgement, log)
            write_sidecar(path, data)
            strip_front_matter(REPO_ROOT / data["entities"][0]["localPath"])
            members.append(data["id"])
    write_sidecar(*hearing_sidecar(manifest, members))
    (COLLECTION / "oversikt.md").write_text(overview(manifest, judgements), encoding="utf-8")
    print(f"Skrev sidefiler for {len(members)} dokumenter og høringen; {missing} hoppet over")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
