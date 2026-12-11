# PROV-O-basert metadatamodell for kildedokumenter

Dette er en separat modell for metadata og proveniens for dokumenter i kunnskapslageret. JSON Schema-varianten er [metadata-schema.prov.json](metadata-schema.prov.json). Modellen er tatt i bruk for de 21 katalogiserte dokumentene i `private/markdown` fra 11. desember 2026. Øvrige samlinger er ikke migrert; det eldre Dublin Core-forslaget er uendret.

## Migrering av private dokumenter

Opprinnelige YAML-metadata er bevart uendret i `private/metadata-old/<dokument-ID>.yaml`. `private/metadata-old/migration.json` kobler sikkerhetskopiene til dokumentstiene og registrerer datogrunnlag, konverteringskjøringer og kontrollsummer. Dokumenttekst, bilder og originalfiler er ikke endret. Arbeidsnotatet `Rapport 2b_V0.8.md`, som mangler katalogmetadata, er ikke migrert.

Datoer er fastsatt etter beste tilgjengelige grunnlag, med kilder og forbehold i `Entity.metadata.notes`:

- `issued` er registrert for fire dokumenter ut fra rapportdato, godkjenning eller datert filnavn. Dette er ikke bekreftede publiseringsdatoer. På Markdown-entiteten gjelder datoen kildeinnholdet, ikke konverteringen. Feltet er utelatt der grunnlaget er utilstrekkelig; møte- og utkastdatoer er ikke automatisk utstedelsesdatoer.
- `retrievedDate` på originalentiteten er et anslag basert på originalfilens lokale opprettelsesdato. Denne kan være en kopieringsdato, ikke første nedlasting. Originalentitetens `metadata_confidence` er derfor `low`.
- `Activity.startedAtTime` og `endedAtTime` kommer fra lokale kjørelogger og avgrenser hele konverteringskommandoen, eventuelt en batch.
- `generatedAtTime` er et anslag fra Markdown-filens lokale opprettelsestid, bare når den ligger innenfor den loggførte kjøringen. For den omdøpte/kopierte `PRIVATE-010` er feltet utelatt fordi genereringstidspunktet til nåværende kopi/versjon er usikkert.

Arkivnavn, eksterne identifikatorer, generelle dokumentrelasjoner og agentdetaljer uten direkte motpart i skjemaet er bevart i `notes` og i sikkerhetskopiene. Innsjekking i Git er ikke det samme som konvertering og er ikke datofestet av denne migreringen.

Modellen følger PROV-O sine hovedbegreper: `Entity`, `Agent` og `Activity`. PROV-O modellerer arbeid som skjer over tid som en `Activity`; «event» er derfor ikke en egen toppnivåklasse her. Modellens JSON er en praktisk grafrepresentasjon og er ikke JSON-LD/RDF uten en separat, definert serialiseringsmapping. PROV-navnene og relasjonene er brukt direkte der det passer.

## Grafstruktur

- `entities` inneholder dokumentet som beskrives, originaldokumenter, kildeentiteter og andre versjoner/representasjoner.
- `focus` peker på entiteten som er hovedobjektet for den aktuelle metadataregistreringen.
- `agents` inneholder personer, organisasjoner eller programvare som har ansvar eller deltar.
- `activities` beskriver aktiviteter som brukte eller produserte entiteter, og agentene som var knyttet til aktiviteten.
- `metadata` på en entitet er valgfritt. En entitet trenger bare `id` og PROV-O `type`; bibliografiske og lokale katalogdata kan utelates.

Bruk stabile ID-er på alle objekter. ID-er kan være lokale i én fil, men URI-er anbefales når grafen skal kobles eller eksporteres på tvers av systemer. Alle relasjonsverdier er ID-referanser til tilsvarende objekt i grafen.

## PROV-O-relasjoner

| Modellfelt | PROV-O-betydning |
| --- | --- |
| `Entity.wasAttributedTo` | `prov:wasAttributedTo`; agent ansvarlig for entiteten, når rolle ikke må skilles. |
| `Entity.qualifiedAttribution[].agent` | `prov:agent` i en kvalifisert `prov:Attribution`; agenten som tilskrives entiteten. |
| `Entity.qualifiedAttribution[].hadRole` | `prov:hadRole`; for eksempel `http://purl.org/dc/terms/creator`, `.../contributor` eller `.../publisher`. Dette uttrykker creator som en form for attribution, ikke som et separat rotfelt. |
| `Entity.wasGeneratedBy` | `prov:wasGeneratedBy`; aktiviteten som produserte entiteten. |
| `Entity.generatedAtTime` | `prov:generatedAtTime`; tidspunkt entiteten ble generert. |
| `Entity.wasDerivedFrom` | `prov:wasDerivedFrom`; generell avledning fra en annen entitet. |
| `Entity.hadPrimarySource`, `wasQuotedFrom`, `wasRevisionOf` | Mer presise PROV-O-relasjoner for primærkilde, sitat og revisjon. |
| `Entity.alternateOf`, `specializationOf` | Relasjoner mellom alternative representasjoner eller en mer spesifikk versjon og en mer generell entitet. |
| `Entity.wasInvalidatedBy`, `invalidatedAtTime` | Aktiviteten/tidspunktet som avsluttet entitetens gyldighet eller eksistens i den aktuelle modellen. |
| `Entity.hadMember` | Medlemskap i en entitet brukt som PROV-samling. |
| `Activity.used` | `prov:used`; entiteter aktiviteten brukte. |
| `Activity.wasAssociatedWith` | `prov:wasAssociatedWith`; agent knyttet til aktiviteten. |
| `Activity.qualifiedAssociation` | Kvalifisert assosiasjon med agent, eventuell rolle og plan. |
| `Activity.wasInformedBy` | `prov:wasInformedBy`; avhengighet mellom aktiviteter. |
| `Activity.startedAtTime`, `endedAtTime` | Aktivitetens start og slutt. |
| `Agent.actedOnBehalfOf` | `prov:actedOnBehalfOf`; delegert ansvar. |

Bruk enten direkte relasjoner som `wasAttributedTo`/`wasAssociatedWith` når rolleopplysninger ikke trengs, eller de kvalifiserte variantene når rolle er viktig. Ikke registrer samme relasjon dobbelt uten en konkret grunn. `qualifiedAttribution` uttrykker dermed creator, contributor eller publisher gjennom rollen og agentreferansen.

## Dokumentmetadata

Metadata ligger under `Entity.metadata`, og alle feltene der er valgfrie. Dette skiller beskrivende katalogdata fra PROV-relasjonene. Dokumenttype, informasjonssamlinger, tilgang, normativ status og Hdir-klassifikasjoner er lokale utvidelser, ikke PROV-O-termer.

| `Entity.metadata` | Betydning / mapping |
| --- | --- |
| `title`, `alternative`, `abstract`, `subject`, `language` | DCMI Terms: `dcterms:title`, `alternative`, `abstract`, `subject`, `language`. |
| `issued`, `modified` | `dcterms:issued` og `dcterms:modified`; bibliografiske datoer, ikke nødvendigvis aktivitetstid. |
| `format`, `onlineUrl`, `localPath`, `retrievedDate`, `onlineStatus` | Lokal beskrivelse av fil/representasjon og hentestatus. Bruk egne entiteter for originaldokumenter og avledede representasjoner. |
| `document_type`, `information_categories`, `accessRights`, `web_published`, `normative_level`, `status`, `version`, `metadata_confidence`, `notes`, `hdir` | Lokale katalogfelt. |

`creator`, `contributor` og `publisher` er ikke egne metadatafelt. De uttrykkes som attributter fra entiteten til en agent, med rollen angitt i `qualifiedAttribution[].hadRole`. For eksempel er `http://purl.org/dc/terms/creator` rollen for dokumentets opphavsperson.

## Eksempel

```yaml
focus: DF-0001
entities:
  - id: DF-0001
    type: http://www.w3.org/ns/prov#Entity
    metadata:
      title: Eksempel på dokumenttittel
      document_type: guidance
      information_categories:
        - recommendation
      language: nb
      issued: "2019-06-15"
      format: md
      status: current
    wasGeneratedBy: activity-convert-1
    qualifiedAttribution:
      - agent: org-hdir
        hadRole: http://purl.org/dc/terms/creator
      - agent: org-hdir
        hadRole: http://purl.org/dc/terms/publisher
    wasDerivedFrom:
      - ORIG-DF-0001
  - id: ORIG-DF-0001
    type: http://www.w3.org/ns/prov#Entity
    metadata:
      format: pdf
      onlineUrl: https://example.org/report.pdf
      localPath: background/example/input/report.pdf
      retrievedDate: "2026-09-18"
agents:
  - id: org-hdir
    type: http://www.w3.org/ns/prov#Organization
    name: Helsedirektoratet
  - id: converter
    type: http://www.w3.org/ns/prov#SoftwareAgent
    name: Markdown-konverterer
activities:
  - id: activity-convert-1
    type: http://www.w3.org/ns/prov#Activity
    label: Konvertering av PDF til Markdown
    activityType: https://example.org/activity/pdf-to-markdown
    used:
      - ORIG-DF-0001
    wasAssociatedWith:
      - converter
    startedAtTime: "2026-09-18T10:30:00Z"
    endedAtTime: "2026-09-18T10:35:00Z"
```

In this example, the Markdown document is an entity generated by the conversion activity and derived from the PDF entity. The organization is attributed as creator and publisher; the converter is associated with the activity. The date the PDF was retrieved is metadata about that source entity, not the time the conversion activity occurred.

## Begrensninger og validering

JSON Schema kan validere objektenes form, men kan ikke alene kontrollere at `focus` og relasjonsreferanser peker på definerte ID-er, at ID-er er unike på tvers av objektlister, eller at aktivitetens start ikke følger etter slutt. Slike grafregler må valideres separat. Formatkontroll må være slått på for dato- og URI-formatene.

Modellen er en applikasjonsprofil, ikke hele PROV-DM/PROV-O. Den inkluderer ikke alle PROV-relasjoner, Bundles/proveniens om proveniens, alle påvirkningsrelasjoner eller alle kvalifiserte relasjonstyper. Utvid modellen bare når kunnskapslagerets faktiske proveniensbehov tilsier det.
