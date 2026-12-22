"""Collect published consultation responses from a regjeringen.no hearing.

Downloads attachments and text-only responses to <collection>/input and records
sender, category, date, response type and file provenance in <collection>/manifest.json.
Already collected responses and attachments are never re-downloaded or renamed, so
the script can be re-run to pick up newly published responses.

Usage:
    py src/fetch_horingssvar.py [--dry-run]

Options:
    --dry-run   Check the hearing page and report which responses/documents would
                be collected, without downloading files or writing input/ or
                manifest.json. Network requests are still made to inspect the
                published responses.

Without --dry-run, the script downloads new response documents to
background/horing-nou-2026-12/input/ and updates manifest.json. Existing
documents are left unchanged; re-running the script checks for newly published
responses.
"""

import argparse
import datetime as dt
import hashlib
import html
import json
import re
import sys
import time
import unicodedata
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

REPO_ROOT = Path(__file__).resolve().parents[1]
HEARING = {
    "id": "HORING-NOU-2026-12",
    "title": "Høring – NOU 2026:12 Én helsetjeneste",
    "url": "https://www.regjeringen.no/no/dokumenter/horing-nou-202612-en-helsetjeneste/id3190689/",
    "deadline": "2027-02-02",
    "responds_to": {
        "id": "NOU-2026-12",
        "title": "NOU 2026: 12 Én helsetjeneste",
        "url": "https://www.regjeringen.no/no/dokumenter/nou-2026-12/id3190350/",
        "localPath": "background/annet/markdown/helsereformutvalget-nou202620260012000ddddocx.md",
    },
}
COLLECTION = REPO_ROOT / "background" / "horing-nou-2026-12"
MANIFEST = COLLECTION / "manifest.json"
INPUT_DIR = COLLECTION / "input"
USER_AGENT = "Digital-Forstelinje kunnskapslager (Helsedirektoratet)"
REQUEST_DELAY = 1.0
MIN_TEXT_LENGTH = 40

session = requests.Session()
session.headers["User-Agent"] = USER_AGENT


def get(url: str) -> requests.Response:
    for attempt in range(6):
        response = session.get(url, timeout=60)
        if response.status_code < 500 and response.status_code != 429:
            break
        retry_after = response.headers.get("Retry-After", "")
        time.sleep(int(retry_after) if retry_after.isdigit() else 15 * (attempt + 1))
    time.sleep(REQUEST_DELAY)
    return response


def slugify(value: str, max_length: int = 60) -> str:
    value = value.lower().replace("æ", "ae").replace("ø", "o").replace("å", "a")
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value[:max_length].rstrip("-") or "svar"


def normalize_name(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip().casefold()


def clean_sender(listed_name: str) -> tuple[str, str | None]:
    name = re.sub(r"\s*\((?:PDF|DOCX?|ODT)[^)]*\)\s*$", "", listed_name, flags=re.I).strip()
    match = re.search(r"\s*\((uten merknader?)\)\s*$", name, flags=re.I)
    if match:
        return name[:match.start()].strip(), "Uten merknad"
    return name, None


def list_responses() -> list[dict]:
    found, page = {}, 1
    while True:
        response = get(f"{HEARING['url']}?showSvar=true&page={page}&isFilterOpen=true")
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        items = soup.select("ul[data-horingssvar-list] > li[id]")
        new = [li for li in items if li["id"] not in found]
        for li in new:
            link = li.find("a")
            href = link.get("href", "") if link else ""
            listed_name = li.get_text(" ", strip=True)
            sender, listed_type = clean_sender(listed_name)
            found[li["id"]] = {
                "uid": li["id"],
                "sender": sender,
                "listed_name": listed_name,
                "registered_category": li.get("data-instans") or None,
                "listed_response_type": listed_type,
                "direct_file_url": None if href.startswith("?") else urljoin(HEARING["url"], href),
            }
        if not new:
            return list(found.values())
        page += 1


def address_list() -> set[str]:
    response = get(HEARING["url"])
    response.raise_for_status()
    box = BeautifulSoup(response.text, "html.parser").select_one("#horingsinstanser")
    if box is None:
        return set()
    return {normalize_name(p.get_text(" ", strip=True)) for p in box.select("p") if p.get_text(strip=True)}


def response_details(uid: str) -> dict:
    page_url = f"{HEARING['url']}?uid={uid}"
    response = get(page_url)
    if response.status_code != 200:
        return {"page_url": page_url, "error": f"HTTP {response.status_code}"}
    soup = BeautifulSoup(response.text, "html.parser")
    answer = soup.select_one(".hearing-answer")
    heading = soup.select_one("h1")
    details = {"page_url": page_url, "heading": heading.get_text(" ", strip=True) if heading else None}
    if answer is None:
        return details | {"error": "no .hearing-answer element"}

    stamp = answer.select_one(".hearing-answer-timestamp")
    match = re.search(r"(\d{2})\.(\d{2})\.(\d{4})", stamp.get_text() if stamp else "")
    details["date"] = f"{match[3]}-{match[2]}-{match[1]}" if match else None
    for div in answer.find_all("div", recursive=False):
        label = div.find("strong")
        if label and "Svartype" in label.get_text():
            details["response_type"] = div.get_text(" ", strip=True).split(":", 1)[-1].strip() or None

    body = answer.select_one(".article-body")
    ingress = answer.select_one(".article-ingress")
    parts = [str(el) for el in (ingress, body) if el is not None and el.get_text(strip=True)]
    text = " ".join(BeautifulSoup("".join(parts), "html.parser").get_text(" ", strip=True).split())
    details["body_html"] = "".join(parts) if len(text) >= MIN_TEXT_LENGTH else None
    details["attachments"] = [
        {"vedleggId": re.search(r"vedleggId=([^&]+)", a["href"])[1],
         "original_name": a.get_text(" ", strip=True),
         "url": urljoin(HEARING["url"], a["href"])}
        for a in answer.select("a[href*='vedleggId=']")
    ]
    return details


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text_document(record: dict, body_html: str) -> str:
    title = html.escape(f"Høringssvar fra {record['sender']}")
    meta = html.escape(f"{HEARING['title']}. Dato: {record.get('date') or 'ukjent'}. "
                       f"Svartype: {record.get('response_type') or 'ukjent'}.")
    return (f'<!DOCTYPE html>\n<html lang="no">\n<head><meta charset="utf-8"><title>{title}</title></head>\n'
            f"<body>\n<h1>{title}</h1>\n<p>{meta}</p>\n{body_html}\n</body>\n</html>\n")


def next_file_name(record: dict, extension: str) -> str:
    used = {Path(d["localPath"]).stem for d in record["documents"]}
    stem = f"{record['number']:03d}-{slugify(record['sender'])}"
    candidate, index = stem, 2
    while candidate in used:
        candidate, index = f"{stem}-{index}", index + 1
    return candidate + extension


def collect(dry_run: bool) -> int:
    manifest = (json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists()
                else {"hearing": HEARING, "responses": []})
    records = {r["uid"]: r for r in manifest["responses"]}
    listed = list_responses()
    instances = address_list()
    today = dt.date.today().isoformat()
    print(f"Listed {len(listed)} responses; {len(records)} already in manifest")

    added = new_docs = errors = 0
    for item in listed:
        record = records.get(item["uid"])
        if record is None:
            record = item | {
                "number": max((r["number"] for r in records.values()), default=0) + 1,
                "first_seen": today,
                "documents": [],
            }
            records[item["uid"]] = record
            manifest["responses"].append(record)
            added += 1
        record["on_address_list"] = normalize_name(record["sender"]) in instances

        if item["direct_file_url"]:
            file_name = Path(item["direct_file_url"].split("?", 1)[0]).name
            details = {"page_url": item["direct_file_url"], "date": None,
                       "response_type": item["listed_response_type"], "body_html": None,
                       "attachments": [{"vedleggId": file_name, "original_name": file_name,
                                        "url": item["direct_file_url"]}]}
        else:
            details = response_details(item["uid"])
        record["page_url"] = details["page_url"]
        if "error" in details:
            record["status"] = f"error: {details['error']}"
            print(f"  ERROR {record['number']:03d} {record['sender']}: {details['error']}")
            errors += 1
            continue
        record["date"] = details.get("date")
        record["response_type"] = details.get("response_type") or item["listed_response_type"]

        sources = [("attachment", a) for a in details["attachments"]]
        if details["body_html"]:
            sources.append(("text", {"vedleggId": None, "original_name": None, "url": details["page_url"]}))
        known = {(d["kind"], d.get("vedleggId")) for d in record["documents"]}
        for kind, source in sources:
            if (kind, source["vedleggId"]) in known:
                continue
            extension = ".html" if kind == "text" else Path(source["original_name"]).suffix.lower() or ".pdf"
            local = INPUT_DIR / next_file_name(record, extension)
            print(f"  {'would add' if dry_run else 'add'} {local.name}")
            if dry_run:
                continue
            INPUT_DIR.mkdir(parents=True, exist_ok=True)
            if kind == "text":
                local.write_text(text_document(record, details["body_html"]), encoding="utf-8")
            else:
                download = get(source["url"])
                if download.status_code != 200 or not download.content:
                    print(f"  ERROR download {source['original_name']}: HTTP {download.status_code}")
                    errors += 1
                    continue
                local.write_bytes(download.content)
            record["documents"].append({
                "kind": kind,
                "vedleggId": source["vedleggId"],
                "original_name": source["original_name"],
                "onlineUrl": source["url"],
                "localPath": local.relative_to(REPO_ROOT).as_posix(),
                "format": extension.lstrip("."),
                "sha256": sha256(local),
                "retrievedDate": today,
            })
            new_docs += 1
        record["status"] = "collected" if record["documents"] or dry_run else "no_content"

    if not dry_run:
        COLLECTION.mkdir(parents=True, exist_ok=True)
        manifest["responses"].sort(key=lambda r: r["number"])
        manifest["last_checked"] = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
        MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\nNew responses: {added}  New documents: {new_docs}  Errors: {errors}")
    return 1 if errors else 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--dry-run", action="store_true", help="list what would be collected without writing")
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    return collect(parser.parse_args().dry_run)


if __name__ == "__main__":
    sys.exit(main())
