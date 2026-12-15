"""Write PROV-O front matter for converted consultation responses.

Combines <collection>/manifest.json (collection facts), <collection>/conversion-log.json
(conversion times) and <collection>/klassifisering.json (judgement fields: sender type,
stakeholder category, title, abstract, subject, language) into YAML front matter on each
Markdown file in <collection>/markdown. Existing front matter is replaced; the body is kept.
Also writes <collection>/oversikt.md, a table of all responses.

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
PREFIX = "HNOU12"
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
FRONT_MATTER = re.compile(r"\A---\r?\n.*?\r?\n---\r?\n", re.S)


def agent_id(key: str) -> str:
    return f"agent-{uuid.uuid5(AGENT_NAMESPACE, key.casefold())}"


def sender_agent(record: dict, focus: str, judgement: dict) -> dict:
    if judgement["stakeholder_category"] == "anonym":
        return {"id": agent_id(f"anonym:{record['uid']}"), "type": PROV + "Agent",
                "name": f"Anonym ({focus})", "stakeholder_category": "anonym"}
    name = judgement.get("name") or record["sender"]
    return {"id": agent_id(name), "type": PROV + judgement["agent_type"],
            "name": name, "stakeholder_category": judgement["stakeholder_category"]}


def notes(record: dict, judgement: dict, index: int, total: int) -> str:
    lines = [
        f"Svartype: {record.get('response_type') or 'ikke oppgitt'}.",
        f"Kategori på regjeringen.no: {record.get('registered_category') or 'ikke oppgitt'}.",
        "Står på adresselisten." if record.get("on_address_list") else "Står ikke på adresselisten.",
        f"Kategori: {judgement['category_basis']}",
    ]
    if judgement.get("name") and judgement["name"] != record["sender"]:
        lines.append(f"Avsendernavn på regjeringen.no: «{record['sender']}».")
    if total > 1:
        lines.append(f"Dokument {index} av {total} i samme høringssvar (svar nr. {record['number']:03d}).")
    if not record.get("date"):
        lines.append("Svaret er publisert som direkte fil uten svarside; dato er ikke oppgitt.")
    return " ".join(lines)


def hearing_entities(manifest: dict, members: list[str]) -> list[dict]:
    hearing, nou = manifest["hearing"], manifest["hearing"]["responds_to"]
    return [
        {"id": nou["id"], "type": PROV + "Entity",
         "metadata": {"title": nou["title"], "localPath": nou["localPath"], "onlineUrl": nou["url"],
                      "onlineStatus": "verified"}},
        {"id": hearing["id"], "type": PROV + "Entity",
         "metadata": {"title": hearing["title"], "onlineUrl": hearing["url"], "onlineStatus": "verified"},
         "hadMember": members},
    ]


def build(record: dict, document: dict, index: int, manifest: dict, judgement: dict, log: dict) -> tuple[Path, dict]:
    number = f"{PREFIX}-{record['number']:03d}"
    focus = number if index == 1 else f"{number}-{index}"
    origin = f"ORIG-{focus}"
    original = REPO_ROOT / document["localPath"]
    markdown = COLLECTION / "markdown" / f"{original.stem}.md"
    doc_judgement = judgement["documents"][original.name]
    sender = sender_agent(record, number, judgement)
    run = log[original.name]
    origins = [f"ORIG-{number}" if i == 1 else f"ORIG-{number}-{i}" for i in range(1, len(record["documents"]) + 1)]

    metadata = {
        "title": doc_judgement["title"],
        "document_type": "consultation_response",
        "information_categories": doc_judgement["information_categories"],
        "language": doc_judgement["language"],
        "abstract": doc_judgement["abstract"],
        "subject": doc_judgement["subject"],
        "accessRights": "web_published",
        "web_published": True,
        "status": "current",
        "metadata_confidence": judgement["metadata_confidence"],
        "format": "md",
        "localPath": markdown.relative_to(REPO_ROOT).as_posix(),
        "notes": notes(record, judgement, index, len(record["documents"])),
    }
    if record.get("date"):
        metadata = {**metadata, "issued": record["date"]}

    original_metadata = {
        "format": document["format"] if document["format"] in {"pdf", "docx", "html"} else "other",
        "localPath": document["localPath"],
        "onlineUrl": document["onlineUrl"],
        "onlineStatus": "verified",
        "retrievedDate": document["retrievedDate"],
        "notes": (f"Vedlegg «{document['original_name']}». SHA-256: {document['sha256']}."
                  if document["kind"] == "attachment" else
                  f"Svartekst fra svarsiden, lagret som HTML med overskrift og svarinformasjon. "
                  f"SHA-256: {document['sha256']}."),
    }
    graph = {
        "focus": focus,
        "entities": [
            {"id": focus, "type": PROV + "Entity", "metadata": metadata,
             "qualifiedAttribution": [{"agent": sender["id"], "hadRole": CREATOR},
                                      {"agent": HOD["id"], "hadRole": PUBLISHER}],
             "wasGeneratedBy": f"CONVERT-{focus}",
             "wasDerivedFrom": [origin]},
            {"id": origin, "type": PROV + "Entity", "metadata": original_metadata,
             "wasGeneratedBy": f"SVAR-{number}"},
            *hearing_entities(manifest, origins[index - 1:index]),
        ],
        "agents": [sender, HOD, *CONVERTERS],
        "activities": [
            {"id": f"SVAR-{number}", "type": PROV + "Activity",
             "label": f"Utarbeidelse av høringssvar til {manifest['hearing']['responds_to']['title']}",
             "used": [manifest["hearing"]["responds_to"]["id"], manifest["hearing"]["id"]],
             "wasAssociatedWith": [sender["id"]]},
            {"id": f"CONVERT-{focus}", "type": PROV + "Activity",
             "label": "Konvertering til Markdown med Datalab Marker API",
             "used": [origin],
             "wasAssociatedWith": [agent["id"] for agent in CONVERTERS],
             "startedAtTime": run["startedAtTime"], "endedAtTime": run["endedAtTime"]},
        ],
    }
    return markdown, graph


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
        "Originalene ligger i `input/`, og Markdown med PROV-metadata ligger i `markdown/`.",
        "",
        "Oppdatering med nye svar: bruk prompten `.llm/prompts/oppdater-horingssvar-nou-2026-12.md`, eller kjør "
        "`py src/fetch_horingssvar.py` og `py src/convert_horingssvar.py`, klassifiser nye svar i "
        "`klassifisering.json` og kjør `py src/build_horing_metadata.py`. Valider til slutt med "
        "`py .llm/skills/konvertering-og-metadata/scripts/validate_prov_metadata.py background/horing-nou-2026-12/markdown`.",
        "",
        f"Antall svar: {len(responses)}. Fordeling på innspillerkategori: "
        + ", ".join(f"{name} {count}" for name, count in sorted(counts.items(), key=lambda item: -item[1])) + ".",
        "",
        "| Nr. | Avsender | Kategori | Kategori på regjeringen.no | Dato | Svartype | Dokumenter |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for record in responses:
        judgement = judgements.get(f"{record['number']:03d}") or {}
        sender = record["sender"]
        documents = ", ".join(
            f"[{Path(d['localPath']).suffix.lstrip('.')}](markdown/{Path(d['localPath']).stem}.md)"
            for d in record["documents"]) or "ingen innhold"
        lines.append(f"| {record['number']:03d} | {sender} | {judgement.get('stakeholder_category', '–')} | "
                     f"{record.get('registered_category') or '–'} | {record.get('date') or '–'} | "
                     f"{record.get('response_type') or '–'} | {documents} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    manifest = json.loads((COLLECTION / "manifest.json").read_text(encoding="utf-8"))
    log = json.loads((COLLECTION / "conversion-log.json").read_text(encoding="utf-8"))
    judgements = json.loads((COLLECTION / "klassifisering.json").read_text(encoding="utf-8"))
    written = missing = 0
    for record in manifest["responses"]:
        for index, document in enumerate(record["documents"], start=1):
            name = Path(document["localPath"]).name
            judgement = judgements.get(f"{record['number']:03d}")
            if not judgement or name not in judgement["documents"] or not (log.get(name) or {}).get("markdown"):
                print(f"  SKIP {name}: mangler klassifisering eller konvertering")
                missing += 1
                continue
            markdown, graph = build(record, document, index, manifest, judgement, log)
            body = FRONT_MATTER.sub("", markdown.read_text(encoding="utf-8"), count=1)
            front = yaml.safe_dump(graph, sort_keys=False, allow_unicode=True, width=100)
            markdown.write_text(f"---\n{front}---\n\n{body.lstrip()}", encoding="utf-8")
            written += 1
    (COLLECTION / "oversikt.md").write_text(overview(manifest, judgements), encoding="utf-8")
    print(f"Skrev metadata for {written} dokumenter; {missing} hoppet over")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
