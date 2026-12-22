# Forslag til Dublin Core-basert metadataskjema

> **Historisk.** Forslaget ble ikke tatt i bruk. Det er erstattet av stammen og DF-profilen i [metadata-stamme-og-applikasjonsprofiler.md](../metadata-stamme-og-applikasjonsprofiler.md).

Dette notatet beskriver [metadata-schema.forslag.json](metadata-schema.forslag.json), både for brukere av [Digital førstelinjes eksisterende skjema](metadata-schema.json) og for brukere av [architecture-collectors skjema](https://github.com/xivind/architecture-collector/blob/main/konfigurasjon/metadata-schema.json).

Forslaget er en lokal applikasjonsprofil: det bruker navn og betydninger fra [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) der de passer, men beholder lokale krav, kodeverdier og utvidelser. Det er ikke JSON-LD eller RDF; navnene alene gir ikke en maskinlesbar RDF-mapping.

## Fra Digital førstelinje

De fleste feltene og reglene er beholdt, men flere feltnavn er endret til DCMI-termer. Eksisterende metadata må derfor migreres; gamle feltnavn avvises av skjemaet.

| Eksisterende felt | Forslag | DCMI-term og merknad |
| --- | --- | --- |
| `id` | `identifier` | `dcterms:identifier`; samme stabile lokale ID. |
| `alternative_title` | `alternative` | `dcterms:alternative`. |
| `document_type` | `type` | `dcterms:type`; de lokale dokumenttypekodene er beholdt, ikke DCMI Type Vocabulary. |
| `summary` | `abstract` | `dcterms:abstract`; kort, nøytral oppsummering. |
| `topics` | `subject` | `dcterms:subject`; fortsatt frie eller kontrollerte emneord. |
| `publication_date` | `issued` | `dcterms:issued`; første publiserings- eller utstedelsesdato slik den eksisterende modellen definerer det. |
| `modified_date` | `modified` | `dcterms:modified`; siste faglige eller redaksjonelle endring. |
| `access_level` | `accessRights` | `dcterms:accessRights`; samme lokale verdier og regel mot `web_published`. |
| `related_documents` | `relation` | `dcterms:relation`; fortsatt en liste med ID-er uten angitt relasjonstype. |

`title`, `creator`, `contributor`, `publisher` og `language` beholder navn og typer. `creator` er fortsatt en påkrevd liste med agentobjekter; `publisher` er fortsatt ett valgfritt agentobjekt. `source` er fortsatt et lokalt, strukturert objekt: `source.url` eller `source.source_identifier` kan identifisere en `dcterms:source`, men hele objektet er ikke i seg selv en direkte RDF-representasjon av termen.

Feltene `information_categories`, `web_published`, `original_document`, `normative_level`, `status`, `version`, `metadata_confidence` og `notes` er lokale utvidelser. `provenance` er fortsatt den lokale FHIR-inspirerte aktivitetsmodellen, ikke `dcterms:provenance`. Agent- og proveniensstrukturene, kodeverdiene og de øvrige begrensningene er uendret.

## Fra architecture-collector

Flere feltnavn er nå like, men verdier, påkrevdhet og detaljer i betydningen er fortsatt forskjellige. Tabellen er en overgangsveiledning, ikke en implementert konvertering.

| architecture-collector | Forslag | Overgang |
| --- | --- | --- |
| `title` | `title` | Samme felt. |
| `description` | `abstract` | Begge beskriver innholdet, men collector krever også relevans og norsk tekst. Vurder innholdet; `abstract` er valgfritt og er en kort, nøytral oppsummering. |
| `type` | `type` | Samme navn, men ulike lukkede vokabularer. Begrepene må mappes med vurdering; en entydig mapping for alle verdier er ikke gitt. |
| `domain` | `hdir.kj-domain` | Valgfri liste med samme form for begreps-ID-er. Medlemskap i collectores `domene` må sjekkes separat. |
| `dimension` | `hdir.eif-dimension` | Valgfri liste; de fire EIF-verdiene er de samme. Tom liste må utelates. |
| `subject` | `subject` | Samme navn, men forslaget tillater frie strenger og sjekker ikke fasett eller ID mot collectores vokabular. |
| `wasAttributedTo` | `publisher`, eventuelt `creator` | Collector bruker vanligvis utgiver; ikke anta at utgiver også er forfatter. Agentobjekter krever `name` og `agent_type`; ID kan bevares i `identifier`. `creator` er påkrevd og må vurderes separat. |
| `issued` | `issued` | Begge gjelder utstedelse, men collector angir datoen for den aktuelle versjonen, mens forslaget beholder første publiseringsdato. Kontroller kilden før overføring. |
| `hadPrimarySource` | `source` | En URL kan lagres i `source.url`. Fritekst om opphav kan bevares i `notes`; ingen direkte feltmapping er garantert. |
| `generatedAtTime` | Ingen direkte motpart | `source.retrieved_date` eller `original_document.retrieved_date` kan brukes når det faktisk er en hentedato. En kjent aktivitet kan dokumenteres i `provenance` med identifisert agent; ikke anta at en dato alene oppfyller kravene. |
| `wasDerivedFrom` | `relation`, eventuelt `provenance` | `relation` bevarer en relasjon, men ikke dens type. Proveniens krever en kjent aktivitet og agent; en referanse alene er ikke nok. |
| `wasRevisionOf` | `relation`, eventuelt `provenance` | `relation` bevarer ikke at relasjonen gjelder revisjon. En proveniensentitet med `role: revision` krever en kjent aktivitet og agent. |
| `invalidatedAtTime` | Ingen direkte motpart | Datoen kan bevares i `notes`; `status: superseded` angir status, ikke dato. |

Forslaget krever dessuten `identifier`, `information_categories`, `creator`, `language`, `accessRights`, `web_published`, `normative_level`, `status` og `metadata_confidence`. Disse kan ikke generelt utledes fra collector-feltene. Skjemaet har heller ingen separate profiler for `kilde` og `egen`; det er avgrenset til kildedokumenter i Markdown.

De lokale dokumenttypene er grovere enn collectores vokabular. For eksempel kan nasjonale veiledere og faglige retningslinjer ofte klassifiseres som `guidance`, men opprinnelig type går da tapt med mindre den bevares, for eksempel i `notes`. Normerende status uttrykkes separat i `normative_level` og må vurderes ut fra kilden.

## Valgfri Hdir-modul

```yaml
hdir:
  kj-domain: [pasientens-journaldokumenter]
  eif-dimension: [teknisk, semantisk]
```

`hdir` kan utelates. Når den finnes, kreves minst ett av feltene, og hver liste må ha minst én unik verdi. `kj-domain` gjelder kjernejournal-tjenester; skjemaet sjekker bare ID-formatet, ikke at ID-en finnes i [collectores vokabular](https://github.com/xivind/architecture-collector/blob/main/konfigurasjon/vocabularies.yaml). `eif-dimension` bruker de lukkede verdiene `juridisk`, `organisatorisk`, `semantisk` og `teknisk`. Andre felt i modulen avvises.

## Eksempel på metadata etter migrering

```yaml
identifier: DF-0001
title: "Eksempel på dokumenttittel"
alternative: "Kort tittel"
type: guidance
information_categories: [recommendation, technical_or_architectural]
abstract: "Kort, nøytral beskrivelse av innholdet."
subject: [samhandling]
creator:
  - name: "Helsedirektoratet"
    agent_type: public_body
issued: "2019-06-15"
modified: "2023-06-15"
language: nb
accessRights: web_published
web_published: true
normative_level: advisory
status: current
metadata_confidence: high
hdir:
  kj-domain: [pasientens-journaldokumenter]
  eif-dimension: [teknisk]
```

## Validering og innføring

Forslaget endrer ikke produksjonsskjemaet eller [metadata-schema.md](metadata-schema.md). Før innføring må metadata, dokumentasjon og avhengige verktøy migreres. Datoformat krever en validator med formatkontroll aktivert. Regler som datorekkefølge, unik ID, eksisterende filstier og referanser til proveniensentiteter krever separat validering, slik som i dagens modell.

## Sammenligning av JSON Schema-feltene

Tabellen sammenligner [metadata-schema.json](metadata-schema.json) med [metadata-schema.forslag.json](metadata-schema.forslag.json). «Direkte mapping» betyr at verdien og strukturen kan videreføres uendret; der feltnavnet er endret, må JSON-nøkkelen likevel endres. Begge skjemaene avviser ukjente felter, så gamle feltnavn kan ikke stå igjen i instansen etter migrering.

| Originalt felt (`metadata-schema.json`) | Forslagsfelt (`metadata-schema.forslag.json`) | Forskjell | Direkte mapping av instansdata? |
| --- | --- | --- | --- |
| `id` | `identifier` | Nytt feltnavn; begge er påkrevde, ikke-tomme strenger. | Ja, verdien kan beholdes; bytt nøkkel. |
| `title` | `title` | Ingen relevant strukturell forskjell. | Ja. |
| `alternative_title` | `alternative` | Nytt feltnavn; valgfri streng. | Ja, verdien kan beholdes; bytt nøkkel. |
| `document_type` | `type` | Nytt feltnavn; samme lokale enumverdier. | Ja, verdien kan beholdes; bytt nøkkel. |
| `information_categories` | `information_categories` | Ingen relevant forskjell i type, krav eller enumverdier. | Ja. |
| `summary` | `abstract` | Nytt feltnavn; valgfri streng. | Ja, verdien kan beholdes; bytt nøkkel. |
| `topics` | `subject` | Nytt feltnavn; begge er lister med ikke-tomme strenger. | Ja, verdiene kan beholdes; bytt nøkkel. |
| `creator` | `creator` | Ingen relevant strukturell forskjell. | Ja. |
| `contributor` | `contributor` | Ingen relevant strukturell forskjell. | Ja. |
| `publisher` | `publisher` | Ingen relevant strukturell forskjell. | Ja. |
| `publication_date` | `issued` | Nytt feltnavn; begge er datoer. | Ja, datoen kan beholdes; bytt nøkkel. |
| `modified_date` | `modified` | Nytt feltnavn; begge er datoer. | Ja, datoen kan beholdes; bytt nøkkel. |
| `language` | `language` | Ingen relevant forskjell i enumverdier eller krav. | Ja. |
| `access_level` | `accessRights` | Nytt feltnavn; samme lokale enumverdier. | Ja, verdien kan beholdes; bytt nøkkel. |
| `web_published` | `web_published` | Ingen relevant strukturell forskjell. | Ja. |
| `source` | `source` | Samme objektstruktur; forslaget presiserer beskrivelsen. | Ja. |
| `original_document` | `original_document` | Ingen relevant forskjell i struktur eller validering. | Ja. |
| `provenance` | `provenance` | Samme struktur; beskrivelsen er presisert som lokal FHIR-inspirert modell. | Ja. |
| `normative_level` | `normative_level` | Ingen relevant forskjell i enumverdier eller krav. | Ja. |
| `status` | `status` | Ingen relevant forskjell i enumverdier eller krav. | Ja. |
| `version` | `version` | Ingen relevant strukturell forskjell. | Ja. |
| `related_documents` | `relation` | Nytt feltnavn; begge er lister med ikke-tomme ID-strenger. | Ja for ID-verdiene; bytt nøkkel. Relasjonstype har ikke eget felt i noen av skjemaene. |
| `metadata_confidence` | `metadata_confidence` | Ingen relevant forskjell i enumverdier eller krav. | Ja. |
| `notes` | `notes` | Ingen relevant strukturell forskjell. | Ja. |
| Ingen | `hdir` | Ny, valgfri modul med `kj-domain` og `eif-dimension`; må inneholde minst ett felt når modulen brukes. | Nei. Det finnes ingen tilsvarende datafelt i originalskjemaet. |
| Ingen | `$defs.ConceptId` | Ny valideringsdefinisjon for ID-er i `hdir.kj-domain`. | Nei. Dette er en ny begrensning for nye `hdir`-data. |

Agent-, kilde-, originaldokument- og proveniensdefinisjonene er ellers videreført. På rotnivå er kravene de samme bortsett fra de omdøpte feltene (`id`, `document_type` og `access_level`); instanser må derfor migreres før de valideres mot forslaget. Forslagets `allOf`-regel for `web_published` og `notes` har samme virkning som originalens regel, men peker på det nye feltnavnet `accessRights`. Skjematittel, skjemabeskrivelse og enkelte feltbeskrivelser er også endret, uten at det i seg selv endrer valideringen av instanser.
