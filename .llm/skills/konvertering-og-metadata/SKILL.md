---
name: konvertering-og-metadata
description: "Use when converting one or more source documents to Markdown with this repository's Datalab API converter, including selecting input and output paths, extracting images into a per-document folder, and describing each original in a DF-profile metadata sidecar (input/<name>.metadata.md) using .llm/data/metadata-stamme-og-applikasjonsprofiler.md and .llm/data/metadata-schema.df.json. Also use to validate conversion results, image links, and metadata, and to migrate old PROV or legacy front matter to DF sidecars."
---

# Dokumentkonvertering og metadata

Convert requested source documents to Markdown with the repository's existing Datalab converter, retain extracted images in a separate folder for each output Markdown file, and describe each original document in a metadata sidecar that follows the DF profile of the shared metadata core (stamme).

## Boundaries and safety

- Use the Datalab API only when requested or clearly authorized. Source documents are uploaded to an external service. If a document is marked restricted or secret, or appears to contain sensitive personal or security information, confirm that cloud processing is authorized before upload.
- Never put an API key in this skill, source code, generated Markdown, logs, or command-line arguments. Read it from `DATALAB_API_KEY`. Do not print or echo the value. If it is missing, ask the user to set it in their terminal; do not request secrets through a chat question.
- Some repository scripts may have a fallback key. Do not rely on it: require a non-empty `DATALAB_API_KEY` in the process that runs the converter.
- Do not overwrite existing Markdown or images unless the user requested reconversion or explicitly approved replacement. Inspect existing outputs first and preserve unrelated files.
- Do not invent document facts, publication details, URLs, dates, parties, or normative status. Leave optional fields out when unknown. Use `unknown` only where the schema permits it and the source provides no reasonable basis for identification.

## Workflow

1. Identify the requested source file or collection, output directory, and whether existing results may be replaced. Resolve relative paths from the workspace root and verify each input exists.
2. Read the DF profile in `.llm/data/metadata-stamme-og-applikasjonsprofiler.md` (sections 2 and 4), `.llm/data/metadata-schema.df.json`, the example sidecar `.llm/data/metadata-schema.df.eksempel.md`, and the process description `docs/business/konvertering-og-metadata-prosess.md`. Then inspect the relevant `convert_to_markdown.py` before running it. Check the script's supported formats, argument syntax, default paths, overwrite behavior, image extraction behavior, and environment-variable handling. Prefer the converter closest to the requested input/output area when multiple scripts exist. Do not assume different scripts have the same CLI.
3. If the script does not support the requested inputs, output path, or image extraction requirement, explain the mismatch and use only a compatible existing converter. Do not silently switch to a different API or disable image extraction.
4. For a single file, pass the exact source and requested output directory using that script's documented arguments. For a collection, pass only the requested files or directory; exclude temporary files, `*.metadata.md` sidecars, and unsupported formats. Preserve the converter's sequential/rate-limit behavior. Set `DATALAB_API_KEY` only for the converter process when practical, and clear the temporary environment value afterward. Record the UTC start and end time of the converter command; they become the conversion activity's `startedAtTime` and `endedAtTime`.
5. Confirm the converter completed successfully for each requested document. Do not report skipped or failed files as converted. If a requested output already existed and was skipped, report that and do not claim it was regenerated.
6. For every successful conversion, verify that the Markdown file exists and is non-empty. Check that extracted images are in a separate, document-specific subdirectory beneath the output directory, and that Markdown image links resolve to those files. Report the number of extracted images and any extraction warnings.
7. Create or update the sidecar `<collection>/input/<name>.metadata.md` next to each original, where `<name>` is the original's file name without extension and the Markdown file is `<collection>/markdown/<name>.md`. The sidecar contains only YAML front matter. The Markdown conversion gets no front matter; if a reconversion wrote front matter, remove it. Derive descriptive values from the Markdown, but record them on the original as described below. On reconversion, update only `MD-<id>` and `CONVERT-<id>` and keep the `id`. If the collection still has old front matter in `markdown/`, ask the user whether to migrate the collection first; see [Migrating old metadata](#migrating-old-metadata).
8. Validate with `py .llm\skills\konvertering-og-metadata\scripts\validate_df_metadata.py <sidecar-or-directory> ...`. It checks `.llm/data/metadata-schema.df.json` with date, date-time, and URI format checks, plus the profile rules JSON Schema cannot express: references resolve, `localPath` values exist and the focus `localPath` is the original next to the sidecar with the same name, the same agent is not in both `wasAttributedTo` and `qualifiedAttribution`, record ids are unique across the repository, shared agents and activities are identical in all files, Markdown files have no front matter, every original in `input/` has one sidecar, every Markdown file in `markdown/` is described once, and consultation-response rules. Validate the collection's `input` directory so collection checks run. Fix every reported error. Recheck that the Markdown body and image references remain intact.
9. Report the output Markdown paths, sidecar paths, per-document image-folder paths and counts, metadata uncertainty, skipped/failed files, and any validation issues. Never include the API key in the report.

For the consultation collection `background/horing-nou-2026-12`, follow `.llm/prompts/oppdater-horingssvar-nou-2026-12.md`; its sidecars are generated by `src/build_horing_metadata.py`.

## Converter invocation

Inspect the selected script's `argparse` configuration before building the command. Repository scripts may accept a positional list of files, positional input/output directories, or named options such as `--file` and `--output-dir`. On Windows, invoke Python with the `py` launcher rather than assuming `python.exe` is on `PATH`.

For PowerShell on Windows, use the `py` launcher:

```powershell
$ErrorActionPreference = 'Stop'
try {
  $env:DATALAB_API_KEY = '<set locally; do not commit or print>'
  py 'src\convert_to_markdown.py' `
    'C:\Git\Digital-Forstelinje\background\annet\input\Nasjonal e-helsestrategi versjon 1.0-2025.pdf' `
    'C:\Git\Digital-Forstelinje\background\annet\input\Vedlegg 1 Helsenorge veikart.pdf' `
    --output-dir 'C:\Git\Digital-Forstelinje\background\annet\markdown'
  if ($LASTEXITCODE -ne 0) { throw "Converter exited with code $LASTEXITCODE" }
} finally {
  Remove-Item Env:DATALAB_API_KEY -ErrorAction SilentlyContinue
}
```

The converter accepts one or more source paths as positional arguments and uses `--output-dir` for the destination. Replace the example files and destination with the user's requested paths. Do not add `--overwrite` unless the user asked to reconvert or approved replacing existing output.

Do not paste a real key into this skill or save it in a workspace settings file. If a run fails, report the converter's safe error details without exposing request headers or credentials.

## Metadata rules

Use [metadata-stamme-og-applikasjonsprofiler.md](../../data/metadata-stamme-og-applikasjonsprofiler.md) for field semantics, attribution, identifiers, version handling, and consultation rules. Use [metadata-schema.df.json](../../data/metadata-schema.df.json) for structure, controlled vocabularies, and machine-checkable constraints. Do not duplicate their field definitions in this skill. If they disagree, report the discrepancy rather than inventing a resolution. Old schemas in `.llm/data/historikk/` are only for reading unmigrated metadata.

The metadata describes the original document. The Markdown file is only a working format. Each sidecar is a small provenance graph:

- **Focus (top level)** – the original as stored in the repository. Put all descriptive and management fields here: `id`, `type` (document type), `title`, `abstract`, `subject`, `language`, `information_categories`, `issued`, `identifier`, `version`, `accessRights`, `web_published`, `normative_level`, `status`, `metadata_confidence`, `notes`, and the file fields `format`, `localPath` (the original in `input/`), `onlineUrl`, `onlineStatus`. `generatedAtTime` is when the copy was retrieved to the repository.
- **Markdown entity** – `MD-<id>` in `entities`, with only `format: md`, `localPath`, `generatedAtTime`, `wasDerivedFrom: [<id>]`, and `wasGeneratedBy: CONVERT-<id>`.
- **Conversion activity** – `CONVERT-<id>` in `activities`, with `used: [<id>]`, `wasAssociatedWith` the software agents, and `startedAtTime`/`endedAtTime` from the recorded converter run in UTC.
- **Cataloguing activity (optional)** – `CATALOG-<id>`, `used: [MD-<id>]`, associated with the agent that derived the descriptive metadata, for example `agent-github-copilot`.
- **Attribution** – use `qualifiedAttribution` with `hadRole` `http://purl.org/dc/terms/creator`, `.../contributor`, or `.../publisher` when the role is known and relevant; use `wasAttributedTo` (agent ids) when it is not. Never list the same agent in both. There are no `creator`/`contributor`/`publisher` fields.
- **Agents** – `type` is the PROV class URI (`http://www.w3.org/ns/prov#Organization`, `#Person`, `#SoftwareAgent`, or `#Agent`). Do not put a PROV class in `type` on entities or activities.

Conventions:

- `id` is the repository's internal id for the stored copy: the collection prefix with the next free number, for example `ANNET-034`. Check existing sidecars and old front matter in the collection before choosing. Identifiers published by the source (NOU number, case number, ISBN, DOI) go in `identifier`, not `notes`.
- Reuse existing agent ids for the same agent, and copy the agent object exactly, since the validator requires identical definitions. Search sidecars by `name` first. The Datalab converter run uses `agent-788ff7a7-0fe4-5342-b481-42ca53461e0a` (`Datalab Marker API`) and `agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4` (`src/convert_to_markdown.py`). Create new agent ids as `agent-<uuid>` only when no matching agent exists.
- Quote all dates and timestamps (for example `issued: "2025-06-15"`). Unquoted YAML dates are parsed as date objects and fail the string type in the schema.
- `issued` is the date of the source content, not the conversion date. Omit it when there is no adequate basis. Do not use meeting dates, draft dates, or file timestamps as `issued`.
- Record sources, assumptions, and uncertainty in `notes`. Set `metadata_confidence` to reflect the weakest important value.
- For consultation responses and other stakeholder input, follow [Innspillere og høringssvar](../../data/metadata-stamme-og-applikasjonsprofiler.md#innspillere-og-høringssvar): `stakeholder_category` on each creator agent, `type: consultation_response`, and `wasGeneratedBy: SVAR-<id>`, an activity that `used` the document responded to and the consultation. The consultation entity lists the response in `hadMember`. Do not store analysis weight.
- A new version of the original from the source gets a new original file, a new sidecar with a new `id`, and `wasRevisionOf` the previous record; set the previous record's `status: superseded`.
- Avoid YAML anchors and aliases; write each relation explicitly.

## Sidecar shape

Use [metadata-schema.df.eksempel.md](../../data/metadata-schema.df.eksempel.md) as the structural template. Omit optional fields when unknown. Do not copy its document-specific values or reuse its ids. The sidecar has front matter only:

```yaml
---
id: ANNET-034
type: strategy_or_plan
title: "Nasjonal e-helsestrategi"
language: nb
information_categories:
  - goal_or_outcome
accessRights: web_published
metadata_confidence: medium
format: pdf
localPath: "background/annet/input/Nasjonal e-helsestrategi versjon 1.0-2025.pdf"
qualifiedAttribution:
  - agent: agent-c7c96ba3-6438-53b0-9216-2d2f24babce3
    hadRole: http://purl.org/dc/terms/creator
entities:
  - id: MD-ANNET-034
    format: md
    localPath: "background/annet/markdown/Nasjonal e-helsestrategi versjon 1.0-2025.md"
    wasDerivedFrom:
      - ANNET-034
    wasGeneratedBy: CONVERT-ANNET-034
    generatedAtTime: "2026-09-30T10:04:12Z"
agents:
  - id: agent-c7c96ba3-6438-53b0-9216-2d2f24babce3
    type: http://www.w3.org/ns/prov#Organization
    name: Helsedirektoratet
  # plus the two converter agents listed above
activities:
  - id: CONVERT-ANNET-034
    label: Konvertering til Markdown med Datalab Marker API
    used:
      - ANNET-034
    wasAssociatedWith:
      - agent-788ff7a7-0fe4-5342-b481-42ca53461e0a
      - agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4
    startedAtTime: "2026-09-30T10:02:55Z"
    endedAtTime: "2026-09-30T10:04:40Z"
---
```

## Migrating old metadata

Migrate only when the user asks. Migrate a whole collection at a time so the collection checks pass. Keep the old YAML as a backup (for example in `private/metadata-old`), remove the front matter from the Markdown files, and note the migration in `notes`. The old schemas and the PROV validator are kept in `.llm/data/historikk/` during the transition; check PROV records before migrating with `py .llm\data\historikk\validate_prov_metadata.py <file-or-directory>`.

**PROV front matter** (`focus` plus `entities[].metadata`, Markdown as focus; used in `private/markdown`) → DF sidecar:

- The focus id becomes the sidecar `id`. Its `metadata.*` fields move to the top level; `document_type` becomes `type`.
- Merge `ORIG-<id>` into the top level: its `format`, `localPath`, `onlineUrl`, and `onlineStatus` replace the Markdown values, and `retrievedDate` becomes `generatedAtTime`. If the original had `wasGeneratedBy` (for example `SVAR-…`), move it to the top level. Replace references to `ORIG-<id>` (in `used`, `hadMember`) with `<id>`.
- Move `qualifiedAttribution` to the top level unchanged.
- The old Markdown focus becomes `MD-<id>` with only `format`, `localPath`, `generatedAtTime`, `wasDerivedFrom: [<id>]`, and `wasGeneratedBy: CONVERT-<id>`.
- Remove `focus`, `metadata` wrappers, `type: …prov#Entity`/`prov#Activity` on entities and activities, and the `hdir.*` fields. External identifiers in `notes` move to `identifier`.

**Legacy flat front matter** (top-level `id`, no `focus`; `.llm/data/historikk/metadata-schema.json`, used in most `background/*/markdown` files) → DF sidecar: keep `id`; map `alternative_title` → `alternative`, `summary` → `abstract`, `topics` → `subject`, `access_level` → `accessRights`, `publication_date` → `issued`, `modified_date` → `modified`, `document_type` → `type`; `creator`/`contributor`/`publisher` → `qualifiedAttribution` with agents; `original_document` (`local_path`, `online_url`, `online_status`, `retrieved_date`) → top-level `localPath`, `onlineUrl`, `onlineStatus`, `generatedAtTime`. Record unmapped values such as `source_name`, `related_documents`, or agent affiliations in `notes`. Add `MD-<id>`; add `CONVERT-<id>` and `wasGeneratedBy` only when the conversion run is known.
