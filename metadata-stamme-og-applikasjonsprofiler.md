# Felles metadatastamme med applikasjonsprofiler

*Utkast på skrivebordet, 2026-12-14. Grunnlag for samtalen med Digital førstelinje (DF), ikke vedtatt.*

## 1. Innledning

Architecture-collector (AC) og DF beskriver dokumentene sine med metadata som delvis overlapper. Forslaget er en felles **stamme** og én **applikasjonsprofil** per samling.

- **Stammen** er smal og flat. Den har bare de termene fra PROV-O (opphav) og Dublin Core (DCMI Metadata Terms, beskrivelse) som både AC og DF bruker. Alle feltene er valgfrie.
- **En applikasjonsprofil** bygger på stammen. Den kan stramme inn, ved å gjøre felt påkrevde, lukke verdiene og avvise ukjente felt. Den kan også legge til egne felt. Den endrer aldri betydningen av et stammefelt, og derfor følger en fil som følger en profil, også stammen.
- **SKOS** er valgfritt. En verdi i stammen kan være fritekst eller en IRI (en fast nettadresse) til et SKOS-begrep. Profilen bestemmer per felt. I filen kan IRI-en skrives kort når profilens JSON-LD-kontekst gjør den om til full IRI.

## 2. Stammen

Hver nøkkel er en egenskap ved ressursen filen beskriver, én `prov:Entity`.

| Nøkkel | Term | Betydning | Verdi |
|---|---|---|---|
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

- Alle felt er valgfrie. Felt utenfor stammen er tillatt; profilen avgjør hvilke.
- En referanse er en IRI, en URL eller en sti til en annen fil. Datoer skrives etter ISO 8601.
- Stammen har én JSON-LD-kontekst som kobler nøklene til termene. Profilene utvider den.

## 3. Profil for architecture-collector

- **Påkrevd:** `title`, `abstract`, `type`, `domain`, `wasAttributedTo` og `generatedAtTime`. For kilder også `hadPrimarySource`.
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

- **Påkrevd:** bestemmes av DF.
- **Kontrollerte verdier:** lukkede lister uten SKOS, f.eks. `language` og dokumenttypene, som nå står i `type`. `subject` er fritekst.
- **Andre Dublin Core-termer:** `alternative`, `language` og `accessRights`.
- **Annet fra PROV-O:**
  - `qualifiedAttribution` med roller (`dcterms:creator`, `contributor`, `publisher`).
  - `wasGeneratedBy` og aktiviteter.
  - Aktører med type og `actedOnBehalfOf`.
  - `wasQuotedFrom`, `alternateOf`, `specializationOf`, `hadMember` og `wasInvalidatedBy`.
- **Egne felt:**
  - `information_categories`, `normative_level`, `web_published`, `status`, `version`, `metadata_confidence` og `notes`.
  - Filfeltene `format`, `onlineUrl`, `localPath`, `retrievedDate` og `onlineStatus`.
  - `stakeholder_category` på aktører.
- **Innstramminger:**
  - `generatedAtTime` og `invalidatedAtTime` er dato og tid.
  - Fokusentitetens felt ligger øverst. Andre entiteter, aktører og aktiviteter ligger i DFs egne felt.
  - Ukjente felt avvises.

## 5. Begrunnelse

- **Standarder i stedet for egne navn.** Begge samlingene bruker allerede PROV-O og Dublin Core. Med en felles kontekst blir koblingen til standardene maskinlesbar.
- **PROV-O, med PROV-DM som modell.** PROV-DM er den begrepsmessige modellen, og PROV-O uttrykker den i RDF. `generatedAtTime` og `invalidatedAtTime`, som begge bruker, finnes bare i PROV-O.
- **Smal og valgfri stamme.** AC trenger streng validering, DF en mer åpen modell. Det løses i profilene, ikke i stammen.
- **Profilen strammer inn og endrer ikke betydning.** Da kan det kontrolleres maskinelt at en fil følger stammen.
- **Flat form.** Den er lett å lese og skrive, og den er kompakt. Den passer YAML-frontmatter.
- **Valgfritt SKOS.** AC bruker lukkede vokabularer til presise søk og til validering. DF kan innføre dem senere, felt for felt.
- **`issued` og `modified`.** Med begge skilles verkets alder fra versjonens. DF bruker allerede begge.

## 6. Hva må gjøres

**AC**

- Endre `description` til `abstract` i 98 filer. Endre også skjemaet, konteksten, valideringen, skriptene (`build_overview.py` med test, hjelpeskriptene i healthcheck og evaluate), skillene (bl.a. ingest og malen i rapportskriving), retningslinjene og brukerdokumentasjonen.
- Legge til `modified`. Gå gjennom de 56 filene med `issued`: versjonsdatoen flyttes til `modified`, og `issued` får første publisering der den er kjent.
- Dele `context.jsonld` i en kontekst for stammen og en for AC.
- Finne en løsning for de 21 kildene som har fritekst i `hadPrimarySource`. Fritekst er ikke en referanse.

**DF**

- Flytte fokusentitetens felt fra `metadata` til øverste nivå.
- Flytte `document_type` til `type` (`dcterms:type`). PROV-klassen skrives ikke i `type`.
- Fjerne `hdir.kj_domain` og `hdir.eif_dimension`.
- Bruke IRI, URL eller sti i referanser som peker ut av filen.
- Lage en JSON-LD-kontekst for DF-profilen.
