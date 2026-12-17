---
# Eksempel på sidefil (sidecar) etter DF-profilen: metadata-schema.df.json.
# I bruk ligger filen ved siden av originalen, i
# background/annet/input/helsereformutvalget-nou202620260012000ddddocx.metadata.md,
# og inneholder bare denne frontmatteren.
# Verdiene er hentet fra dagens metadata for NOU 2026: 12. Tidspunktene for konvertering
# og katalogisering er illustrasjoner.
#
# Øverste nivå beskriver originaldokumentet slik det er lagret i repoet (fokusentiteten).
id: ANNET-033
type: report
title: "Én helsetjeneste"
alternative: "NOU 2026: 12"
identifier:
  - "NOU 2026: 12"
abstract: "Utredning fra Helsereformutvalget om hvordan helse- og omsorgstjenestene kan organiseres, styres og finansieres for å møte framtidige behov."
subject:
  - helsereform
  - organisering og styring
  - finansiering
  - digitalisering
language: nb
information_categories:
  - descriptive
  - problem_or_challenge
  - proposal_or_measure
  - recommendation
issued: "2026-11-02"
accessRights: web_published
web_published: true
normative_level: advisory
status: current
metadata_confidence: medium
notes: "issued er satt til avgivelsesdatoen, fordi teksten ikke oppgir en egen publiseringsdato. Beskrivende felt er utledet fra MD-ANNET-033 (se CATALOG-ANNET-033)."
format: docx
localPath: "background/annet/input/helsereformutvalget-nou202620260012000ddddocx.docx"
onlineUrl: "https://www.regjeringen.no/no/dokumenter/nou-2026-12/id3190350/"
onlineStatus: verified
generatedAtTime: "2026-11-02"
qualifiedAttribution:
  - agent: agent-helsereformutvalget
    hadRole: http://purl.org/dc/terms/creator
  - agent: agent-f97e4e16-8911-5146-bf37-820224e34baa
    hadRole: http://purl.org/dc/terms/publisher

# Markdown-konverteringen er bare et arbeidsformat. Den har kun forvaltningsdata.
entities:
  - id: MD-ANNET-033
    format: md
    localPath: "background/annet/markdown/helsereformutvalget-nou202620260012000ddddocx.md"
    wasDerivedFrom:
      - ANNET-033
    wasGeneratedBy: CONVERT-ANNET-033
    generatedAtTime: "2026-11-02T13:05:41Z"

agents:
  - id: agent-helsereformutvalget
    type: http://www.w3.org/ns/prov#Organization
    name: Helsereformutvalget
  - id: agent-f97e4e16-8911-5146-bf37-820224e34baa
    type: http://www.w3.org/ns/prov#Organization
    name: Helse- og omsorgsdepartementet
  - id: agent-788ff7a7-0fe4-5342-b481-42ca53461e0a
    type: http://www.w3.org/ns/prov#SoftwareAgent
    name: Datalab Marker API
  - id: agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4
    type: http://www.w3.org/ns/prov#SoftwareAgent
    name: src/convert_to_markdown.py
  - id: agent-github-copilot
    type: http://www.w3.org/ns/prov#SoftwareAgent
    name: GitHub Copilot

activities:
  - id: CONVERT-ANNET-033
    label: Konvertering til Markdown med Datalab Marker API
    used:
      - ANNET-033
    wasAssociatedWith:
      - agent-788ff7a7-0fe4-5342-b481-42ca53461e0a
      - agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4
    startedAtTime: "2026-11-02T13:04:10Z"
    endedAtTime: "2026-11-02T13:06:02Z"
  - id: CATALOG-ANNET-033
    label: Utledning av beskrivende metadata fra Markdown
    used:
      - MD-ANNET-033
    wasAssociatedWith:
      - agent-github-copilot
    startedAtTime: "2026-11-02T13:10:00Z"
    endedAtTime: "2026-11-02T13:12:30Z"
---
