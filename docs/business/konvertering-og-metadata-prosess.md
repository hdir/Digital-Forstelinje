---
title: Konvertering og metadata
---

## Prosess for konvertering og metadata

To make input documents more AI friendly it is usefull to convert input documents fraom DOCX, PDF etc to markdown. It can also be useful when maintaining a source repository containing a large document base to include some metadata about provenance of the different documents in the repo. This prosess describe one way to convert requested source documents to Markdown with a script using Datalab converter or Datalab API, retain extracted images in a separate folder for each output Markdown file, and add schema-compliant metadata as YAML front matter in a sidecar file for each original document.

![Konvertering og metadata prosess](konvertering-og-metadata-prosess.drawio)  

## Metadata handling with sidecar files

The metadata describes the **original document**, not the Markdown conversion. The Markdown file is only a working format that makes the content easy to process, and it can be regenerated at any time. All metadata is therefore stored as YAML front matter in a separate **sidecar file**, and the Markdown conversion has no front matter.

The metadata follows the Digital førstelinje profile of the shared metadata core. See [metadata-stamme-og-applikasjonsprofiler.md](https://github.com/hdir/Digital-Forstelinje/blob/main/.llm/data/metadata-stamme-og-applikasjonsprofiler.md), the JSON Schema [metadata-schema.df.json](https://github.com/hdir/Digital-Forstelinje/blob/main/.llm/data/metadata-schema.df.json), the same schema in YAML [metadata-schema.df.yaml](https://github.com/hdir/Digital-Forstelinje/blob/main/.llm/data/metadata-schema.df.yaml) and the example [metadata-schema.df.eksempel.md](https://github.com/hdir/Digital-Forstelinje/blob/main/.llm/data/metadata-schema.df.eksempel.md).

### File layout

Each original document has one sidecar file. The sidecar is stored next to the original in `input/`:

```text
background/<collection>/
  input/<name>.<ext>                    original document (PDF, DOCX, ...)
  input/<name>.metadata.md              sidecar: YAML front matter only
  markdown/<name>.md                    Markdown conversion, no front matter
  markdown/<name>/                      images extracted from the conversion
```

`<name>` is the original's file name without its extension. The converter uses the same name for the Markdown file, so the original, the sidecar and the conversion share one name. Example: `input/rapport.docx`, `input/rapport.metadata.md` and `markdown/rapport.md`.

- The sidecar lies next to the original, because the metadata describes the original. The converter only reads PDF, DOCX, PPTX, XLSX, EPUB and HTML files from `input/`, so the sidecar is never converted. It is also kept out of `markdown/`, where tools that read all `*.md` files would mistake it for a converted document.
- The `.metadata.md` suffix marks the file as a sidecar. Tools find sidecars with the pattern `*.metadata.md`.
- File names without extension must be unique within `input/`. For example, `rapport.pdf` and `rapport.docx` cannot both be stored there, because they would share both the sidecar and the Markdown file.
- If the original or the Markdown file is renamed, rename the sidecar and update `localPath` in the same change. The internal `id` does not change.
- If the original is only available online and is not stored in the repository, the sidecar is still placed in `input/`, with a name chosen for the document. The record then has `onlineUrl` instead of `localPath`.

The sidecar points to the original and to the Markdown file with `localPath`.

### What the sidecar contains

- **The original document (top level).** The internal `id`, any business identifiers published by the source (`identifier`, for example a NOU number, case number, ISBN or DOI), the source's `version`, and all descriptive metadata: title, abstract, subject, document type, information categories, language, dates, access rights, status, normative level, confidence and notes. It also contains the original file's format, local path and online URL, and when the copy was retrieved (`generatedAtTime`). Creator and publisher are agents with a role in `qualifiedAttribution`.
- **The Markdown conversion (`MD-<id>`).** Only what is needed to manage it: format, local path, when it was generated, and links to the original (`wasDerivedFrom`) and to the conversion activity (`wasGeneratedBy`).
- **Activities.** `CONVERT-<id>` records the conversion: the original it used, the converter tools and the start and end times. The optional `CATALOG-<id>` records that the descriptive metadata was derived from the Markdown file, and by which agent.

### Procedure

1. **Collect the original.** Store it in `input/`. Choose the next free `id` in the collection and create the sidecar `input/<name>.metadata.md` next to it. Record the original's format, local path, online URL and retrieval date.
2. **Convert to Markdown.** Run the converter and record its start and end times in UTC. Check the Markdown file and the extracted images. Add `MD-<id>` and `CONVERT-<id>` to the sidecar. Do not add front matter to the Markdown file.
3. **Describe the original.** Read the Markdown file and fill in the descriptive metadata at the top level of the sidecar, because it describes the original document. Add business identifiers only when the source publishes them, and do not invent missing values. Record the method and any uncertainty in `notes` and `metadata_confidence`, and optionally add `CATALOG-<id>`.
4. **Validate.** Validate the sidecar against `metadata-schema.df.json`, with format checking enabled. Also check the rules JSON Schema cannot express: all `localPath` values exist, references resolve, IDs are unique across the repository, every original in `input/` has exactly one sidecar with the same name, the focus entity's `localPath` is the original next to the sidecar, and every Markdown file is described by exactly one sidecar.
5. **Quality assurance.** Review the metadata and the Markdown together, and correct the sidecar where needed.

### New versions

- **Reconversion of the same original** (new converter or processing method): overwrite the Markdown file, and update `MD-<id>` and `CONVERT-<id>` in the sidecar. The descriptive metadata is kept, because it describes the original. Earlier conversions remain in the Git history.
- **New version of the original from the source:** store the new original under a new file name, and create its sidecar with a new `id`, `wasRevisionOf` pointing to the previous record, and the new `version` or `modified` date. Set `status: superseded` on the previous record.

The validator (`.llm/skills/konvertering-og-metadata/scripts/validate_df_metadata.py`) and the `konvertering-og-metadata` skill use this procedure. `background/horing-nou-2026-12` is migrated. Other collections still have their metadata as front matter in the Markdown files, either in the older PROV model (`private/markdown`) or the older flat schema. Migrate a whole collection at a time, as described in the skill. The old schemas and the PROV validator are kept in `.llm/data/historikk/` until migration is complete.
