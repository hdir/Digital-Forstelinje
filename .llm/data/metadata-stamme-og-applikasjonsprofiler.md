# Felles metadatastamme med applikasjonsprofiler

*Utkast på skrivebordet, 2026-12-14, oppdatert 2026-12-17. Grunnlag for samtalen med Digital førstelinje (DF), ikke vedtatt.*

## 1. Innledning

Architecture-collector (AC) og DF beskriver dokumentene sine med metadata som delvis overlapper. Forslaget er en felles **stamme** og én **applikasjonsprofil** per samling.

- **Stammen** er smal og flat. Den har bare de termene fra PROV-O (opphav) og Dublin Core (DCMI Metadata Terms, beskrivelse) som både AC og DF bruker, og en intern ID. Bare ID-en er påkrevd.
- **En applikasjonsprofil** bygger på stammen. Den kan stramme inn, ved å gjøre felt påkrevde, lukke verdiene og avvise ukjente felt. Den kan også legge til egne felt. Den endrer aldri betydningen av et stammefelt, og derfor følger en fil som følger en profil, også stammen.
- **SKOS** er valgfritt. En verdi i stammen kan være fritekst eller en IRI (en fast nettadresse) til et SKOS-begrep. Profilen bestemmer per felt. I filen kan IRI-en skrives kort når profilens JSON-LD-kontekst gjør den om til full IRI.

## 2. Stammen

Hver nøkkel er en egenskap ved ressursen posten beskriver, én `prov:Entity`. JSON Schema: [metadata-schema.stamme.json](metadata-schema.stamme.json), med samme skjema i YAML: [metadata-schema.stamme.yaml](metadata-schema.stamme.yaml). JSON-LD-kontekst: [metadata-context.stamme.jsonld](metadata-context.stamme.jsonld). JSON Schema- og YAML-filene beskriver validering; konteksten kobler nøklene til vokabulartermer.

| Nøkkel | Term | Betydning | Verdi |
|---|---|---|---|
| `id` | JSON-LD `@id` | Intern identifikator for entiteten i samlingen. **Påkrevd.** | tekst uten mellomrom |
| `title` | `dcterms:title` | Tittel | tekst |
| `abstract` | `dcterms:abstract` | Sammendrag av ressursen | tekst |
| `type` | `dcterms:type` | Hva slags ressurs det er | tekst eller IRI |
| `subject` | `dcterms:subject` | Hva ressursen handler om | liste: tekst eller IRI |
| `issued` | `dcterms:issued` | Første formelle publisering | dato |
| `modified` | `dcterms:modified` | Siste endring: datoen for versjonen filen gjelder | dato |
| `wasAttributedTo` | `prov:wasAttributedTo` | Hvem som står bak | liste: tekst eller IRI |
| `generatedAtTime` | `prov:generatedAtTime` | Når entiteten ble til | dato, eller dato og tid |
| `invalidatedAtTime` | `prov:invalidatedAtTime` | Når den sluttet å gjelde | dato, eller dato og tid |
| `hadPrimarySource` | `prov:hadPrimarySource` | Originalkilden | liste: referanse |
| `wasDerivedFrom` | `prov:wasDerivedFrom` | Hva den bygger på | liste: referanse |
| `wasRevisionOf` | `prov:wasRevisionOf` | Versjonen den erstatter | liste: referanse |

Regler:

- `id` er påkrevd. Alle andre felt er valgfrie. Felt utenfor stammen er tillatt; profilen avgjør hvilke.
- `id` trenger ingen egen vokabularterm. Konteksten kobler nøkkelen til JSON-LD `@id`, og ID-en blir en relativ IRI mot profilens `@base`. Den er samlingens egen ID og skal ikke forveksles med en identifikator kilden har publisert (`dcterms:identifier`).
- En referanse er en IRI, en URL, en sti til en annen fil eller `id` til en annen post. Datoer skrives etter ISO 8601.
- Stammen har én JSON-LD-kontekst som kobler nøklene til termene. Profilene utvider den.

## 3. Profil for architecture-collector

- **Påkrevd:** `id` (fra stammen), `title`, `abstract`, `type`, `domain`, `wasAttributedTo` og `generatedAtTime`. For kilder også `hadPrimarySource`.
- **Lukkede SKOS-vokabularer** (`konfigurasjon/vocabularies.yaml`):
  - `type`: ressurstype, 30 begreper.
  - `subject`: fasettene tema, standard, regelverk, bransjenorm, element og aktør.
  - `wasAttributedTo`: aktør, eller `person/<navn>`.
- **Egne felt** (navnerommet `ac:`): `domain` (kjernejournaltjeneste, påkrevd) og `dimension` (EIF-lag).
- **Innstramminger:**
  - Datoer skrives bare `YYYY-MM-DD`.
  - `generatedAtTime` er hentedatoen for kilder og opprettelsesdatoen for egne filer.
  - `issued`, `modified` og `hadPrimarySource` brukes bare for kilder, og `hadPrimarySource` har én verdi.
  - `wasDerivedFrom` brukes bare for egne filer, og `wasRevisionOf` har én verdi.
  - Lenker til filer i repoet skrives som markdown-lenker i anførselstegn, slik at de blir kanter i kunnskapsgrafen.
  - Ukjente felt avvises.

## 4. Profil for Digital førstelinje

JSON Schema: [metadata-schema.df.json](metadata-schema.df.json), med samme skjema i YAML: [metadata-schema.df.yaml](metadata-schema.df.yaml). JSON-LD-kontekst: [metadata-context.df.jsonld](metadata-context.df.jsonld), som importerer stammekonteksten. Eksempel: [metadata-schema.df.eksempel.md](metadata-schema.df.eksempel.md).

- **Hva posten beskriver:** originaldokumentet slik det er lagret i repoet. Det er fokusentiteten, og feltene står på øverste nivå. Markdown-konverteringen er bare et arbeidsformat for maskinell behandling. Den er en egen entitet, `MD-<id>`, med bare forvaltningsdata.
- **Lagring:** én sidefil per originaldokument, ved siden av originalen: `<samling>/input/<navn>.metadata.md`, der `<navn>` er originalens filnavn uten filtype. Markdown-filen heter `<samling>/markdown/<navn>.md`. Sidefilen har bare YAML-frontmatter, og Markdown-konverteringen har ingen frontmatter. Filnavn uten filtype må være unike i `input/`. Finnes originalen bare på nett, ligger sidefilen likevel i `input/`. Se [Konvertering og metadata](../../docs/business/konvertering-og-metadata-prosess.md).
- **Påkrevd (forslag, DF bestemmer):** `id`, `type`, `title`, `language`, `information_categories`, `accessRights`, `format`, `metadata_confidence`, og `localPath` eller `onlineUrl`.
- **Kontrollerte verdier:** lukkede lister uten SKOS, f.eks. `language` og dokumenttypene, som nå står i `type`. `subject` er fritekst.
- **Andre Dublin Core-termer:** `alternative`, `language`, `accessRights` og `identifier`.
- **Andre termer:** `version` (`dcat:version`, DCAT 3). DCMI Terms har ingen term for en versjonsbetegnelse, bare relasjonene `hasVersion` og `isVersionOf`.
- **Annet fra PROV-O:**
  - `wasAttributedTo` fra stammen for direkte attribusjon når rollen ikke er kjent eller ikke trengs.
  - `qualifiedAttribution` for attribusjon med rolle (`dcterms:creator`, `contributor`, `publisher`).
  - `wasGeneratedBy` og aktiviteter.
  - Aktører med type og `actedOnBehalfOf`.
  - `wasQuotedFrom`, `alternateOf`, `specializationOf`, `hadMember` og `wasInvalidatedBy`.
- **Egne felt:**
  - `information_categories`, `normative_level`, `web_published`, `status`, `metadata_confidence` og `notes`.
  - Filfeltene `format`, `localPath`, `onlineUrl` og `onlineStatus`.
  - `stakeholder_category` på aktører.
- **Identifikatorer:**
  - `id` er repoets interne ID for den lagrede kopien, f.eks. `ANNET-033`. Den endres ikke når dokumentet konverteres på nytt.
  - `identifier` (`dcterms:identifier`) er identifikatorer som opphavet eller kilden har publisert, f.eks. NOU-nummer, saksnummer, ISBN eller DOI. Feltet er en liste. Bruk URI-form der den finnes (`https://doi.org/…`, `urn:isbn:…`). Aktører kan også ha `identifier`, f.eks. organisasjonsnummer.
- **Attribusjon (`wasAttributedTo` og `qualifiedAttribution`):**
  - `wasAttributedTo` arves fra stammen. I DF er verdiene referanser til aktører, ikke fritekst.
  - Bruk `wasAttributedTo` når ansvarlig aktør er kjent, men rolle ikke er kjent eller relevant. Bruk `qualifiedAttribution` når rollen er kjent og relevant.
  - Feltene kan brukes hver for seg eller sammen. Når begge brukes, skal samme aktør ikke stå i begge. En aktør kan ha flere kvalifiserte attribusjoner med ulike roller.
  - Ved uttrekk av stammemetadata beregnes `wasAttributedTo` som den unike mengden av direkte referanser og aktørene i `qualifiedAttribution[].agent`. Ikke skriv de utledede verdiene tilbake i `wasAttributedTo` på samme DF-post.
  - JSON Schema validerer formen på hvert felt, men kan ikke håndheve at aktørreferanser på tvers av de to listene er disjunkte. DF-validering må kontrollere referanseintegritet og at samme aktør ikke finnes i begge.
- **Innstramminger:**
  - `issued` og `modified` er dato. `generatedAtTime` og `invalidatedAtTime` er dato, eller dato og tid. Aktivitetstider er dato og tid.
  - `generatedAtTime` på fokusentiteten er når kopien ble hentet til repoet. Det erstatter `retrievedDate` og har samme betydning som i AC. På `MD-<id>` er det når konverteringen laget filen.
  - PROV-klassen skrives ikke i `type`. Den følger av listen objektet står i: øverste nivå og `entities` er `prov:Entity`, `activities` er `prov:Activity`. For aktører angir `type` PROV-klassen (`Person`, `Organization`, `SoftwareAgent` eller `Agent`).
  - En referanse er `id` til et objekt i samme post eller til en annen post i repoet, eller en absolutt IRI eller URL.
  - Ukjente felt avvises.

### JSON-LD-kontekster (forslag)

JSON-LD-kontekstene supplerer JSON Schema; de erstatter ikke valideringen. [Stammekonteksten](metadata-context.stamme.jsonld) kobler fellesfeltene til DCMI Terms og PROV-O. Den kobler `id` til JSON-LD `@id`, og relasjonsfeltene som inneholder objektreferanser, til IRI-verdier. `wasAttributedTo` forblir uten IRI-tvang i stammen fordi den tillater både tekst og IRI.

[DF-konteksten](metadata-context.df.jsonld) importerer stammekonteksten og legger til DF-feltene. Den bruker scoped context for `agents.type`, der `type` betyr JSON-LD `@type` (PROV-klassen), mens `type` på dokumententiteter fortsatt betyr `dcterms:type`. `identifier` er `dcterms:identifier`, og `version` er `dcat:version`. `df:`-navnerommet er foreløpig `https://example.org/digital-forstelinje/vocab#` og må erstattes med et vedtatt stabilt navnerom. Tilsvarende er `@base` i stammekonteksten et eksempel (`https://example.org/digital-forstelinje/`), ikke en vedtatt ID-base. Før produksjonsbruk må begge verdiene fastsettes, og den eksterne `@import`-adressen bør låses til en versjonert eller uforanderlig URL.

Konteksten kan ikke utlede PROV-klasser som profilen bare impliserer ut fra hvilken liste objektet står i. Ved JSON-LD-serialisering må en konverterer derfor sette `@type: prov:Entity` på fokusentiteten og `entities`-elementer, `@type: prov:Activity` på `activities`-elementer, og `@type: prov:Attribution`/`prov:Association` på kvalifiserte relasjonsobjekter. `agents.type` blir allerede serialisert som `@type` av sin scoped context. Feltene `entities`, `agents` og `activities` serialiseres som DF-navneromsmedlemskap; de er beholdere i YAML-profilen, ikke PROV-relasjoner. En JSON-LD-prosessor alene utfører ikke denne profilspesifikke transformasjonen. Tilsvarende må transformasjonen skrive datoer for `generatedAtTime` og `invalidatedAtTime` som `xsd:date` eller `xsd:dateTime` ut fra verdien; konteksten kan ikke uttrykke begge datatypene for samme felt samtidig.

Stammen tillater tekst eller IRI i `type`, `subject` og `wasAttributedTo`, mens JSON-LD må skille mellom literal og node-referanse. DF snevrer inn `wasAttributedTo` til aktørreferanser, og DF-konteksten serialiserer derfor verdiene som `@id`. For `type` og `subject` må transformasjonen fortsatt beholde vanlige tekstverdier som tekst og representere verdier som faktisk er IRI-er som `@id`-verdier. Ikke sett generell `@type: @id` på disse feltene, ellers blir fritekst tolket som lenker.

Importadressen i DF-konteksten er også en plassholder og må peke til en publisert JSON-LD-kontekst med riktig innholdstype. Sidefilen kan fortsatt være vanlig YAML uten `@context`; et konverteringssteg laster YAML, validerer mot JSON Schema, gjør profiltransformasjonene over og bruker deretter konteksten ved JSON-LD-serialisering.

### Hva som står hvor

| Opplysning | Plassering |
|---|---|
| `title`, `alternative`, `abstract`, `subject`, `type`, `information_categories`, `language`, `issued`, `modified`, `identifier`, `version` | Fokusentiteten. Verdiene utledes ofte fra Markdown, men beskriver originalen. |
| `accessRights`, `web_published`, `normative_level`, `status`, `metadata_confidence`, `notes` | Fokusentiteten. |
| `format`, `localPath`, `onlineUrl`, `onlineStatus`, `generatedAtTime` | Fokusentiteten for originalfilen. `MD-<id>` har bare `format`, `localPath` og `generatedAtTime`. |
| Opphav og utgiver | `wasAttributedTo` når rollen ikke er kjent eller relevant; ellers `qualifiedAttribution` på fokusentiteten. Ved uttrekk av stammemetadata samles begge formene i `wasAttributedTo`. |
| Konvertering | `MD-<id>` med `wasDerivedFrom` originalen og `wasGeneratedBy` `CONVERT-<id>`. Aktiviteten har `used` originalen, `wasAssociatedWith` konverteringsverktøyene, og start og slutt. |
| Utledning av metadata fra Markdown | Valgfri aktivitet `CATALOG-<id>` med `used` `MD-<id>`, agent og tid. Metode og forbehold står i `notes`. |

### Nye versjoner

- **Ny konvertering av samme original,** f.eks. med en ny konverterer eller metode: `MD-<id>` og `CONVERT-<id>` oppdateres i sidefilen. ID-ene beholdes, og beskrivende metadata endres bare hvis innholdet tolkes annerledes. Tidligere konverteringer finnes i Git-historikken.
- **Ny versjon av originalen fra kilden:** ny original med nytt filnavn og ny sidefil med ny `id`, `wasRevisionOf` til forrige post og ny `version` eller `modified`. Forrige post får `status: superseded`.

## 5. Begrunnelse

- **Standarder i stedet for egne navn.** Begge samlingene bruker allerede PROV-O og Dublin Core. Med en felles kontekst blir koblingen til standardene maskinlesbar.
- **PROV-O, med PROV-DM som modell.** PROV-DM er den begrepsmessige modellen, og PROV-O uttrykker den i RDF. `generatedAtTime` og `invalidatedAtTime`, som begge bruker, finnes bare i PROV-O.
- **Smal og valgfri stamme.** AC trenger streng validering, DF en mer åpen modell. Det løses i profilene, ikke i stammen.
- **Profilen strammer inn og endrer ikke betydning.** Da kan det kontrolleres maskinelt at en fil følger stammen.
- **Flat form.** Den er lett å lese og skrive, og den er kompakt. Den passer YAML-frontmatter.
- **Valgfritt SKOS.** AC bruker lukkede vokabularer til presise søk og til validering. DF kan innføre dem senere, felt for felt.
- **`issued` og `modified`.** Med begge skilles verkets alder fra versjonens. DF bruker allerede begge.
- **Påkrevd `id` i stammen.** Uten en stabil intern ID kan poster ikke refereres på tvers av filer og samlinger. JSON-LD bruker `@id` til nodens identitet, så det trengs ingen egen term.
- **Originalen som fokus i DF.** DF samler dokumenter for videre behandling. Markdown er bare et middel, så metadataene skal beskrive originalen og ikke konverteringen.
- **Sidefiler i DF.** Konvertereren skriver Markdown-filen på nytt ved ny konvertering. Metadata i en egen fil overlever ny konvertering, og originaler uten Markdown kan også katalogiseres. YAML-frontmatter i sidefilen kan leses av de samme verktøyene som frontmatter i Markdown.
- **Sidefilen ved originalen.** Metadataene beskriver originalen, og navnet `<navn>.metadata.md` kobler sidefilen til originalen og Markdown-filen uten en egen katalog. Konvertereren leser bare dokumentformatene i `input/`, så sidefilen blir ikke konvertert. I `markdown/` kunne verktøy som leser alle `*.md`-filer, ha tolket den som et konvertert dokument.

## 6. Hva må gjøres

**AC**

- Legge til `id` i alle filer, siden feltet er påkrevd i stammen.
- Endre `description` til `abstract` i 98 filer. Endre også skjemaet, konteksten, valideringen, skriptene (`build_overview.py` med test, hjelpeskriptene i healthcheck og evaluate), skillene (bl.a. ingest og malen i rapportskriving), retningslinjene og brukerdokumentasjonen.
- Legge til `modified`. Gå gjennom de 56 filene med `issued`: versjonsdatoen flyttes til `modified`, og `issued` får første publisering der den er kjent.
- Dele `context.jsonld` i en kontekst for stammen og en for AC.
- Finne en løsning for de 21 kildene som har fritekst i `hadPrimarySource`. Fritekst er ikke en referanse.

**DF**

- Flytte metadata fra frontmatter i Markdown-filene til sidefiler `<samling>/input/<navn>.metadata.md` ved siden av originalene. Originalen blir fokusentitet, og fokusfeltene flyttes fra `metadata` til øverste nivå. Markdown-entiteten reduseres til `MD-<id>`.
- Flytte `document_type` til `type` (`dcterms:type`). PROV-klassen skrives ikke i `type`.
- Erstatte `retrievedDate` på originalen med `generatedAtTime`.
- Flytte eksterne identifikatorer fra `notes` og sikkerhetskopiene i `private/metadata-old` til `identifier`.
- Fjerne `hdir.kj_domain` og `hdir.eif_dimension`.
- Bruke ID, IRI, URL eller sti i referanser som peker ut av posten.
- Oppdatere valideringsskriptet og skillen `konvertering-og-metadata` for sidefiler og den nye profilen.
- Fastsette produksjonsverdier for `@base`, DF-navnerommet og en versjonert publiseringsadresse for kontekstene. Implementere og teste transformasjonen fra DF-sidefilens YAML-struktur til JSON-LD, inkludert PROV-klasser som er implisert av objektlistene.
