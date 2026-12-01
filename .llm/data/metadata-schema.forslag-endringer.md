# Viktigste endringer i forslaget til nytt metadataskjema

## Note to self

Legge metadataprofilen for Digital førstelinje tettere opp til dublin core modellen.

## Om dette notater

Dette notatet beskriver [metadata-schema.forslag.json](metadata-schema.forslag.json), sett fra de to skjemaene det kan erstatte:

- skjemaet i architecture-collector (`konfigurasjon/metadata-schema.json` med `konfigurasjon/vocabularies.yaml`)
- dagens skjema i Digital førstelinje, [metadata-schema.json](metadata-schema.json)

Forslaget er dagens Digital førstelinje-skjema med én utvidelse: en valgfri modul `hdir` med feltene `kj-domain` og `eif-dimension`. Feltkoblingene fra architecture-collector nedenfor er en anbefalt overgang. De er ikke kodet inn i skjemaet.

## Hvis du kommer fra architecture-collector

Overgangen er stor. Du bytter feltnavn, går fra ID-er til objekter for aktører, og får flere påkrevde felt.

### Feltene dine i det nye skjemaet

| architecture-collector | Nytt skjema | Hva som endres |
| --- | --- | --- |
| `title` | `title` | Uendret. |
| `description` | `summary` | Nytt navn. Feltet er valgfritt, ikke påkrevd. |
| `type` | `document_type` | Nytt navn. Verdiene er 13 engelske koder i en lukket liste i skjemaet, ikke begreper fra `ressurstype`. Flere begreper slås sammen, se under. |
| `domain` | `hdir.kj-domain` | Nytt navn, flyttet inn i `hdir`-modulen, og valgfritt i stedet for påkrevd. Verdiene er de samme ID-ene. |
| `dimension` | `hdir.eif-dimension` | Nytt navn og flyttet inn i `hdir`-modulen. Verdiene er de samme: `juridisk`, `organisatorisk`, `semantisk`, `teknisk`. |
| `subject` | `topics` | Frie tekststrenger. Du kan fortsatt skrive `standard/ihe-xds`, men skjemaet sjekker verken fasett eller ID. |
| `wasAttributedTo` | `publisher`, `creator` | Utgiver og opphav er to felt. `creator` er påkrevd. Aktører er objekter med `name` og `agent_type`, ikke ID-er. Aktør-ID-en kan stå i `identifier`. |
| `issued` | `publication_date` | Nytt navn, samme betydning. |
| `hadPrimarySource` | `source.url` | Må være en `http`- eller `https`-URL. Fritekst om opphav må stå i `source.source_name` eller `notes`. |
| `generatedAtTime` | `source.retrieved_date` | Ingen felt på toppnivå. For hentede kilder brukes `source.retrieved_date` eller `original_document.retrieved_date`. For filer du har laget selv er nærmeste felt `provenance[].occurred`. |
| `wasDerivedFrom` | `related_documents`, `provenance[].entity` | Ingen direkte motpart. `related_documents` inneholder ID-er, ikke lenker. En kilde kan også registreres som `entity` med `role: source`. |
| `wasRevisionOf` | `related_documents`, `provenance[].entity` | Ingen direkte motpart. Kan registreres som `entity` med `role: revision`. |
| `invalidatedAtTime` | `status: superseded` | Bare status, ingen dato. |

### Nye påkrevde felt

Disse finnes ikke i architecture-collector og må fylles ut for hver fil:

- `id`: stabil lokal identifikator
- `information_categories`: minst én verdi fra en lukket liste
- `creator`: minst én aktør
- `language`
- `access_level` og `web_published`
- `normative_level`
- `status`
- `metadata_confidence`

### Andre forskjeller

- **Dokumenttyper slås sammen.** `nasjonal-veileder`, `nasjonal-faglig-retningslinje` og `nasjonale-faglige-råd` blir alle `guidance`. Forskjellen mellom anbefalt og obligatorisk standard uttrykkes i `normative_level` (`recommended_standard`, `mandatory_standard`), ikke i typen. Lov og forskrift har ingen egen dokumenttype; bindende regelverk markeres med `normative_level: legal_or_regulatory`.
- **Ingen deling i `kilde` og `egen`.** Det er ett skjema. Modellen er laget for kildedokumenter i Markdown, så egne notater, rapporter og visualiseringer er ikke et uttalt bruksområde.
- **Vokabularene ligger i skjemaet.** De fleste lovlige verdier er lukkede lister i JSON-skjemaet, ikke begreper i `vocabularies.yaml`. Unntaket er `kj-domain`, der skjemaet bare sjekker ID-formatet. At ID-en finnes i begrepssystemet `domene`, må fortsatt sjekkes mot `vocabularies.yaml`.
- **Ukjente felt avvises.** De gamle feltnavnene, for eksempel `domain` og `wasAttributedTo`, gir valideringsfeil.

## Hvis du kommer fra Digital førstelinje

Overgangen er liten. Eksisterende metadata er gyldige uten endringer.

### Det som er nytt

Et valgfritt felt `hdir` på toppnivå, for Helsedirektoratets egne kategoriseringer:

```yaml
hdir:
  kj-domain: [pasientens-journaldokumenter]
  eif-dimension: [teknisk, semantisk]
```

| Felt | Type | Beskrivelse |
| --- | --- | --- |
| `hdir.kj-domain` | string[] | Hvilken tjeneste i kjernejournal dokumentet gjelder, for eksempel `pasientens-journaldokumenter`, `kritisk-informasjon` eller `generelt`. Verdiene er begreps-ID-er fra architecture-collector. |
| `hdir.eif-dimension` | enum[] | Hvilke lag i European Interoperability Framework dokumentet behandler: `juridisk`, `organisatorisk`, `semantisk`, `teknisk`. |

### Regler for modulen

- Modulen kan utelates helt.
- Er den med, må den ha minst ett av de to feltene, og hvert felt må ha minst én verdi.
- Andre felt i modulen avvises.
- `kj-domain` sjekkes bare mot ID-formatet: små bokstaver og tall med bindestrek mellom. Skrivefeil i en ellers velformet ID fanges ikke av skjemaet.

### Det som er uendret

- Alle eksisterende felt, påkrevde felt, lukkede lister og valideringsregler.
- `Agent`, `Source`, `OriginalDocument` og `Provenance`.

### Verdt å merke seg

- Feltnavnene i modulen bruker bindestrek (`kj-domain`), mens resten av skjemaet bruker understrek (`document_type`).
- `kj-domain` gjelder bare dokumenter som handler om kjernejournal. For andre dokumenter utelates feltet. `eif-dimension` kan brukes alene.
- [metadata-schema.md](metadata-schema.md) beskriver fortsatt bare dagens skjema og må oppdateres hvis forslaget tas i bruk.
