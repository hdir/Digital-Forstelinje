---
focus: HNOU12-015
entities:
- id: HNOU12-015
  type: http://www.w3.org/ns/prov#Entity
  metadata:
    title: 'Høringssvar fra Kernel AS – NOU 2026: 12 Én helsetjeneste'
    document_type: consultation_response
    information_categories:
    - stakeholder_view
    - technical_or_architectural
    - organizational_or_governance
    - recommendation
    - empirical_evidence
    - legal_or_regulatory
    - privacy_or_data_protection
    - economic_or_financial
    language: nb
    abstract: Kernel mener utvalgets beskrivelse av digitaliseringen er delvis utdatert fordi kommunene
      nå fornyer journalsystemene raskt, og advarer mot regionale IKT-virksomheter for kommuner og sykehus
      og et utvidet oppdrag for Norsk helsenett. Selskapet anbefaler at IKT-ansvaret ligger nær tjenesten,
      at en nasjonal delingsplattform bygger på eksisterende lagdelt arkitektur med oppslag hos kilden,
      at staten styrer gjennom rammer uten å konkurrere med næringen, og at ansvaret for en digital førstelinje
      avklares.
    subject:
    - digitalisering
    - e-helse
    - pasientjournal
    - deling av helseopplysninger
    - ikt-organisering
    - leverandørmarked
    - digital førstelinje
    accessRights: web_published
    web_published: true
    status: current
    metadata_confidence: high
    format: md
    localPath: background/horing-nou-2026-12/markdown/015-kernel-as.md
    notes: 'Svartype: Med merknad. Kategori på regjeringen.no: Privat virksomhet. Står ikke på adresselisten.
      Kategori: naeringsliv: Kernel AS er et e-helseselskap og morselskap for leverandører av journalsystemer,
      ikke en tjenesteyter. Dokument 1 av 2 i samme høringssvar (svar nr. 015).'
    issued: '2026-12-01'
  qualifiedAttribution:
  - agent: agent-4418d154-23e7-5f14-8167-4960e46c730a
    hadRole: http://purl.org/dc/terms/creator
  - agent: agent-f97e4e16-8911-5146-bf37-820224e34baa
    hadRole: http://purl.org/dc/terms/publisher
  wasGeneratedBy: CONVERT-HNOU12-015
  wasDerivedFrom:
  - ORIG-HNOU12-015
- id: ORIG-HNOU12-015
  type: http://www.w3.org/ns/prov#Entity
  metadata:
    format: pdf
    localPath: background/horing-nou-2026-12/input/015-kernel-as.pdf
    onlineUrl: https://www.regjeringen.no/no/dokumenter/horing-nou-202612-en-helsetjeneste/id3190689/Download/?vedleggId=a684a075-57c7-4374-a2ec-85a5e5a17d89
    onlineStatus: verified
    retrievedDate: '2026-12-14'
    notes: 'Vedlegg «HOD NOU 2026_12 En helsetjeneste Kernel Høringssvar 01.12.2026.pdf». SHA-256: 3f0574be60e67f77005732f191b76957e24d2806c60e5058fa306235d6e19859.'
  wasGeneratedBy: SVAR-HNOU12-015
- id: NOU-2026-12
  type: http://www.w3.org/ns/prov#Entity
  metadata:
    title: 'NOU 2026: 12 Én helsetjeneste'
    localPath: background/annet/markdown/helsereformutvalget-nou202620260012000ddddocx.md
    onlineUrl: https://www.regjeringen.no/no/dokumenter/nou-2026-12/id3190350/
    onlineStatus: verified
- id: HORING-NOU-2026-12
  type: http://www.w3.org/ns/prov#Entity
  metadata:
    title: Høring – NOU 2026:12 Én helsetjeneste
    onlineUrl: https://www.regjeringen.no/no/dokumenter/horing-nou-202612-en-helsetjeneste/id3190689/
    onlineStatus: verified
  hadMember:
  - ORIG-HNOU12-015
agents:
- id: agent-4418d154-23e7-5f14-8167-4960e46c730a
  type: http://www.w3.org/ns/prov#Organization
  name: Kernel AS
  stakeholder_category: naeringsliv
- id: agent-f97e4e16-8911-5146-bf37-820224e34baa
  type: http://www.w3.org/ns/prov#Organization
  name: Helse- og omsorgsdepartementet
- id: agent-788ff7a7-0fe4-5342-b481-42ca53461e0a
  type: http://www.w3.org/ns/prov#SoftwareAgent
  name: Datalab Marker API
- id: agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4
  type: http://www.w3.org/ns/prov#SoftwareAgent
  name: src/convert_to_markdown.py
activities:
- id: SVAR-HNOU12-015
  type: http://www.w3.org/ns/prov#Activity
  label: 'Utarbeidelse av høringssvar til NOU 2026: 12 Én helsetjeneste'
  used:
  - NOU-2026-12
  - HORING-NOU-2026-12
  wasAssociatedWith:
  - agent-4418d154-23e7-5f14-8167-4960e46c730a
- id: CONVERT-HNOU12-015
  type: http://www.w3.org/ns/prov#Activity
  label: Konvertering til Markdown med Datalab Marker API
  used:
  - ORIG-HNOU12-015
  wasAssociatedWith:
  - agent-788ff7a7-0fe4-5342-b481-42ca53461e0a
  - agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4
  startedAtTime: '2026-12-14T13:40:45Z'
  endedAtTime: '2026-12-14T13:41:03Z'
---

# KERNEL HØRINGSSVAR NOU 2026:12 ÉN HELSETJENESTE 01.12.2026

Fra: Selskapene i Kernel-gruppen

Oslo, 01.12.2026

# KERNEL HØRINGSSVAR NOU 2026:12 ÉN HELSETJENESTE

Kernel er som morselskap til blant annet DIPS og Aidn den fremste aktøren innen e-helse i Norge. Hele spesialisthelsetjenesten utenfor Midt-Norge benytter DIPS' programvare, og vår moderne pasientjournalplattform DIPS Arena er tatt i bruk i sykehus med ansvar for 86% av befolkningen. Med Aidn står vi for den største digitale fornyelsen i kommunehelsetjenesten på mange tiår og har per november 2026 signert kontrakt med 204 kommuner om innføring av ny EPJ. Kernel leverer også elektronisk pasientjournal og programvare for digital samhandling til tannleger, rehabiliteringsinstitusjoner og behandlere. Kernel-konsernet sysselsetter i dag rundt 650 høykompetanse-medarbeidere over hele Norge.

Helsereformutvalget leverte NOU 2026:12 Én helsetjeneste 2. november 2026, og utredningen er på høring med frist 2. februar 2027. Dette dokumentet beskriver Kernels synspunkter på utredningen. Sidehenvisninger viser til den trykte utgaven av utredningen.

Synspunktene bygger videre på våre tidligere innspill, blant annet innspillet om digital samhandling og informasjonsdeling til Helsereformutvalget i april 2026, innspillet til departementets arbeid med e-helsepolitikk i november 2024 og høringssvaret om NOU 2026:6 Den nye velferdskommunen.

Våre synspunkter er avgrenset til digitalisering, organisering av IKT-funksjonen og deling av helseopplysninger. Utredningen foreslår omfattende endringer i organisering og finansiering av helse- og omsorgstjenesten. Vi tar ikke stilling til avviklingen av de regionale helseforetakene, kommunestruktur, om fastlegene skal være selvstendig næringsdrivende eller kommunalt ansatt, avveiningen mellom ramme- og aktivitetsbasert finansiering, sammenslåing av AMK-sentraler eller private helsevirksomheters adgang til rettighetsvurdering. Vi tar heller ikke stilling til nærhelsetjenestene som modell. Overnevnte forslag vil stille krav til digital samhandling, men med den moderniseringen som nå pågår i både kommuner og sykehus, er dette løsbart for en rekke ulike samarbeidsmodeller.

## Sammendrag

Digitalisering er en avgjørende del av veien mot en mer sammenhengende og bærekraftig helse- og omsorgstjeneste. Teknologi skal likevel ikke styre organiseringen, da den kan støtte alle modeller. Samtidig er organiseringen av teknologiansvaret avgjørende for hvorvidt man får utnyttet teknologien. Dette kommenterer vi nærmere under.

Situasjonen utvalget beskriver, er reell. Pasienter opplever fortsatt at tjenestene ikke henger sammen, og at de selv må bære informasjon mellom helsevirksomheter både internt i og på tvers av primær- og spesialisthelsetjenesten. Vi mener samtidig at deler av problembeskrivelsen om digitalisering er utdatert. Det pågår en stille revolusjon i kommunene, og effekten vil først synes i statistikken om noen år. En reform som bygger på fortidens tall og virkelighetsbeskrivelser risikerer å løse fortidens problemer heller enn å bygge videre på nåtidens utvikling.

Erfaringene fra norsk e-helse viser et tydelig mønster. Initiativ som skal betjene mange virksomheter lykkes når oppdraget er smalt og avgrenset, slik de nasjonale e-helseløsningene har vist. Mer omfattende initiativ lykkes når det skjer i selve helsevirksomheten; skifte av EPJ-system i kommunene er eksempel på dette. Det som ikke har virket, er store virksomhetsovergripende initiativ som skal løse alt for alle. Utvalgets forslag om regionale IKT-virksomheter for både kommuner og sykehus, og om å gi Norsk Helsenett et større oppdrag, ville vært nettopp slike strukturer. Mer om dette i vårt hovedpunkt 2.

Reformen bør bygge videre på det som virker. Vi anbefaler at

- kommunene beholder kontrollen over egen IKT, og at etterspørselen samordnes gjennom frivillige samarbeid
- IKT i spesialisthelsetjenesten flyttes nærmere helsetjenesten, og i så stor grad som mulig til de dataansvarlige, nemlig sykehusene. Samarbeid om tjenester på tvers må være basert på frivillighet slik som i kommunene.
- Norsk helsenett fortsetter å videreutvikle avgrensede nasjonale tjenester med tydelige brukerbehov. Dette har vist seg å være nøkkelen til NHN sin suksess de siste årene. Et større generelt oppdrag eller et uavgrenset dataansvar for deling av helseopplysninger vil kunne true den fremgangen NHN har.

- en nasjonal delingsplattform bygger videre på dagens lagdelte samhandlingsarkitektur, med både meldinger direkte mellom samhandlende virksomheter, sentral lagring av utvalgte viktige helseopplysninger og ellers oppslag hos kilden i henhold til tjenstlig behov.
- staten styrer gjennom rammer, rydder i rollene og ikke konkurrerer med næringen. I spesialisthelsetjenesten bør oppdragsbeskrivelsene gjenspeile disse prinsippene.
- lovendringene om deling av helseopplysninger følges opp i praksis, og at innføring av nasjonale løsninger finansieres over statsbudsjettet.

Teksten videre er strukturert etter følgende hovedpunkter:

1. Norge ligger langt framme, og utviklingen fortsetter
2. Hva virker, og hva virker ikke?
3. Teknologien er en muliggjører, ikke et hinder
4. Kernels anbefalinger
5. Kommentarer til konkrete forslag

## 1. Norge ligger langt framme, og utviklingen fortsetter

Norge har en av de mest digitaliserte helse- og omsorgstjenestene i Europa. Det skyldes blant annet små forhold, en langsiktig satsing på en nasjonal digital grunnmur med helsenett, e-resept og kjernejournal, og et kompetent næringsliv med langsiktige eiere. Selskaper som Kernel, Dignio, Sensio og DNV Imatis har bygget kompetanse og produkter rettet mot behovene i norsk helse- og omsorgstjeneste, og flere har ambisjoner internasjonalt.

Utvalget beskriver kommunene som fragmenterte, med fire til seks journalsystemer i hver kommune, og peker på at små kommuner mangler teknologisk kompetanse og forhandlingsmakt overfor leverandørene (kap. 15.6.2 og 15.8, s. 212 og 215). Det har vært en riktig beskrivelse fram til nå. Kommunal pleie og omsorg har lenge ligget bak resten av helsetjenesten i den digitale utviklingen, noe vi også har påpekt tidligere. Beskrivelsen er imidlertid utdatert ved inngangen til 2027.

### En stille revolusjon i kommunene

På tre år har kommunene samlet seg i større samarbeid, støttet av Helseteknologiordningen, KS og KS' digitaliseringsnettverk. De har utarbeidet felles prinsipper, behov og krav til systemer som skal være brukervennlige, trygge og sikre, og som skal gi god arbeidsflyt og gevinster for helsepersonellet. Resultatet er et løft uten sidestykke for kommunenes viktigste fagsystem.

Per november 2026 har 270 kommuner, om lag tre fjerdedeler av landets kommuner, tildelt kontrakt om ny EPJ for helse- og omsorgstjenesten. Tre ulike leverandører er valgt; en amerikansk, en europeisk, og en norsk, fra vårt selskap Aidn. Vi forventer at ytterligere rundt 30 kommuner vil ha tildelt kontrakt innen høringsfristen for NOU'en 2. februar 2027. Bare blant Aidns kunder vil 69 kommuner være i drift med ny EPJ ved utløpet av 2026 og rundt 200 ved utgangen av 2027. Innen juli 2028 forventer vi at totalt 300 kommuner vil ha tatt i bruk ny EPJ fra de ulike leverandørene. Utvalget nevner selv at over 200 kommuner er i gang med å anskaffe nye journalsystemer (s. 212), men trekker ikke konsekvensen av det.

Fornyelsen er drevet av kommunene selv, i hovedsak gjennom regionale samarbeid som kommunene selv har tatt initiativ til. Mange prosesser går parallelt og med høy endringstakt. Etter anskaffelsen tar et typisk utskiftingsprosjekt for pleie og omsorg i en kommune med 10 000–15 000 innbyggere om lag ti uker, og ingen av prosjektene har så langt sprukket på tid. Det er ikke et uttrykk for lav gjennomføringsevne, men det stikk motsatte.

Løsningene som innføres, er ikke gamle monolitter. De er internettbasert programvare levert som tjeneste (SaaS), bygget som plattformer for rask innovasjon, med åpne

grensesnitt (API) og med data skilt fra applikasjon. Kommunene har stilt krav om brukervennlige produkter på moderne teknologi og forutsigbare kostnader som inkluderer fremtidige endringer og utvidelser. Leverandørene har svart med SaaS som leveranseform, og kommunene har akseptert det.

Effekten kommer, men den vil ikke synes i nasjonal statistikk før i 2028, og kanskje ikke fullt ut før i 2030. Situasjonen høsten 2026, eller når høringssvarene behandles våren 2027, vil være et representativt grunnlag for å vurdere kommunenes digitale endringsevne. Dette pekte vi på allerede i vårt innspill til utvalget i april 2026. Når kjernesystemet er byttet ut og dataene er tilgjengelige gjennom åpne grensesnitt, er døren åpnet for neste steg. Velferdsteknologi og digital hjemmeoppfølging, som utvalget med rette beskriver som lite utbredt (boks 15.2, s. 215), kan da skaleres for alvor. Nye kjernesystemer gir også kommunene markant bedre tilgang til styringsinformasjon om egen virksomhet.

Utviklingen viser at regjeringens e-helsepolitikk, med vekt på stegvis utvikling, virker. Det var nettopp dette vi pekte på i vårt innspill til departementet i 2024: fortsett med små steg framfor store prosjekter. Den stille revolusjonen bør ikke forstyrres. Den bør få virke.

### Fornyelsen bør fortsatt skje gjennom bruk av leverandørmarkedet

KS' digitaliseringsnettverk er en suksess. Kunnskapsnettverkene har akselerert fornyelsen og gitt fart til samarbeid om felles anskaffelser. Samtidig opptrer KS Digital som en mulig konkurrent til det kommersielle leverandørmarkedet. Det skaper usikkerhet om den videre utviklingen og kan bremse den opparbeidede farten. Det hadde vært en fordel dersom KS og KS Digital var tydelige på at den digitale fornyelsen i kommunene skal skje gjennom bruk av leverandørmarkedet, slik at kommuner og programvareleverandører ikke blir sittende og vente på hva KS Digital eventuelt vil utvikle av konkurrerende produkter.

### Systemene snakker sammen, men ikke alle helsevirksomheter snakker sammen ennå - innføring pågår

Innføring av de prioriterte nasjonale samhandlingsløsningene har tatt tid. Dette er vel dokumentert av Helsedirektoratet senest i november 2026, da publisert som saksunderlag til Nasjonalt strategiråd for digitalisering i helse- og omsorgssektoren<sup>1</sup>. Men de foreløpige resultatene er positive, og innføringen er fremdeles underveis. Departementet overfører fra 2027 koordineringsansvaret til Helsedirektoratet for å sikre

---

<sup>1</sup> [https://www.helsedirektoratet.no/om-oss/rad-og-utvalg/nasjonalt-strategirad-for-digitalisering-i-helse-og-omsorgssektoren/\\_/attachment/inline/c7687565-bb28-430b-81eb-b2a69a11ae24:2cf033bd5f610b8243485a674109c2152069f9d3/Vedlegg%204A%20Sak%2036-26%20Status%20Digital%20samhandling.pdf](https://www.helsedirektoratet.no/om-oss/rad-og-utvalg/nasjonalt-strategirad-for-digitalisering-i-helse-og-omsorgssektoren/_/attachment/inline/c7687565-bb28-430b-81eb-b2a69a11ae24:2cf033bd5f610b8243485a674109c2152069f9d3/Vedlegg%204A%20Sak%2036-26%20Status%20Digital%20samhandling.pdf)

enda tettere oppfølging av innføringsløpene. EPJ-systemene er tilrettelagt for samhandlingen, eller er i ferd med å bli skiftet ut med mer moderne systemer som er bedre egnet for digital samhandling. Brikkene er i ferd med å falle på plass.

- **Pasientens journaldokumenter** er delvis innført, planlagt ferdigstilt i 2029
- **Pasientens prøvesvar** er delvis innført, planlagt ferdigstilt i 2029
- **Pasientens legemiddelliste** er delvis innført, planlagt ferdigstilt i 2029
- **Pasientens kritiske informasjon** er delvis innført, planlagt ferdigstilt i 2029
- **Digitalt helsekort for gravide** er delvis innført, planlagt ferdigstilt i 2027

I tillegg kommer EHDS pasientoppsummering i 2029.

Som for journalområdet i kommunene må dette få tid til å virke, og først etter nasjonale statistikker for 2030, f.eks. Helsedirektoratets helsepersonellundersøkelse om digitalisering i helse- og omsorgstjenesten, som kanskje publiseres våren 2031, vil en sitte med et mer representativt bilde og et oppdatert grunnlag for nye nasjonale digitaliseringsmål og -strategier.

### Utfordringene som gjenstår

Det er fortsatt en utfordring at helseopplysninger ikke alltid følger pasienten. Det er en naturlig konsekvens av en helsetjeneste med mange selvstendige virksomheter som velger de løsningene som passer best for sine behov. Alternativet, ett system for alle, er verre, og utvalget avviser det med rette (se punkt 5). Utfordringen er i ferd med å bli løst gjennom en kombinasjon av nasjonale e-helseløsninger og innovasjon i næringen.

Framover er den største utfordringen ***ikke*** standardisering, men innovasjon og spredning. Vi har tilstrekkelige standarder og rammeverk, som HL7 FHIR, OpenEHR og SNOMED CT, og både helsetjenesten og leverandørene har kompetanse på å bruke dem. Det som mangler, er at nye og gode løsninger tas i bruk og spres raskt nok, både i Norge og internasjonalt.

## 2. Hva virker, og hva virker ikke?

Utvalget drøfter hvordan IKT-funksjonen bør organiseres, men drøfter i liten grad erfaringene med de strukturene vi allerede har. Vi mener erfaringene fra norsk e-helse viser et tydelig mønster når man ser på to forhold: hvor mange virksomheter en struktur skal betjene, og hvor bredt oppdraget er.

Utgangspunktet er at grensene for digital samhandling følger organiseringen av helsetjenesten. Conways lov sier at organisasjoner som utformer systemer, lager systemer som speiler organisasjonens egne kommunikasjonsstrukturer.<sup>2</sup> Er organiseringen lite effektiv, blir IT-systemene det ofte også. Erfaringene fra norsk e-helse både bekrefter og utfordrer dette. Mye av digitaliseringen følger de organisatoriske strukturene, men noen få strengt prioriterte nasjonale initiativ med avgrenset oppdrag har lykkes svært godt på tvers av dem.

|                           | Smalt fokus                                                                                                                                                                                                      | Bredt fokus                                                                                                                                                                                                                                              |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| <b>Få virksomheter</b>    | Gode resultater, men liten effekt i stor skala. Eksempel: de fleste piloter og lokale utprøvinger.                                                                                                               | Gode resultater og høy innovasjonstakt. Eksempel: kommuner som har gått foran med velferdsteknologi og responssentre, kommunesamarbeidene om ny EPJ og helseforetak som har drevet innovasjon på egen hånd, som Nordlandssykehuset og Sykehuset Østfold. |
| <b>Mange virksomheter</b> | Reelle gevinster innenfor et avgrenset område. Eksempel: nasjonale e-helseløsninger som eResept, Pasientes legemiddelliste, vaksineoversikten, digitalt helsekort for gravide og tale til utkast hos fastlegene. | Lange og byråkratiske prosesser og manglende resultater. Eksempel: Akson, store regionale IKT-programmer og forslaget om å gi Norsk helsenett et større oppdrag.                                                                                         |

Mønsteret er enkelt. Skal en organisasjon ha helhetsansvar for en tjeneste, må den være liten nok til å være nær tjenesten. Skal en organisasjon betjene mange virksomheter, må oppdraget være smalt og tydelig avgrenset. En reform bør derfor ta utgangspunkt i det som virker, og endre det som ikke virker.

Pasientens legemiddelliste illustrerer dette. Løsningen har et avgrenset oppdrag og vil gi store gevinster, men det har gått mer enn ti år siden den første konseptutredningen. Vi mener årsaken er at oppmerksomheten og ressursene i mellomtiden i stor grad har gått til initiativer med bredt oppdrag for mange virksomheter. Hadde innsatsen vært

<sup>2</sup> Melvin E. Conway: How Do Committees Invent? Datamation, april 1968.

konsentrert om det avgrensede oppdraget, mener vi legemiddellisten kunne vært ferdig innført på halve tiden.

Utvalgets forslag om regionale IKT-virksomheter som skal anskaffe, drifte og forvalte løsninger for både kommuner og helseforetak (kap. 32.16, s. 405), havner i ruten med mange virksomheter og bredt oppdrag. Det samme gjelder forslaget om å utvikle Norsk helsenett til et bredt nasjonalt e-helseselskap. Vi har allerede sett hvordan slike modeller fungerer. De bør ikke skaleres til alle landets kommuner.

## 3. Teknologien er en muliggjører, ikke et hinder

Teknologien blir mer verdt framover, og den kan støtte alle organisasjonsformer. Men noen organisasjonsformer er bedre egnet enn andre til å utnytte den.

### Programvare som tjeneste gir skala uten sentralisering

Når programvaren leveres som tjeneste, har leverandøren ansvaret for både utvikling, drift, overvåking og sikkerhet, og forbedringer leveres kontinuerlig til alle kunder. Det gir fleksibilitet, skala og sikkerhet, og det gjør det mulig å legge beslutningsmakten nær tjenesten og samtidig beholde skalafordelene.

Som eksempel leverte Kernel-selskapet Aidn i oktober 2026 en ny programvareversjon i gjennomsnitt hver 5,7 time. Det tok i gjennomsnitt 13,3 timer fra en forbedring var ferdig utviklet til den var i bruk hos helsevirksomhetene, og tilgjengeligheten var 100,00 prosent (oppdatert siden vårt høringssvar om NOU 2026:6). Med en slik leveransemodell er skalering av digitale innovasjoner ikke lenger en praktisk barriere. Når én kommune har tatt i bruk en ny funksjon, er den tilgjengelig for alle.

Utviklingen betyr også at driftsoppgavene i offentlige IKT-organisasjoner blir færre. Det tilsier at mer ansvar bør tilbake til helsevirksomhetene, ikke at flere oppgaver samles i nye regionale IKT-virksomheter.

### Kunstig intelligens krever korte tilbakemeldingssløyfer

Kunstig intelligens er et paradigmeskifte som treffer både programvareleverandørene og produktene deres. Mye funksjonalitet som tidligere ikke var mulig, er nå mulig. KI-basert tale-til-utkast for dokumentasjon av helsehjelp nådde nær full utbredelse blant fastlegene, om lag 5 000 fastlegelister, i løpet av under to år etter at det første kommersielle produktet var tilgjengelig. KI kan gi svært store gevinster, men bare med en organisering som gir korte tilbakemeldingssløyfer mellom brukere og utviklere, og rask læring. Organisasjoner med mange beslutningsledd bruker langt lengre tid.

Konkrete spesifikasjoner skalerer, abstrakte standarder gjør det ikke

Utvalget legger stor vekt på obligatoriske standarder (kap. 32.16). Vi støtter at gode løsninger gjøres obligatoriske. Men det er ikke organisatoriske eller abstrakte standarder fra ISO, IEC og Standard Norge som utløser skalering. Det er konkrete spesifikasjoner, enten de kommer fra leverandørene eller fra de nasjonale e-helseløsningene til Norsk helsenett. Alle grensesnitt (API) for Aidn er for eksempel åpent tilgjengelige på utviklerportalen open.aidn.no. Framover bør staten slippe innovasjonen løs og gjøre løsninger som har vist seg å fungere obligatoriske, framfor å forhåndsdefinere nye abstrakte standarder, prinsipper eller referansearkitekturer.

Utvalget peker på lukkede grensesnitt som en barriere for samhandling (kap. 15.6.2, s. 212). Vi er enige i at åpne grensesnitt er en forutsetning, og mener det bør være et krav til alle løsninger i helse- og omsorgstjenesten, også til løsninger som offentlige virksomheter utvikler selv. Men her ligger utvalgets situasjonsbeskrivelse delvis bak samtiden. Krav om åpne grensesnitt har vært absolutte i nær alle nyere anskaffelser de siste årene. Det er dog et naturlig etterslep, da mange installerte programvareprodukter i sektoren ennå ikke er fullt over på nåtidens teknologi og driftsmodeller.

Norge har allerede en lagdelt samhandlingsarkitektur som virker

Den digitale samhandlingen i Norge er bygget i lag som utfyller hverandre, uavhengig av hvilket journalsystem den enkelte virksomhet bruker:

- Meldingsutveksling er arbeidshesten. Det sendes over 200 millioner medisinske meldinger i året, som henvisninger, epikriser og svarrapporter.<sup>3</sup>
- Nasjonale behandlingsrettede helseregistre, som e-resept, kjernejournal og pasientens legemiddelliste, samler utvalgte opplysninger ett sted. Innholdet er bevisst avgrenset og fastsatt i lov og forskrift for å balansere tilgang og personvern. Dette mønsteret gjenbrukes for nye, men vel avgrensede, områder som rekvisisjoner og prøvesvar.
- Dokumentdeling via kjernejournal gir tilgang til utdypende klinisk dokumentasjon som epikriser, journalnotater og bilder på tvers av virksomheter og journalsystemer. Per november 2026 har 3 245 virksomheter lesetilgang. Bruken økte med 43 prosent fra januar 2025 til januar 2026, og leger står for over 96 prosent av oppslagene.<sup>4</sup>

<sup>3</sup> Helsedirektoratet: Nasjonal digitaliseringsmonitor – totalt antall medisinske meldinger. <https://www.helsedirektoratet.no/statistikk/nasjonal-digitaliseringsmonitor/totalt-antall-medisinske-meldinger>

<sup>4</sup> Norsk helsenett, statistikk for dokumentdeling. Antall virksomheter med lesetilgang per november 2026. Tallene for vekst og fordeling av oppslag gjelder perioden januar 2025 til januar 2026, jf. vårt innspill til Helsereformutvalget 09.04.2026.

- Lokal datadeling mellom virksomheter som samarbeider tett, er det nyeste laget. Helseplattformen har kunnet tilby dette siden innføringen og dette er nå på vei i andre helseregioner. I forsknings- og innovasjonsprosjektet ShareIT, der Nordlandssykehuset samarbeider med Helse Nord RHF, kommuner, leverandører og forskningsmiljøer, kan helsepersonell ved Nordlandssykehuset Lofoten nå se utvalgte opplysninger fra Vestvågøy kommunes journal direkte i sitt eget system. Det gjelder blant annet hvilke kommunale tjenester pasienten får, hvilke hjelpemidler pasienten bruker og hvordan pasienten fungerer i hverdagen. Kommunen har siden 2025 kunnet lese journaldokumenter fra sykehuset, og nå går informasjonen begge veier.<sup>5</sup> Se mer i egen faktaboks nedenfor.

Dokumentdelingen bygger på et internasjonalt standardisert løsningsmønster (IHE XDS), som også ventes brukt når EU innfører pliktig deling av kliniske dokumenter gjennom helsedataforordningen (EHDS) fra 2031. Opplysningene lagres bare ett sted, og pasientens ønsker om sperring håndheves der opplysningene ble nedtegnet. Modellen regnes derfor som svært personvernvennlig. For mindre virksomheter som ikke kan tilby døgnåpen tilgang til eget journalsystem, finnes allerede Norsk helsenetts dokumentlager. Utvalget omtaler ikke dokumentdelingen, som allerede er i bruk i flere tusen virksomheter.

---

<sup>5</sup> MedWatch: Journalpilot i Lofoten tar i bruk løsning fra DIPS og Aidn, 9. november 2026. <https://medwatch.no/nyheter/ehelse/article19813860.ece>

**ShareIt** er et forsknings- og innovasjonsprosjekt som har mål om å gi helsepersonell tilgang til nødvendig informasjon i sine journalsystem når de trenger det, slik at de kan ivareta pasientene på en trygg og effektiv måte. Prosjektet er finansiert gjennom Norges Forskningsråds «Pilot Helse»-program.

Partnere i «Pilot Helse»-prosjektet er blant annet Nordlandssykehuset, DIPS, Aidn, Vestvågøy kommune, Helse Nord RHF, SINTEF Digital og Cambridge University. Helse Nord IKT og NHN er også involvert.

Prosjektet startet i 2024 og fikk første del av løsningen i drift i 2025 da informasjon fra sykehusets journal ble gjort tilgjengelig direkte i kommunens journalsystem. Deretter har sykehusets journalsystem blitt integrert med kommunens journalsystem, og fra høsten 2026 har bl.a. kommunens sykepleiesammenfatning, pasientens funksjonsnivå og behov for hjelpemidler mm blitt gjort tilgjengelig for sykehuset. Ytterligere informasjonsdeling vil etableres ut ifra hva som gir mest nytte for helsepersonell.

Nordlandssykehuset og kommunen beskriver det selv som en enkel løsning på et gammelt problem; at relevant og nødvendig informasjon ikke var tilgjengelig når en trengte det og at helsepersonell derfor måtte bruke mye tid på telefoner, leting og venting. I tillegg til mye uønsket tidsbruk innebar dette også betydelig pasientrisiko. Forberedelser kan nå starte i forkant av at pasienten ankommer, oppdatert informasjon er raskt tilgjengelig, og dobbeltarbeid unngås.

Informasjonsdelingen benytter både nasjonale felleskomponenter som Pasientens journaldokumenter i Kjernejournal, og åpne standardiserte FHIR API direkte fra journalsystemene. Et hvilket som helst annet journalsystem kan benytte de samme API'ene, f.eks. Aidns åpne API'er som er publisert her: <https://open-docs.aidn.no>. Helseld fra Norsk Helsenett sørger for sikker autentisering av aktørene, og informasjonsdelingen logges både på avgiver- og mottakersiden. Pasientens rettigheter til å kunne reservere seg mot deling, eller sperre mot tilgang for spesifikke personer, ivaretas. Løsningen er teknisk klar for å gå i produksjon i alle helseregioner.

<https://www.inovacare.no/share-it>

Flaskehalsen er organisatorisk og ledelsesmessig, ikke teknisk eller juridisk

Utvalget skriver at det er «lite eller ingen digital samhandling mellom helse- og omsorgstjenestene, ut over de nasjonale løsningene» (kap. 15.6.2, s. 212). Utvalget har imidlertid en upresis rotårsaksanalyse. Den tekniske og semantiske samhandlingsevnen er i praksis på plass, og den organisatoriske kommer på plass igjennom innføringsprosjektene. Det som hindrer oss fra å komme dit, er uklare beslutningslinjer og at ikke helsevirksomhetene blir fulgt opp på å ta nye muligheter i bruk. Ingen blir holdt til ansvar for at mulighetene ikke blir utnyttet.

Pasientjournalloven skal sikre både at nødvendige opplysninger er tilgjengelige for helsepersonell, og at personvernet ivaretas. I mange år ble konfidensialitet prioritert foran tilgjengelighet ved minste usikkerhet. Endringene i delingsplikten og taushetspliktbestemmelsene, jf. Prop. 154 L (2025–2026), trådte i kraft 1. juli 2026 og flytter denne balansen. Utvalget omtaler endringene (kap. 3, s. 69, og kap. 29.3.2, s. 347), men drøfter i liten grad hva de betyr for utfordringsbildet. Det som gjenstår, er først og fremst å ta mulighetene i bruk. Allerede i 2024 henstilte vi departementet om å følge opp lovendringen i oppdragsbrevene til spesialisthelsetjenesten, slik at opplysninger faktisk blir teknisk tilgjengelige for resten av tjenesten. Det har fortsatt ikke skjedd i tilstrekkelig grad, selv om ShareIT-piloten nå viser i praksis at slik deling lar seg gjennomføre.

Noen juridiske spørsmål gjenstår, blant annet om sammenstilling av helseopplysninger til styringsformål på tvers av virksomheter. Vi støtter utvalgets anbefaling om å gjennomgå hjemlene for dette (kap. 32.16).

Endres organisering og finansiering, følger programvaren med. Moderne løsninger er ikke til hinder for nye samarbeidsmodeller som nærhelsetjenester eller nye ansvarsdelinger mellom kommuner og helseforetak. Teknologien står ikke i veien. Den står klar og venter på at ledelsen og organiseringen tar den igjen.

## 4. Kernels anbefalinger

Den beste organiseringen av IKT-ansvaret er desentralisert, med samme felles ledelse som for alle andre innsatsfaktorer for tjenesten. Kompetent ledelse og håndterlige organisasjonsstørrelser er avgjørende for god teknologiledelse. Utvalget slår selv fast at ansvaret for innføring av digitale løsninger, forsvarlig bruk *og* gevinstrealisering skal ligge hos helse- og omsorgsvirksomhetene (kap. 29.6, s. 354). Vi er helt enige, og anbefalingene våre følger av dette prinsippet.

Utvalgets mandat legger til grunn at egne rettssubjekter skal ha sørge-for-ansvar, faglig autonomi og selvstendig budsjett- og resultatansvar.<sup>6</sup> Vi mener teknologi må regnes som en del av den faglige autonomien, fordi teknologi i dag er en integrert del av all virksomhetsutvikling. Når ansvaret for teknologien ligger sammen med ansvaret for helsehjelpen, blir konfidensialitet og tilgjengelighet vektet balansert, og teknologibudsjettet kan vurderes direkte opp mot andre kostnader og inntekter.

### La kommunene beholde kontrollen over egen IKT

Kommunene har de siste årene vist at de kan samle seg om prosjektforløpene rundt behov og krav, mens den langsiktig viktige kompetansen om kontrakt, innføring, kontinuerlig forbedring og gevinstrealisering blir værende nært tjenesteutøvelsen i den enkelte kommune. Det er denne modellen reformen bør bygge videre på. Poenget er ikke å kjøpe mer samlet, men å samordne etterspørselen. Rammeavtaler passer for standardiserte produkter og driftstjenester. Kjernesystemer og komplekse tjenester bør møtes med koordinert etterspørsel, gjenbrukbare krav og felles retningslinjer.

Vi mener derfor at dagens regionale IKT-foretak ikke bør utvides til å levere tjenester til kommunene. Utvalget anbefaler at bruken skal være frivillig og avtalebasert (kap. 32.16, s. 405), men frivilligheten blir fort illusorisk når det offentlige både eier leverandøren og setter rammene. Jo flere mellomledd som innføres mellom bruker og leverandør, jo mer formalisme, dokumentasjon og kontroll følger med. Beslutningsfragmenteringen øker, endringstakten synker, og gjennomføringstiden forlenges.

### Legg IKT i spesialisthelsetjenesten nærmere tjenesten

Spesialisthelsetjenesten har gjennom mange år hatt et høyere investeringsnivå i teknologi enn kommunene. IT-kostnadene utgjør om lag 5,3 prosent av de samlede kostnadene i helseforetakene, mot 2,6 prosent i kommunenes helse- og omsorgstjenester,<sup>7</sup> og helseregionene brukte over 12,5 milliarder kroner på IKT i 2024.<sup>8</sup> Det har gitt robuste driftsmiljøer og høy teknisk kompetanse. Samtidig mener vi det burde vært mulig å få enda mer ut av investeringene.

I spesialisthelsetjenesten har regionale IKT-organisasjoner ansvaret for kontrakter, drift og forvaltning, mens sykehusene og helsepersonellet er brukerne og har ansvaret for den kliniske tjenesten. I kommunene er avstanden mellom kunde og bruker kortere, og ansvaret for helsetjenesten og teknologien ligger oftere i samme linje. Overgangen til

<sup>6</sup> Mandat for Helsereformutvalget. <https://nettsteder.regjeringen.no/helsereformutvalget/mandat/>

<sup>7</sup> Oslo Economics: Kartlegging av kostnader knyttet til e-helse i norske kommuner. Utredning på oppdrag fra KS, oktober 2022, s. 18.

<sup>8</sup> Helsedirektoratet: Ressursbruk på IKT i helseregionene og nasjonale virksomheter 2024. <https://www.helsedirektoratet.no/rapporter/ressursbruk-pa-ikt-i-helseregionene-og-nasjonale-virksomheter-2024>

programvare som tjeneste har gått raskere i kommunene enn i spesialisthelsetjenesten, trolig fordi spesialisthelsetjenesten krever større omstilling i de offentlige IKT-organisasjonene.

Uavhengig av hvordan spesialisthelsetjenesten organiseres i framtiden, mener vi det er avgjørende med

- tydelig kobling mellom ansvaret for helsetjenesten og ansvaret for teknologien
- kortere beslutningslinjer mellom behovene i tjenesten og utviklingen av løsninger
- tettere samarbeid mellom teknologileverandørene og de kliniske miljøene.

De fleste beslutninger om IKT bør derfor tas av ledelsen i det enkelte helseforetak. Samarbeid med kommunene i helsefellesskap og nærhelsetjenester bør være frivillig, og det samme gjelder regionalt eller nasjonalt samarbeid, for eksempel om infrastruktur. Frivillig bruk av dagens regionale IKT-foretak vil også øke overgangen til programvare som tjeneste og gi hurtigere innovasjonstakt.

#### Behold Norsk helsenetts oppdrag som i dag

Norsk helsenett bør fortsette den gradvise utbyggingen av nasjonale tjenester med tydelige oppgaver knyttet til brukerbehov. Dette har vært en stor suksess. Det er knyttet stor risiko til å gi Norsk helsenett et større oppdrag eller større skala.

Utvalget anbefaler at Norsk helsenett skal opprette og drifte en nasjonal plattform for deling av helseopplysninger, også til sekundærformål, med dataansvar for behandlingen gjennom plattformen. Utvalget anbefaler også å utrede om Norsk helsenett kan bli et nasjonalt e-helseselskap, Digital Helse (kap. 32.16, s. 403–404), og drøfter om rollen kan omfatte «nasjonal skalering av innovasjoner» (kap. 29.5, s. 352).

Vi mener en nasjonal delingsplattform må avgrenses til konkrete og prioriterte bruksområder der nasjonal deling gir dokumentert helsefaglig nytte, og bygge videre på den lagdelte samhandlingsarkitekturen vi allerede har. Utvalget legger til grunn at virksomheten som drifter plattformen, skal behandle kopier av helseopplysningene fra helsevirksomhetenes systemer (kap. 29.4.2, s. 350). Det er et vesentlig skifte fra dokumentdelingen, der opplysningene lagres ett sted og pasientens sperringer håndheves hos kilden. Utvalget nevner at det må avklares om opplysningene skal lagres i plattformen og hvor lenge (s. 351), men drøfter ikke forholdet til dokumentdelingen som allerede er etablert. Vi mener plattformen bør bygge på oppslag hos kilden framfor sentrale kopier, og at den ikke bør utvikles til en generell nasjonal dataplattform. All erfaring tilsier at slike plattformer blir store pengesluk med lange tidslinjer.

Dataansvaret skal ligge så nær tjenesten som mulig. For de nasjonale felles e-helseløsningene må dermed Helsedirektoratet fortsette å være dataansvarlig.

### Staten bør styre gjennom rammer og ikke konkurrere med næringen

Staten styrer best gjennom strategi, virkemidler og tydelige rammer, ikke ved å bli leverandør selv. OECD, som utvalget viser til, advarer mot desentralisert digitaliseringsansvar uten en overordnet nasjonal ramme (s. 215). Vi er enige. Staten skal sette rammene, og helsetjenesten som er ansvarlige for helsehjelpen skal eie behovene og utviklingen. Utvalget peker på uklare roller mellom Helsedirektoratet og Norsk helsenett (kap. 15.5, s. 211). Vi støtter fullt ut at rollene ryddes, og mener oppryddingen også bør omfatte Folkehelseinstituttet og KS.

Det bør slås fast at det er private leverandørers ansvar å utvikle IKT-løsninger, og at det offentlige ikke skal konkurrere med det private. «Kjøp når du kan, bygg når du må» gjentas ofte fra politisk hold, men må også følges opp i praksis. Når staten både setter rammene og konkurrerer i markedet, oppstår rollekonflikter og usikkerhet. Leverandørene holder igjen investeringene akkurat når de trengs mest. De store investeringene i ny kommunal EPJ de siste årene har kun vært mulige fordi leverandørene har hatt forutsigbarhet om at kommunene vil kjøpe i markedet.

Utredningen inneholder flere forslag som kan gjøre staten til konkurrent. De regionale IKT-virksomhetene skal inngå rammeavtaler med leverandører og samtidig «konkurrere med private leverandører» (s. 405). Utvalget drøfter om bruk av delingsplattformen skal være pliktig, og peker på at anskaffelsesreglene ikke får anvendelse for kommunene dersom løsningen tilbys gratis (kap. 29.4.2, s. 351). I tillegg foreslås det at Norsk helsenett få et selvstendig dataansvar, også for sekundærbruk, uten selv å være en helsevirksomhet. En statlig aktør med pliktig bruk, gratis tilbud og eksklusiv tilgang til helsedata vil få et varig og urettmessig konkurransefortrinn. Tilgang til data for forskning og utvikling er en av de største utfordringene for norske helseteknologiselskaper. Utvalget skriver selv at løsningen må vurderes opp mot statsstøtteregelverket (s. 351). Den vurderingen må gjøres før det fattes beslutninger.

Dersom offentlige aktører skal tilgjengeliggjøre helsedata for sekundærbruk, må tilgangen være likeverdig for offentlige og private aktører. Nasjonal skalering av innovasjoner bør skje gjennom leverandørmarkedet og gjennom konkrete nasjonale spesifikasjoner, ikke ved at statlige aktører overtar og videreutvikler løsninger selv. Alt annet vil være i strid med regjeringens mål om å utvikle helsenæringen som vekst- og

eksportnæring.<sup>9</sup> Ingen helseteknologibedrift lykkes internasjonalt uten en solid posisjon i hjemmemarkedet.

### Følg opp lovendringene og finansier innføringen

Departementet bør, som eier av spesialisthelsetjenesten, følge opp lovendringene fra 1. juli 2026 gjennom oppdragsbrevene, slik at helseopplysninger blir teknisk tilgjengelige for resten av tjenesten. Kostnadene ved å ta i bruk nasjonale løsninger må budsjetteres hos virksomhetene som skal innføre dem. Det er i dag i liten grad tilfelle, og det er en viktig årsak til at innføringen tar uforholdsmessig lang tid.

Vi støtter utvalgets anbefaling om at delingsplikten spesifiseres til å gjelde digital deling i tilnærmet sanntid (kap. 32.16).

## 5. Kommentarer til andre konkrete forslag

### Riktig å avvise ett felles journalsystem

Utvalget har gjort en riktig vurdering av fordeler og ulemper ved å dele helseopplysninger gjennom ett og samme datasystem for hele helse- og omsorgstjenesten (kap. 29.4.1, s. 348). Utvalget skriver at alternativet går lenger i standardiseringen enn nødvendig, at det gir sterke og kostbare bindinger til én eller få leverandører, og at gevinstene kan oppnås uten et felles journalsystem. Vi er enige.

### Private avtaleparter bør ikke pålegges offentlige løsninger

Utvalget drøfter om kommuner og helseforetak kan forplikte private helsevirksomheter de har avtale med, til å bruke de samme løsningene som de offentlige virksomhetene (kap. 29.6, s. 354). Det vil i praksis lukke store deler av markedet for andre leverandører og svekke innovasjonen. Utvalget anbefaler det ikke, og vi mener det heller ikke bør utredes videre. Kravet til private avtaleparter bør være at løsningene oppfyller nasjonale spesifikasjoner for samhandling.

### En digital førstelinje forutsetter avklart ansvar for helsehjelpen og bør leveres av leverandørindustrien for å sikre innovasjon

Utvalget anbefaler en digital førstelinje med KI-løsninger for persontilpasset informasjon og rådgivning, med Helsenorge som inngangsport (kap. 32.16, s. 403). I kapittel 21 foreslås det at det faglige ansvaret legges til Helsedirektoratet (s. 291), og en offentlig KI-basert rådgivningstjeneste er allerede under utvikling (kap. 29.2.1, s. 344). Ambisjonen er tidsriktig, men gjennomføringsmodellen er ikke uten vanskeligheter.

---

<sup>9</sup> Meld. St. 18 (2018–2019) Helsenæringen – Sammen om verdiskaping og bedre tjenester.

Det er helsepersonell som gir helsehjelp, og helsevirksomheter som har ansvaret for at helsehjelpen er forsvarlig. Verken Helsedirektoratet eller Norsk helsenett er helsevirksomheter. Skal en digital førstelinje gi personlige helseråd, og ikke bare generell informasjon, må det være avklart hvem som har ansvaret for rådene.

Programvare som gir personlige helseråd, symptomvurdering eller triage, vil etter all sannsynlighet være medisinsk utstyr minst i klasse IIa etter forordningen om medisinsk utstyr (MDR).<sup>10</sup> Det forutsetter et omfattende kvalitetssystem, dokumentert produktutvikling, klinisk evaluering og markedsovervåking. Når myndighetene utvikler en slik løsning selv, tar de rollen som produsent av medisinsk utstyr rettet mot innbyggerne. Leverandørindustrien har allerede denne kompetansen. Å kjøpe konsulenttjenester for å utvikle egne offentlige produkter bygger ikke norsk helsenæring. Kjøp av programvareprodukter vil derimot gjøre det.

Vi ser fram til den videre prosessen og stiller gjerne til dialog med departementet og andre aktører i høringsperioden.

Med vennlig hilsen

![Signature: handwritten blue ink signature on white background.](015-kernel-as/0d12326490dcf2fb15b925ccac8d3f27_img.jpg)

Thomas Smedsrud  
CEO KERNEL AS

---

<sup>10</sup> Forordning (EU) 2017/745 om medisinsk utstyr (MDR), vedlegg VIII, regel 11.