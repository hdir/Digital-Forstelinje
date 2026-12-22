# PROV-O-basert metadatamodell for kildedokumenter

> **Historisk.** Modellen er erstattet av stammen og DF-profilen i [metadata-stamme-og-applikasjonsprofiler.md](../metadata-stamme-og-applikasjonsprofiler.md). Filen beholdes bare for å lese og konvertere metadata som ennå ikke er migrert. Validatoren for denne modellen er [validate_prov_metadata.py](validate_prov_metadata.py).

Dette er en separat modell for metadata og proveniens for dokumenter i kunnskapslageret. JSON Schema-varianten er [metadata-schema.prov.json](metadata-schema.prov.json). Modellen er tatt i bruk for de 21 katalogiserte dokumentene i `private/markdown` fra 11. desember 2026. Øvrige samlinger er ikke migrert; det eldre Dublin Core-forslaget er uendret.

En foreslått etterfølger, DF-profilen av den felles metadatastammen med sidefiler og originalen som fokusentitet, er beskrevet i [metadata-stamme-og-applikasjonsprofiler.md](../metadata-stamme-og-applikasjonsprofiler.md) og [metadata-schema.df.json](../metadata-schema.df.json).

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
| `Agent.stakeholder_category` | Lokal utvidelse; innspillerkategori. Se [Innspillere og høringssvar](#innspillere-og-høringssvar). |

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

## Innspillere og høringssvar

Kategorien sier hvem innspilleren er. Den settes derfor på agenten, i `Agent.stakeholder_category`, og ikke på dokumentet. Samme agent-ID skal ha samme kategori i alle filer. Da kan kategorien brukes på tvers av samlinger med høringssvar og innspill.

Kategoriene bygger på [categorize-input.md](../../prompts/categorize-input.md). De fire siste kategoriene i tabellen er lagt til, slik at alle innspillere får en kategori.

Vekten lagres ikke i metadataene. Den utledes av kategorien når svarene analyseres. Da kan ikke vekt og kategori komme i strid med hverandre.

| `stakeholder_category` | Kategori | Omfatter | Vekt i analyse | Vanlig kategori på regjeringen.no |
| --- | --- | --- | --- | --- |
| `helsetjeneste` | Virksomheter i helsesektoren | Helseforetak, RHF, private som yter helsetjenester, apotek | Normal | Privat virksomhet, Annen offentlig etat |
| `offentlig_forvaltning` | Direktorater og andre offentlige virksomheter | Offentlige virksomheter som ikke yter helsetjenester, for eksempel Helsedirektoratet, FHI og Datatilsynet | Normal | Annen offentlig etat |
| `forskning_utdanning` | Undervisning og forskning | Universiteter, høyskoler, fagskoler, forskningsinstitutter | Normal | Annen offentlig etat, Privat virksomhet |
| `helsepersonell` | Helsepersonell | Profesjons- og fagforeninger for helsepersonell, og enkeltpersoner som skriver som helsepersonell | Normal | Bruker- og interesseorganisasjon, Privatperson |
| `ideell_organisasjon` | Ideelle organisasjoner | Pasient-, bruker- og pårørendeorganisasjoner, frivillige og ideelle organisasjoner | Normal | Bruker- og interesseorganisasjon, Annen frivillig organisasjon |
| `kommunesektor` | Kommuner og kommunesektor | Kommuner, fylkeskommuner, KS, interkommunale samarbeid | Normal | Kommune, Fylkeskommune |
| `naeringsliv` | Næringsliv og arbeidsgiverorganisasjoner | Leverandører, industri, konsulenter, NHO, Spekter og andre arbeidsgiver- og bransjeorganisasjoner | Normal | Privat virksomhet |
| `privatperson` | Innbyggere og privatpersoner | Enkeltpersoner som ikke skriver som helsepersonell | Normal | Privatperson |
| `anonym` | Anonyme svar | Svar uten identifiserbar avsender | **Redusert** | Ingen egen kategori; avsendernavnet mangler eller er anonymisert |
| `ukjent` | Ikke mulig å kategorisere | Avsendere med for lite informasjon til å velge kategori. Disse kontrolleres manuelt. | Normal | Annen, Ugrupperte svar |

Kategoriene i siste kolonne var de som var i bruk i høringen om NOU 2026: 12 per 14. desember 2026.

Kategorien avsenderen selv valgte på regjeringen.no, er bare et utgangspunkt. Kategorien settes ut fra avsenderens navn og innholdet i svaret. Følgende regler gjelder:

- Et anonymt svar får alltid kategorien `anonym`, også når innholdet tyder på en bestemt avsendertype. Det innholdet tyder på, skrives i `notes`. Hvert anonymt svar får sin egen agent med `type: http://www.w3.org/ns/prov#Agent` og `name: "Anonym (<fokus-ID>)"`, slik at anonyme svar ikke slås sammen til én avsender.
- En privatperson får kategorien `helsepersonell` bare når svaret selv viser det, for eksempel «som fastlege …». Begrunnelsen skrives i `notes`, og usikkerheten i `metadata_confidence`.
- Bruk `prov#Organization` for virksomheter og organisasjoner, `prov#Person` for navngitte enkeltpersoner og `prov#Agent` for anonyme avsendere.
- Felles svar fra flere avsendere får én `creator`-attribusjon per avsender.

### Høringssvar som PROV-graf

At et dokument er et høringssvar på et annet dokument, uttrykkes bare med PROV-O-relasjoner og felt som allerede finnes:

| Forhold | Modellering |
| --- | --- |
| Dokumentet er et høringssvar | `document_type: consultation_response` på fokusentiteten. |
| Svaret er skrevet til et bestemt dokument | Originalen (`ORIG-…`) har `wasGeneratedBy` en aktivitet `SVAR-<fokus-ID>`. Aktiviteten har `used` med dokumentet det svares på og høringen, og `wasAssociatedWith` med avsenderne. |
| Svaret hører til høringen | En entitet for høringen, for eksempel `HORING-NOU-2026-12`, med `onlineUrl` til høringssiden og `hadMember` med originalen. |

Entitetene for dokumentet det svares på og for høringen tas med i hver fil, med samme ID, fordi alle referanser må finnes i samme graf. Svartype, kategorien avsenderen valgte på regjeringen.no, og om avsenderen står på adresselisten, skrives i `notes` på fokusentiteten.

Validatoren krever følgende for dokumenter med `document_type: consultation_response`:

- minst én `creator`-agent med `stakeholder_category`
- en original i `wasDerivedFrom` som er generert av en aktivitet med `used`

Validatoren kontrollerer også at samme agent-ID ikke har ulike kategorier i forskjellige filer.

```yaml
focus: HNOU12-004
entities:
  - id: HNOU12-004
    type: http://www.w3.org/ns/prov#Entity
    metadata:
      title: "Høringssvar fra Datatilsynet – NOU 2026: 12 Én helsetjeneste"
      document_type: consultation_response
      information_categories:
        - stakeholder_view
      issued: "2026-11-11"
      format: md
      localPath: "background/horing-nou-2026-12/markdown/004-datatilsynet.md"
      notes: "Svartype: Med merknad. Kategori på regjeringen.no: Annen offentlig etat. Står på adresselisten. Kategorien offentlig_forvaltning er valgt fordi Datatilsynet er en statlig tilsynsmyndighet."
    qualifiedAttribution:
      - agent: agent-datatilsynet
        hadRole: http://purl.org/dc/terms/creator
    wasDerivedFrom:
      - ORIG-HNOU12-004
  - id: ORIG-HNOU12-004
    type: http://www.w3.org/ns/prov#Entity
    metadata:
      format: pdf
      localPath: "background/horing-nou-2026-12/input/004-datatilsynet.pdf"
      onlineUrl: "https://www.regjeringen.no/no/dokumenter/horing-nou-202612-en-helsetjeneste/id3190689/Download/?vedleggId=623542ad-254b-401e-9e6f-88842b9af0bd"
      onlineStatus: verified
    wasGeneratedBy: SVAR-HNOU12-004
  - id: NOU-2026-12
    type: http://www.w3.org/ns/prov#Entity
    metadata:
      title: "NOU 2026: 12 Én helsetjeneste"
      localPath: "background/annet/markdown/helsereformutvalget-nou202620260012000ddddocx.md"
      onlineUrl: "https://www.regjeringen.no/no/dokumenter/nou-2026-12/id3190350/"
      onlineStatus: verified
  - id: HORING-NOU-2026-12
    type: http://www.w3.org/ns/prov#Entity
    metadata:
      title: "Høring – NOU 2026:12 Én helsetjeneste"
      onlineUrl: "https://www.regjeringen.no/no/dokumenter/horing-nou-202612-en-helsetjeneste/id3190689/"
      onlineStatus: verified
    hadMember:
      - ORIG-HNOU12-004
agents:
  - id: agent-datatilsynet
    type: http://www.w3.org/ns/prov#Organization
    name: Datatilsynet
    stakeholder_category: offentlig_forvaltning
activities:
  - id: SVAR-HNOU12-004
    type: http://www.w3.org/ns/prov#Activity
    label: Utarbeidelse av høringssvar til NOU 2026:12
    used:
      - NOU-2026-12
      - HORING-NOU-2026-12
    wasAssociatedWith:
      - agent-datatilsynet
```

Eksemplet viser bare høringsdelene. Konverteringsaktiviteten og utgiveren er utelatt.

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
