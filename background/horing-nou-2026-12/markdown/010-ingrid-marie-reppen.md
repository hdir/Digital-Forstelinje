---
focus: HNOU12-010
entities:
- id: HNOU12-010
  type: http://www.w3.org/ns/prov#Entity
  metadata:
    title: 'Høringssvar fra Ingrid Marie Reppen – NOU 2026: 12 Én helsetjeneste'
    document_type: consultation_response
    information_categories:
    - stakeholder_view
    - proposal_or_measure
    - research_or_method
    - implementation_or_operations
    - evaluation_or_effects
    - privacy_or_data_protection
    - recommendation
    language: nb
    abstract: Avsenderen foreslår et 16-ukers pilotprosjekt med systematisk kartlegging av ressursbruk,
      kapasitet og flaskehalser i ett sykehus og samarbeidende kommuner, med eget delprosjekt om operasjonskapasitet.
      Forslaget beskriver kombinerte datainnsamlingsmetoder, operasjonsanalyse ved et uavhengig tverrfaglig
      team, resultatmåling, personvernhensyn og utprøving og evaluering av tiltak.
    subject:
    - ressursutnyttelse
    - kapasitet
    - pasientforløp
    - operasjonsanalyse
    - pilotprosjekt
    - ventetider
    accessRights: web_published
    web_published: true
    status: current
    metadata_confidence: high
    format: md
    localPath: background/horing-nou-2026-12/markdown/010-ingrid-marie-reppen.md
    notes: 'Svartype: Med merknad. Kategori på regjeringen.no: Privatperson. Står ikke på adresselisten.
      Kategori: privatperson: innspill fra enkeltperson uten oppgitt yrkesrolle i helsetjenesten eller
      organisasjonstilknytning.'
    issued: '2026-12-10'
  qualifiedAttribution:
  - agent: agent-be9f9d28-eae8-530d-9620-737fbba822bf
    hadRole: http://purl.org/dc/terms/creator
  - agent: agent-f97e4e16-8911-5146-bf37-820224e34baa
    hadRole: http://purl.org/dc/terms/publisher
  wasGeneratedBy: CONVERT-HNOU12-010
  wasDerivedFrom:
  - ORIG-HNOU12-010
- id: ORIG-HNOU12-010
  type: http://www.w3.org/ns/prov#Entity
  metadata:
    format: html
    localPath: background/horing-nou-2026-12/input/010-ingrid-marie-reppen.html
    onlineUrl: https://www.regjeringen.no/no/dokumenter/horing-nou-202612-en-helsetjeneste/id3190689/?uid=9abebc22-bc69-4b81-828b-74e3ca5b295c
    onlineStatus: verified
    retrievedDate: '2026-12-14'
    notes: 'Svartekst fra svarsiden, lagret som HTML med overskrift og svarinformasjon. SHA-256: f08ca005136b6d0279113646ef341599bfa50cbccd0ff739b588a0eebf883055.'
  wasGeneratedBy: SVAR-HNOU12-010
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
  - ORIG-HNOU12-010
agents:
- id: agent-be9f9d28-eae8-530d-9620-737fbba822bf
  type: http://www.w3.org/ns/prov#Person
  name: Ingrid Marie Reppen
  stakeholder_category: privatperson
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
- id: SVAR-HNOU12-010
  type: http://www.w3.org/ns/prov#Activity
  label: 'Utarbeidelse av høringssvar til NOU 2026: 12 Én helsetjeneste'
  used:
  - NOU-2026-12
  - HORING-NOU-2026-12
  wasAssociatedWith:
  - agent-be9f9d28-eae8-530d-9620-737fbba822bf
- id: CONVERT-HNOU12-010
  type: http://www.w3.org/ns/prov#Activity
  label: Konvertering til Markdown med Datalab Marker API
  used:
  - ORIG-HNOU12-010
  wasAssociatedWith:
  - agent-788ff7a7-0fe4-5342-b481-42ca53461e0a
  - agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4
  startedAtTime: '2026-12-14T13:38:07Z'
  endedAtTime: '2026-12-14T13:38:24Z'
---

## Høringssvar fra Ingrid Marie Reppen

Høring – NOU 2026:12 Én helsetjeneste. Dato: 2026-12-10. Svartype: Med merknad.

Et gjennomføringsforslag til forbedringer av tjenester i Helsesektoren

# GJENNOMFØRINGSFORSLAG

Systematisk kartlegging av ressursbruk,kapasitet og flaskehalser i helse- og omsorgstjenestene

Forslag til pilotprosjekt for Helse- og omsorgsdepartementet

## 1. Formål og hovedidé

Dette forslaget beskriver hvordan en systematisk kartlegging av ressursbruk, arbeidsprosesser og pasientforløp kan gjennomføres i norsk spesialist- og kommunehelsetjeneste. Målet er å finne ut hvor kapasitet går tapt, hva som skaper unødvendig venting og dobbeltarbeid, og hvordan tilgjengelig personell, lokaler, utstyr og tid kan brukes bedre – uten å svekke kvalitet, pasientsikkerhet eller arbeidsmiljø.

Utgangspunktet er en erfaring fra et MPA-studium med samlinger i Karlstad i 2012. Der ble det presentert et svensk kartleggingsarbeid, slik det huskes, der en matematiker analyserte helsetjenester ved å kombinere intervjuer med ansatte på ulike nivåer og innsamlede data. Arbeidet skal også ha satt søkelys på operasjonsstuer som stod ledige og personell som ikke ble utnyttet fullt ut, samtidig som pasienter ventet på behandling. Det konkrete svenske sykehuset og prosjektet er ikke identifisert, og erfaringen omtales derfor som bakgrunn og inspirasjon, ikke som dokumentert effekt eller verifisert prosjektreferanse.

## 2. Hva pilotprosjektet skal svare på

- Hvordan fordeler faktisk arbeidstid seg mellom pasientrettet arbeid, dokumentasjon, koordinering, logistikk, venting og andre oppgaver?
- Hvor i pasientforløpene oppstår køer, forsinkelser, unødvendige overganger og gjentatt arbeid?
- Når er personell, lokaler og utstyr tilgjengelig – og i hvilken grad er disse ressursene tilgjengelige samtidig?
- Finnes det kapasitet som ikke blir brukt fordi planlegging, bemanning, pasientforberedelser, logistikk eller sengekapasitet ikke er samordnet?
- Hvilke endringer kan gi bedre pasientflyt, kortere ventetider og bedre

arbeidsvilkår innenfor forsvarlige rammer?

## 3. Forslag til pilotens omfang

Start med ett større sykehus og to–tre samarbeidende kommuner. Velg tre til fem pasientforløp som går på tvers av avdelinger og tjenestenivåer. Eksempler kan være eldre med akutt sykdom, pasienter som venter på kommunale tjenester etter sykehusopphold, pasienter med kroniske og sammensatte behov, samt pasienter som trenger rehabilitering.

I tillegg bør operasjonsvirksomheten velges som et eget, tydelig avgrenset analyseområde. Dette gir piloten et konkret sted å undersøke sammenhengen mellom tilgjengelig kapasitet, planlegging, bemanning, utstyr, sengeplasser og ventetider.

## 4. Datainnsamling – fem metoder som kombineres

### 4.1 Tids- og aktivitetsregistrering

Registrer hvordan utvalgte yrkesgrupper bruker arbeidstiden gjennom representative vakter og ukedager. Aktivitetskategorier kan omfatte direkte pasientarbeid, dokumentasjon, administrasjon, telefoner og koordinering, transport og logistikk, leting etter utstyr eller informasjon, avbrudd, venting og dobbeltarbeid. Bruk korte registreringsintervaller der det er hensiktsmessig, men unngå unødig rapporteringsbelastning. Suppler med tidsstempler fra eksisterende systemer.

### 4.2 Intervjuer med ansatte og ledere

Gjennomfør strukturerte intervjuer på tvers av yrkesgrupper og nivåer. Spør blant annet: Hvilke oppgaver tar uforholdsmessig mye tid? Hvor oppstår venting? Hvilke oppgaver gjentas? Hva hindrer medarbeiderne i å bruke kompetansen sin? Hvor svikter informasjonsflyt og samhandling? Hvilke konkrete endringer ville gjort arbeidet enklere og pasientforløpet bedre? Be om konkrete eksempler, ikke bare generelle vurderinger.

### 4.3 Observasjon av arbeidsprosesser

La opplærte, uavhengige observatører følge utvalgte arbeidsprosesser. Registrer når oppgaver starter og avsluttes, overleveringer, avbrudd, venting, omarbeid og årsakene til at arbeidet stopper opp. Observasjon skal rette seg mot system og arbeidsflyt, ikke individuell prestasjonsmåling.

### 4.4 Analyse av eksisterende data

Utnytt relevante data fra pasientadministrative systemer, journalsystemer, operasjonsplanlegging, bemannings- og turnussystemer, ventelister,

avlysningsregistreringer, sengebelegg og aktivitetsdata. Kartlegg hvilke data som finnes, kvaliteten på dem og om tidsstempler kan kobles sammen på en forsvarlig måte. Unngå å etablere nye registreringer dersom eksisterende data kan gi svaret.

### 4.5 Pasient- og pårørendeerfaringer

Innhent erfaringer om venting, gjentatte opplysninger eller undersøkelser, manglende informasjon, overganger og opplevelsen av sammenheng. Bruk eksisterende brukerundersøkelser der de er relevante, og suppler med målrettede samtaler eller intervjuer.

## 5. Særskilt analyseområde: operasjonskapasitet

Operasjonsvirksomheten bør være et prioritert delprosjekt. Den svenske erfaringen som ble presentert i Karlstad, slik den huskes, la særlig vekt på operasjonsstuer som stod ubenyttet og personell som ikke ble utnyttet fullt ut, samtidig som pasienter ventet på operasjon. Dette peker på behovet for å undersøke om kapasitet, bemanning og planlegging er tilstrekkelig samordnet.

Kartleggingen bør minst omfatte:

- Planlagte og faktisk gjennomførte operasjonsstuetimer, fordelt på ukedag og tidspunkt.
- Tidspunkt for første operasjon, forsinkelser ved oppstart, skifte-/klargjøringstid og avslutning.
- Avlyste operasjoner, tidspunkt for avlysning og dokumentert årsak.
- Perioder der operasjonsstue er tilgjengelig, men nødvendig personell, utstyr eller pasient ikke er klart – og omvendt.
- Tilgjengelighet og samtidighet for kirurg, anestesipersonell, operasjonssykepleiere og annet nødvendig personell.
- Tilgang til utstyr, sterilforsyning, pre- og postoperativ kapasitet, intensiv-/overvåkingsplasser og ordinære sengeplasser.
- Hvordan akuttberedskap, hastegrad, medisinsk forsvarlige pauser, rengjøring, vedlikehold, ferie og arbeidstidsbestemmelser påvirker kapasiteten.

Analysen bør koble sammen operasjonsstue, nødvendig team, utstyr, pasient og kapasitet før og etter operasjonen. En ledig operasjonsstue er ikke automatisk en reelt tilgjengelig operasjonstime: alle nødvendige ressurser må være tilgjengelige samtidig, og aktiviteten må være medisinsk forsvarlig.

Det bør utvikles en timebasert kapasitetsoversikt som viser planlagt kapasitet, faktisk bruk, årsaker til ubrukt tid og mulige tiltak. Analysen må skille mellom nødvendig reservekapasitet og kapasitet som går tapt på grunn av forhold som kan påvirkes gjennom bedre planlegging eller koordinering.

## 6. Matematisk analyse og operasjonsanalyse

Et uavhengig analyseteam med kompetanse i matematikk, statistikk og operasjonsanalyse bør ha ansvar for å sammenstille datakildene og teste mulige forklaringer. Teamet bør ikke bare beskrive aktivitet, men analysere årsakssammenhenger og modellere hvordan endringer kan påvirke kapasitet og pasientflyt.

- Tids- og variasjonsanalyse: hvordan aktivitet og arbeidsbelastning varierer mellom vakter, dager og sesonger.
- Kø- og ventetidsanalyse: hvor pasienter eller oppgaver samler seg opp, og hva som driver ventetiden.
- Kapasitets- og samtidighetsanalyse: om personell, rom, utstyr og pasienter er tilgjengelige på samme tidspunkt.
- Prosess- og nettverksanalyse: hvor overleveringer, dobbeltarbeid og brudd i informasjonsflyten oppstår.
- Scenarioanalyse: hva som kan skje ved endret planlegging, oppgavefordeling, åpningstid eller samordning.

Modellene må bygge på validerte data og tydelige forutsetninger. Resultater skal presenteres med usikkerhet og begrensninger, og forslag skal prøves ut før eventuelle gevinster legges til grunn i budsjetter eller nasjonal planlegging.

## 7. Fra funn til forbedring

For hvert prioritert forbedringsområde utarbeides et kort tiltaksnotat med: dagens situasjon, dokumentert problem, bakenforliggende årsaker, foreslått endring, forventet effekt, kostnader og risiko, ansvarlig aktør og plan for evaluering. Tiltak bør prøves ut i avgrenset skala og justeres på bakgrunn av resultater og tilbakemeldinger fra ansatte og pasienter.

Eksempler kan være bedre samordning av operasjonsprogram og bemanning, tidligere avklaring av pasientforberedelser, bedre koordinering av utskrivninger, tydeligere ansvar ved overganger, forenkling av dokumentasjonsrutiner eller endret oppgavefordeling mellom yrkesgrupper.

## 8. Organisering og uavhengighet

Departementet bør gi et tydelig mandat og oppnevne en styringsgruppe med representanter fra spesialisthelsetjenesten, kommunene, fagmiljøer, ansatte og brukere. Selve kartleggingen og analysen bør utføres av et tverrfaglig analyseteam med tilstrekkelig uavhengighet til å undersøke etablerte arbeidsmåter og organisatoriske forhold.

Teamet bør samlet dekke:

- Matematikk, statistikk og operasjonsanalyse.
- Helsefaglig og klinisk kompetanse fra sykehus og kommunale tjenester.

- Organisasjons- og prosessutvikling.
- Økonomi, bemanning og virksomhetsstyring.
- Personvern, informasjonssikkerhet og forsknings-/evalueringsmetodikk.

Ansatte, tillitsvalgte, vernetjeneste og brukerrepresentanter må involveres fra planlegging til evaluering. Formålet skal være systemforbedring, ikke individuell prestasjonskontroll.

## 9. Tidsplan

| Periode              | Arbeid                                                               | Leveranse                         |
|----------------------|----------------------------------------------------------------------|-----------------------------------|
| Uke 1–2              | Mandat, pilotvalg, pasientforløp, datatilgang og personvernvurdering | Detaljert prosjekt- og måleplan   |
| Uke 3–6              | Intervjuer, observasjoner, tidsregistrering og datauttrekk           | Kvalitetssikret datagrunnlag      |
| Uke 7–10             | Matematisk analyse, kapasitets- og flaskehalskartlegging             | Analyse- og funnrapport           |
| Uke 11–13            | Utvikling og prioritering av forbedringstiltak                       | Tiltaksplan med beregninger       |
| Uke 14–16            | Sluttrapport og beslutning om utprøving                              | Pilotrapport og anbefaling        |
| Påfølgende 6 måneder | Utprøving og effektmåling                                            | Evaluering av faktiske resultater |

## 10. Måling av resultater

Resultatene bør vurderes samlet, ikke ut fra én enkelt produktivitetsindikator. Aktuelle måleområder er:

- Pasient: ventetid, avlysninger, kontinuitet, pasientsikkerhet og pasient-/pårørendeerfaringer.
- Kapasitet: faktisk bruk av operasjonsstuer, gjennomførte operasjoner, ubrukt tid med årsak, gjennomløpstid og flaskehalser.
- Personell: andel tid i pasientrettet arbeid, overtid, arbeidsbelastning, opplevd

kontroll over arbeidshverdagen og sykefravær.

- Drift og økonomi: ressursbruk per forløp, kostnader ved forsinkelser og dokumenterte gevinster etter at tiltak er prøvd ut.

Mål må justeres for pasientenes alvorlighetsgrad, behandlingsmiks, akuttberedskap og andre forhold som påvirker aktivitet. Høyere utnyttelsesgrad er ikke et mål i seg selv dersom det svekker beredskap, kvalitet eller arbeidsmiljø.

## 11. Personvern, kvalitet og forsvarlighet

Før datainnsamlingen starter, må prosjektet avklare behandlingsgrunnlag, formålsbegrensning, tilgangsstyring, dataminimering, lagringstid og eventuell behov for personvernkonsekvensvurdering. Data bør så langt mulig aggregeres eller pseudonymiseres. Individdata skal ikke brukes til å rangere eller kontrollere ansatte. Kliniske beslutninger og prioriteringer skal fortsatt bygge på medisinsk faglighet og gjeldende krav til forsvarlige tjenester.

## 12. Forventet nytte og nasjonal videreføring

Pilotens viktigste leveranse er et etterprøvbart bilde av hvor kapasitet finnes, hvor den går tapt og hvilke forhold som forklarer dette. Dersom tiltakene gir dokumenterte forbedringer uten negative konsekvenser for kvalitet, pasientsikkerhet eller arbeidsmiljø, kan metoden standardiseres og prøves ut i flere helseforetak og kommuner.

På sikt kan en slik modell gi et bedre kunnskapsgrunnlag for bemanningsplanlegging, investeringer, organisering og prioriteringer i helse- og omsorgstjenestene.

## 13. Anbefaling til Helse- og omsorgsdepartementet

Det anbefales at departementet vurderer å etablere en 16-ukers pilot med et uavhengig, tverrfaglig analyseteam. Piloten bør omfatte ett større sykehus, to–tre samarbeidende kommuner og et særskilt delprosjekt om operasjonskapasitet. Etter kartleggingen bør utvalgte tiltak prøves ut og effekten evalueres over seks måneder.

Hovedprinsippet er enkelt: Før vi konkluderer med at utfordringene først og fremst krever flere ressurser, bør vi skaffe oss bedre kunnskap om hvordan dagens ressurser brukes – og hvor organisering, planlegging og samhandling hindrer dem i å komme pasientene til gode.

Avsender: ingrid marie reppen

Dato: [Dato] 12102026

