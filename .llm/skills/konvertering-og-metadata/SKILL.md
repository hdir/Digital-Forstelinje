---
name: konvertering-og-metadata
description: "Use when converting one or more source documents to Markdown with this repository's Datalab API converter, including selecting input and output paths, extracting images into a per-document folder, and adding PROV-O YAML metadata using .llm/data/metadata-schema.prov.md and .llm/data/metadata-schema.prov.json. Also use to validate conversion results, image links, and metadata."
---

# Dokumentkonvertering og metadata

Convert requested source documents to Markdown with the repository's existing Datalab converter, retain extracted images in a separate folder for each output Markdown file, and add schema-compliant metadata where the schema allows it.

## Boundaries and safety

- Use the Datalab API only when requested or clearly authorized. Source documents are uploaded to an external service. If a document is marked restricted or secret, or appears to contain sensitive personal or security information, confirm that cloud processing is authorized before upload.
- Never put an API key in this skill, source code, generated Markdown, logs, or command-line arguments. Read it from `DATALAB_API_KEY`. Do not print or echo the value. If it is missing, ask the user to set it in their terminal; do not request secrets through a chat question.
- Some repository scripts may have a fallback key. Do not rely on it: require a non-empty `DATALAB_API_KEY` in the process that runs the converter.
- Do not overwrite existing Markdown or images unless the user requested reconversion or explicitly approved replacement. Inspect existing outputs first and preserve unrelated files.
- Do not invent document facts, publication details, URLs, dates, parties, or normative status. Leave optional fields out when unknown. Use `unknown` only where the schema permits it and the source provides no reasonable basis for identification.

## Workflow

1. Identify the requested source file or collection, output directory, and whether existing results may be replaced. Resolve relative paths from the workspace root and verify each input exists.
2. Read `.llm/data/metadata-schema.prov.md` and `.llm/data/metadata-schema.prov.json`, then inspect the relevant `convert_to_markdown.py` before running it. Check the script's supported formats, argument syntax, default paths, overwrite behavior, image extraction behavior, and environment-variable handling. Prefer the converter closest to the requested input/output area when multiple scripts exist. Do not assume different scripts have the same CLI.
3. If the script does not support the requested inputs, output path, or image extraction requirement, explain the mismatch and use only a compatible existing converter. Do not silently switch to a different API or disable image extraction.
4. For a single file, pass the exact source and requested output directory using that script's documented arguments. For a collection, pass only the requested files or directory; exclude temporary files and unsupported formats. Preserve the converter's sequential/rate-limit behavior. Set `DATALAB_API_KEY` only for the converter process when practical, and clear the temporary environment value afterward. Record the UTC start and end time of the converter command; they become the conversion activity's `startedAtTime` and `endedAtTime`.
5. Confirm the converter completed successfully for each requested document. Do not report skipped or failed files as converted. If a requested output already existed and was skipped, report that and do not claim it was regenerated.
6. For every successful conversion, verify that the Markdown file exists and is non-empty. Check that extracted images are in a separate, document-specific subdirectory beneath the output directory, and that Markdown image links resolve to those files. Report the number of extracted images and any extraction warnings.
7. Add PROV-O YAML front matter to each eligible Markdown file as described below. The metadata scope includes `.md` files under `background/*/markdown` and `private/markdown`. Preserve the converted body and any existing valid metadata. Do not produce duplicate YAML keys or add metadata to files outside the scope. Existing front matter in the legacy `metadata-schema.json` format (top-level `id`, no `focus`) is left unchanged unless the user asks for migration; see [Legacy metadata](#legacy-metadata).
8. Validate with `py .llm\skills\konvertering-og-metadata\scripts\validate_prov_metadata.py <file-or-directory> ...`. It checks `.llm/data/metadata-schema.prov.json` with date, date-time, and URI format checks, plus graph rules from `.llm/data/metadata-schema.prov.md`: `focus` and all relation references resolve, IDs are unique within the graph, activity start is not after end, `localPath` values exist, the focus entity's `localPath` is the Markdown file itself, and focus IDs are unique across the validated files. Validate the whole target directory so ID collisions are detected. Fix every reported error. Recheck that the Markdown body and image references remain intact after front matter is added.
9. Report the output Markdown paths, per-document image-folder paths and counts, metadata uncertainty, skipped/failed files, and any validation issues. Never include the API key in the report.

Exception: `background/horing-nou-2026-12` uses DF profile sidecars instead of front matter. Metadata for each original is in `input/<name>.metadata.md` (`.llm/data/metadata-schema.df.json`), and the Markdown files have no front matter. Use `.llm/prompts/oppdater-horingssvar-nou-2026-12.md` for that collection. Validate it with `py .llm\skills\konvertering-og-metadata\scripts\validate_df_metadata.py background\horing-nou-2026-12\input`.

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

Use [`.llm/data/metadata-schema.prov.md`](../../data/metadata-schema.prov.md) for the graph structure, PROV-O relations, `Entity.metadata` field semantics, date conventions, and graph rules. Use [`.llm/data/metadata-schema.prov.json`](../../data/metadata-schema.prov.json) for structure, controlled vocabularies, and machine-checkable constraints. Read both before creating or changing front matter; do not duplicate their field definitions in this skill. If the two files disagree, report the discrepancy rather than inventing a resolution.

Do not use the legacy `.llm/data/metadata-schema.md`/`.json` for new metadata.

Model each conversion as a small provenance graph:

- **Focus entity** – the Markdown file. `focus` points to it. Put catalogue data (`title`, `abstract`, `subject`, `document_type`, `information_categories`, `accessRights`, `status`, and similar) in its `metadata`, with `format: md` and `localPath` set to the Markdown path relative to the repository root. Link it with `wasGeneratedBy` to the conversion activity and `wasDerivedFrom` to the original entity. Set `generatedAtTime` only when known, for example from the converter run.
- **Original entity** – the source file. Use `ORIG-<focus-id>` with `format`, `localPath` (the input file), and, when known, `onlineUrl`, `onlineStatus`, and `retrievedDate`.
- **Agents** – express creator, contributor, and publisher via `qualifiedAttribution` with `hadRole` `http://purl.org/dc/terms/creator`, `.../contributor`, or `.../publisher`. Never use `creator`/`contributor`/`publisher` metadata fields. Use a PROV class URI as `type` (`prov#Organization`, `prov#Person`, `prov#SoftwareAgent`, or `prov#Agent`).
- **Conversion activity** – `CONVERT-<focus-id>` of type `prov#Activity`. Set `used` to the original entity, `wasAssociatedWith` to the software agents, and `startedAtTime`/`endedAtTime` from the recorded converter run in UTC.

Conventions from the migrated `private/markdown` collection:

- Focus IDs use the collection prefix with the next free number, for example `PRIVATE-022` or `ANNET-030`. Check existing front matter in the collection, including legacy `id` values, before choosing an ID.
- Reuse existing agent IDs for the same agent. Search other files in the collection by `name` first. The Datalab converter run uses `agent-788ff7a7-0fe4-5342-b481-42ca53461e0a` (`Datalab Marker API`) and `agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4` (`src/convert_to_markdown.py`). Create new agent IDs as `agent-<uuid>` only when no matching agent exists.
- Quote all dates and timestamps (for example `issued: "2025-06-15"`). Unquoted YAML dates are parsed as date objects and fail the string type in the schema.
- `issued` is the date of the source content, not the conversion date. Omit it when there is no adequate basis. Do not use meeting dates, draft dates, or file timestamps as `issued`.
- Record sources, assumptions, and uncertainty in `metadata.notes`. Set `metadata_confidence` to reflect the weakest important value.
- For consultation responses and other stakeholder input, set `stakeholder_category` on each creator agent and model the response relation with PROV-O as described in [Innspillere og høringssvar](../../data/metadata-schema.prov.md#innspillere-og-høringssvar): the original is generated by a `SVAR-<focus-id>` activity that `used` the document responded to, and the consultation entity lists the original in `hadMember`. Anonymous responses get category `anonym` and their own `prov#Agent`. Do not store analysis weight; it is derived from the category.
- Avoid YAML anchors and aliases; write each relation explicitly.

## Front matter shape

Omit optional fields when unknown. The example shows the expected structure. Do not copy its document-specific values or reuse its focus ID.

```yaml
---
focus: ANNET-030
entities:
  - id: ANNET-030
    type: http://www.w3.org/ns/prov#Entity
    metadata:
      title: "Nasjonal e-helsestrategi"
      abstract: "Sektorstrategi som setter felles retning, prioriteringer og mål for digitalisering av helse- og omsorgstjenesten fram mot 2030."
      subject:
        - e-helse
        - digitalisering
      language: nb
      document_type: strategy_or_plan
      information_categories:
        - goal_or_outcome
        - recommendation
      accessRights: web_published
      web_published: true
      normative_level: advisory
      status: current
      version: "1.0"
      format: md
      localPath: "background/annet/markdown/Nasjonal e-helsestrategi versjon 1.0-2025.md"
      metadata_confidence: medium
      notes: "Konvertert dokumenttekst angir ikke eksplisitt publiseringsdato; issued er utelatt."
    qualifiedAttribution:
      - agent: agent-c7c96ba3-6438-53b0-9216-2d2f24babce3
        hadRole: http://purl.org/dc/terms/creator
      - agent: agent-c7c96ba3-6438-53b0-9216-2d2f24babce3
        hadRole: http://purl.org/dc/terms/publisher
    wasGeneratedBy: CONVERT-ANNET-030
    wasDerivedFrom:
      - ORIG-ANNET-030
    generatedAtTime: "2026-09-30T10:04:12Z"
  - id: ORIG-ANNET-030
    type: http://www.w3.org/ns/prov#Entity
    metadata:
      format: pdf
      localPath: "background/annet/input/Nasjonal e-helsestrategi versjon 1.0-2025.pdf"
      onlineUrl: "https://www.helsedirektoratet.no/digitalisering-og-e-helse/nasjonal-e-helsestrategi"
      onlineStatus: verified
      retrievedDate: "2026-09-30"
agents:
  - id: agent-c7c96ba3-6438-53b0-9216-2d2f24babce3
    type: http://www.w3.org/ns/prov#Organization
    name: Helsedirektoratet
  - id: agent-788ff7a7-0fe4-5342-b481-42ca53461e0a
    type: http://www.w3.org/ns/prov#SoftwareAgent
    name: Datalab Marker API
  - id: agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4
    type: http://www.w3.org/ns/prov#SoftwareAgent
    name: src/convert_to_markdown.py
activities:
  - id: CONVERT-ANNET-030
    type: http://www.w3.org/ns/prov#Activity
    label: Konverteringskjøring til Markdown med Datalab Marker API
    used:
      - ORIG-ANNET-030
    wasAssociatedWith:
      - agent-788ff7a7-0fe4-5342-b481-42ca53461e0a
      - agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4
    startedAtTime: "2026-09-30T10:02:55Z"
    endedAtTime: "2026-09-30T10:04:40Z"
---
```

## Legacy metadata

Most files outside `private/markdown` still use the legacy `metadata-schema.json` front matter. The validator reports them as `SKIP` (legacy). Do not mix models in one file. When adding a new document to a legacy collection, use the PROV model. Migrate existing legacy front matter only when the user asks. Map fields as follows, keep the original YAML as a backup in a `metadata-old` folder, and note the migration in `metadata.notes`:

- `id` becomes the focus entity `id`.
- `alternative_title` becomes `alternative`; `summary` becomes `abstract`; `topics` becomes `subject`; `access_level` becomes `accessRights`; `publication_date` becomes `issued`; `modified_date` becomes `modified`. Other catalogue fields keep their names in `metadata`.
- `creator`, `contributor`, and `publisher` become `qualifiedAttribution` entries with an agent and role. Record the legacy `agent_type`, `identifier`, and `affiliation` in `notes` when they have no direct counterpart.
- `original_document` becomes the `ORIG-` entity. Map `local_path`, `online_url`, `online_status`, and `retrieved_date` to `localPath`, `onlineUrl`, `onlineStatus`, and `retrievedDate`. Use `source.url` and `source.retrieved_date` when the original fields are missing, and record `source_name` in `notes`.
- A legacy `provenance` record becomes an activity only when it identifies a concrete activity. Record `related_documents` in `notes`.
