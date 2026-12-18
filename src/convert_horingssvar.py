"""Convert collected consultation responses that have no Markdown yet.

Runs src/convert_to_markdown.py once per file in <collection>/input without a matching
<collection>/markdown/<stem>.md and records UTC start/end per file in
<collection>/conversion-log.json, which build_horing_metadata.py uses for the PROV
conversion activity.

Usage:
    py src/convert_horingssvar.py
"""

import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
COLLECTION = REPO_ROOT / "background" / "horing-nou-2026-12"
INPUT_DIR = COLLECTION / "input"
OUTPUT_DIR = COLLECTION / "markdown"
LOG = COLLECTION / "conversion-log.json"
CONVERTIBLE = {".pdf", ".docx", ".pptx", ".xlsx", ".epub", ".html"}


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    log = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    failed = converted = 0
    for source in sorted(INPUT_DIR.iterdir()):
        markdown = OUTPUT_DIR / f"{source.stem}.md"
        if not source.is_file() or source.suffix.lower() not in CONVERTIBLE or markdown.exists():
            continue
        started = now()
        subprocess.run([sys.executable, str(REPO_ROOT / "src" / "convert_to_markdown.py"), str(source),
                        "--output-dir", str(OUTPUT_DIR)],
                       cwd=REPO_ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
        # convert_to_markdown.py always exits 0, so success is judged by the output file.
        ok = markdown.exists()
        log[source.name] = {"startedAtTime": started, "endedAtTime": now(),
                            "markdown": markdown.relative_to(REPO_ROOT).as_posix() if ok else None}
        LOG.write_text(json.dumps(log, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  {source.name}: {'OK' if ok else 'FEILET'}", flush=True)
        converted += ok
        failed += not ok
    print(f"Konvertert: {converted}  Feilet: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
