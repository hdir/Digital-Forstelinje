---
focus: HNOU12-014-2
entities:
- id: HNOU12-014-2
  type: http://www.w3.org/ns/prov#Entity
  metadata:
    title: Design av kontrollsystem – valg av modell for å knytte finansielt ansvar til organisatoriske
      enheter i norsk sykehus – vedlegg til høringssvar fra Karl Sæbjørn Molne Kjøllesdal
    document_type: consultation_response
    information_categories:
    - stakeholder_view
    - research_or_method
    - empirical_evidence
    - economic_or_financial
    - organizational_or_governance
    language: nb
    abstract: Studien undersøker hva kliniske enheter i et stort norsk sykehus holdes finansielt ansvarlig
      for. Den konkluderer med at det finansielle ansvaret er uklart, at det er risiko ved å eksperimentere
      med ansvarsmodeller, og at det trengs normer for god formuesforvaltning.
    subject:
    - økonomistyring
    - ansvarsmodeller
    - kliniske enheter
    - formuesforvaltning
    - sykehus
    accessRights: web_published
    web_published: true
    status: current
    metadata_confidence: medium
    format: md
    localPath: background/horing-nou-2026-12/markdown/014-karl-saebjorn-molne-kjollesdal-2.md
    notes: 'Svartype: Med merknad. Kategori på regjeringen.no: Privatperson. Står ikke på adresselisten.
      Kategori: privatperson: oppgir lang erfaring fra arbeid ved sykehus og forskning på økonomistyring,
      men skriver ikke som helsepersonell eller på vegne av en institusjon. Dokument 2 av 5 i samme høringssvar
      (svar nr. 014).'
    issued: '2026-11-23'
  qualifiedAttribution:
  - agent: agent-4998d2b1-9373-5387-9c23-416fd32982d8
    hadRole: http://purl.org/dc/terms/creator
  - agent: agent-f97e4e16-8911-5146-bf37-820224e34baa
    hadRole: http://purl.org/dc/terms/publisher
  wasGeneratedBy: CONVERT-HNOU12-014-2
  wasDerivedFrom:
  - ORIG-HNOU12-014-2
- id: ORIG-HNOU12-014-2
  type: http://www.w3.org/ns/prov#Entity
  metadata:
    format: pdf
    localPath: background/horing-nou-2026-12/input/014-karl-saebjorn-molne-kjollesdal-2.pdf
    onlineUrl: https://www.regjeringen.no/no/dokumenter/horing-nou-202612-en-helsetjeneste/id3190689/Download/?vedleggId=04d0243c-ba3a-4a9d-9d46-83cd63c9c8bc
    onlineStatus: verified
    retrievedDate: '2026-12-14'
    notes: 'Vedlegg «TXT_MAGMA OUS kontrollsystem v1.pdf». SHA-256: d698f941ad1566f3a37b805077c5dec0f528ca3e94cfa2a8264277c182d5c54e.'
  wasGeneratedBy: SVAR-HNOU12-014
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
  - ORIG-HNOU12-014-2
agents:
- id: agent-4998d2b1-9373-5387-9c23-416fd32982d8
  type: http://www.w3.org/ns/prov#Person
  name: Karl Sæbjørn Molne Kjøllesdal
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
- id: SVAR-HNOU12-014
  type: http://www.w3.org/ns/prov#Activity
  label: 'Utarbeidelse av høringssvar til NOU 2026: 12 Én helsetjeneste'
  used:
  - NOU-2026-12
  - HORING-NOU-2026-12
  wasAssociatedWith:
  - agent-4998d2b1-9373-5387-9c23-416fd32982d8
- id: CONVERT-HNOU12-014-2
  type: http://www.w3.org/ns/prov#Activity
  label: Konvertering til Markdown med Datalab Marker API
  used:
  - ORIG-HNOU12-014-2
  wasAssociatedWith:
  - agent-788ff7a7-0fe4-5342-b481-42ca53461e0a
  - agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4
  startedAtTime: '2026-12-14T13:39:04Z'
  endedAtTime: '2026-12-14T13:39:21Z'
---

# Design av kontrollsystem – valg av modell for å knytte finansielt ansvar til organisatoriske enheter i norsk sykehus

Karl Sæbjørn Kjøllesdal, PhD i økonomistyring

## Innledning

Siden 1990 har 70 norske sykehus blitt integrert til 19. Sykehusene har blitt større og mere komplekse organisasjoner. Det som skjer i sykehus har blitt viktigere. Innsatsstyrt finansiering (ISF) ble innført i 1997. Staten overtok eierskapet i 2002. Etter 20 år er det tid for å reflektere over endringene. Hvordan fungerer Statens mer «synlige hånd»? I NOU 2023:8 *«Felleskapets sykehus – Styring, finansiering, samhandling og ledelse»* foreslås mindre aktivitetsbasert finansiering og mer rammefinansiering av sykehus samt bedre finansiering av investeringer.

Statens «synlige hånd<sup>1</sup>» virker vha. instrukser og instrumenter i den nye «vertikalen» i spesialisthelsetjenesten. De styrte sin respons reflekteres i oppnådde resultater. I 4 av 8 år oppnår Oslo Universitetssykehus HF (OUS) ikke sine finansielle mål - selv etter at resultatmålet er redusert. De negative driftsresultat i klinikkene ved OUS vekker bekymring. Hvilket finansielt ansvar skal enheter i sykehus ha? Driftsresultat? Driftsinntekt? Driftsutgift? Vi stiller derfor spørsmålet:

### Hva holdes kliniske enheter i norske sykehus finansielt ansvarlig for?

## Teoretisk rammeverk

Hva sier generell økonomisk teori om styring i foretak? Hva kan empiri fortelle oss om den praktiske styringen i norske sykehus? Hvordan prioriterer sykehus «tilgjengelig likviditet» mellom drift og investering? Å bidra med empiri til debatten motiverer studien.

*"De tiltenkte funksjonene til finansregnskap er å støtte prosesser for beslutninger om fremtidige handlinger og stille folk til ansvar for handling i fortiden"* (Olson, 2020:11). *«Accountability<sup>2</sup>»* er et nøkkelord når man velger modell for knytte finansielt ansvar til organisatoriske enheter. En slik modell er en viktig del av et kontrollsystem. Organisasjoner designer sitt kontrollsystem for å øke sannsynligheten for at organisasjonens mål vil bli oppnådd. Ledere er tildelt ansvaret for å koordinere organisasjonens innsats. Økonomiske prestasjonsmål kan brukes på fem typer desentraliserte enheter (se f.eks. (Kaplan & Atkinson, 1998)):

- 1 Standard kostsenter – ansvar er knyttet til effektivitet
- 2 Inntektssenter – ansvar er knyttet til salg, distribusjon og markedsføring
- 3 Utgiftssenter – ansvar er knyttet til forbruk
- 4 Resultatsenter – ansvar er knyttet til resultat

---

<sup>1</sup> Alfred Chandler's *"The Visible Hand"* (Chandler, 1977)

<sup>2</sup> Direkte oversatt: stå til ansvar for.

## 5 Investeringssenter – ansvar er relatert resultat og investeringer

Den viktigste faktoren i valget av en type fremfor en annen er kontrollerbarhet. Nøkkelspørsmålet er hvilke input og output kan leder utøve en rimelig grad av kontroll over? Det er et viktig skille mellom Utgiftssenter og Standard kostsenter. Den første brukes når det ikke er noen enkel måte å måle prestasjonen på. Lederen holdes ansvarlig for et gitt kostnadsbudsjett og dermed det totale forbruket. Bruk av utgiftssenter har tradisjonelt vært den dominerende modellen for å kontrollere driften innenfor offentlig sektor. Kontrollen og ansvaret er hovedsakelig fokusert på utgiftsnivået, med budsjettet som en særskilt styringsteknikk. Overforbruk blir sett på som negativt og et tegn på dårlig prestasjon.

Standard kostsenter brukes når produksjonen kan identifiseres. Lederen holdes ansvarlig for et kostnadsbudsjett avhengig av det faktiske volumet av produksjonen ganger en forhåndsbestemt kostnad per produksjonsenhet (et fleksibelt budsjett). En forutsetning for bruk av en slik modell er at standard ressursbruk per produksjon er fastsatt. Viktige funksjoner med disse standardene er at de kan ekskludere tidligere ineffektivitet og ta hensyn til endringer som forventes å skje i budsjettperioden. Bruk av standard kostnadssteder blir ofte sett på som en effektiv måte å kontrollere en organisasjon på og modellen anbefales fordi den er enkel å bruke og gir tilleggsinformasjon (variansanalyse) for evalueringsoppgaven.

De siste årene er en viktig endring i å kontrollere offentlige organisasjoner innføringen av resultatsentre, hvor organisasjonsenheter får ansvar for både «produksjon» og «salg». Regnskapsforskere har advart mot denne trenden (Olson, Guthrie, & Humphrey, 1998). I Norge har sykehusreformen (2002) desentralisert ansvaret for investeringer til de nye helseforetakene. Gitt disse ulike endringene, kan vi finne standard kostsenter, utgifts senter, resultatsenter og investeringssenter i sykehus. Hvilket finansielt ansvar skal enheter i sykehus ha? Driftsresultat? Driftsinntekt? Driftsutgift? 20 år etter sykehusreformen stiller vi derfor spørsmålet:

### Hva holdes kliniske enheter i norske sykehus finansielt ansvarlig for?

## Metode og valg av data

Nedenfor redegjøres for valg av forskningsmetode, sykehus, nivå for analyse, sykehusets interne styringsmodell samt valgte data for studien.

Med 30 års erfaring fra økonomisk styring i norske sykehus velger jeg å reflektere over styringspraksis ved egen arbeidsplass. Schön introduserte begrepet «*reflective practitioner*» (Schön, 1992). Yin bruker begrepet «*deltagende-observasjon*» (Yin, 2018):123). Det er utfordringer knyttet til forskningsmetoden. Metoden velges da den gir tilgang til ellers vanskelig tilgjengelig innsikt. OUS velges som case. Analysen rettes inn mot sykehus- (nivå 1) og klinikknivå (nivå 2).

Sykehuset kontrolleres av eier ved et «Oppdrag og bestillings-» dokument med tilhørende rapportering av «Årlig melding» der måloppnåelse fremgår. Økonomisk langtidsplan (ØLP) er et verktøy for simulering av utvikling i driftsregnskap og balanse. Vedtatte investeringsplaner med kjente forutsetninger for driften legges inn i ØLP. De fireårige planene rulleres hvert år. Plan for kommende års Årsresultat fastsettes i ØLP- prosessen. Årsbudsjett med rapportering av Årsregnskap er sentrale styringsverktøy. Sykehusets interne styringsmodell bygger på at økonomiansvaret ligger i linjen. Leder har ansvar for å styre innen gitt budsjett. Logikken i modellen for fordeling av «tilgjengelig likviditet» kan beskrives som følger (Kjøllesdal, 2022:87). En klinikkleder «holder budsjettet» om resultat er lik 0.

Vedtatte planer for Årsresultat (ØLP 2016-2027) velges som data. Årsregnskap<sup>3</sup> er valgt som data. Utviklingen i Årsresultat, budsjett for Årsresultat samt avvik presenteres for årene 2016-2023. Årsresultat som prosent av samlet driftsinntekt på klinikknivå kan gi informasjon om hvordan økonomiansvaret ivaretas på nivå 2. Utviklingen vises for årene 2016-2019, 2020-2023 samt snitt for perioden.

### Analyse

Tabell 1 presenterer vedtatte ØLPer i perioden 2015-2022 med plan for Årsresultat kommende år samt de påfølgende 4 år.

|               | <b>ØLP vedtatt i år;</b> | <b>2016</b> | <b>2017</b> | <b>2018</b> | <b>2019</b> | <b>2020</b> | <b>2021</b> | <b>2022</b> | <b>2023</b> | <b>2024</b> | <b>2025</b> | <b>2026</b> | <b>2027</b> |
|---------------|--------------------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| ØLP 2015-2019 | <b>2014</b>              | 300         | 450         | 600         | 600         |             |             |             |             |             |             |             |             |
| ØLP 2016-2020 | <b>2015</b>              | 300         | 450         | 600         | 600         | 600         |             |             |             |             |             |             |             |
| ØLP 2017-2021 | <b>2016</b>              |             | 250         | 300         | 350         | 400         | 400         |             |             |             |             |             |             |
| ØLP 2018-2022 | <b>2017</b>              |             |             | 275         | 200         | 250         | 350         | 450         |             |             |             |             |             |
| ØLP 2019-2023 | <b>2018</b>              |             |             |             | 100         | 250         | 350         | 450         | 535         |             |             |             |             |
| ØLP 2020-2024 | <b>2019</b>              |             |             |             |             | 250         | 287         | 465         | 439         | 588         |             |             |             |
| ØLP 2021-2025 | <b>2020</b>              |             |             |             |             |             | 350         | 462         | 549         | 494         | 593         |             |             |
| ØLP 2022-2026 | <b>2021</b>              |             |             |             |             |             |             | 462         | 549         | 494         | 593         | 703         |             |
| ØLP 2023-2027 | <b>2022</b>              |             |             |             |             |             |             |             | 240         | 393         | 574         | 893         | 825         |

Tabell 1 Planlagt utvikling i Årsresultat i perioden 2016-2023.

Årsresultat for kommende driftsår settes lavt. Årsresultat for siste år i planperioden er systematisk minst det dobbelte. Tabell 2 viser Årsresultat for årene 2016-2023.

| mnok             | <b>2016</b> | <b>2017</b> | <b>2018</b> | <b>2019</b> | <b>2020</b> | <b>2021</b> | <b>2022</b> | <b>2023</b> | <b>SUM</b>   |
|------------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|--------------|
| Årsresultat      | 273         | 247         | 374         | 377         | 387         | 509         | 364         | 178         | <b>2 709</b> |
| Plan Årsresultat | 300         | 250         | 275         | 100         | 250         | 350         | 462         | 240         | <b>2 227</b> |
| Differanse       | -27         | -3          | 99          | 277         | 137         | 159         | -98         | -62         | <b>482</b>   |

<sup>3</sup> <https://www.oslo-universitetssykehus.no/om-oss/> Data er offentlig tilgjengelige styrepapirer.

Tabell 2 Årsresultat ved OUS

Tabell 3 gir ytterligere innsikt i økonomistyringen ved sykehuset.

| Driftsresultat som % av Driftsinntekt                              | 2016-19       | 2020-23        | Snitt         |
|--------------------------------------------------------------------|---------------|----------------|---------------|
| <b>Akuttklinikken</b>                                              | <b>-1,1 %</b> | <b>-4,0 %</b>  | <b>-2,6 %</b> |
| <b>Prehospital klnikk</b>                                          | <b>-0,5 %</b> | <b>-4,5 %</b>  | <b>-2,5 %</b> |
| <b>Klinikk Psykisk Helse og Avhengighet</b>                        | <b>-0,7 %</b> | <b>-2,1 %</b>  | <b>-1,4 %</b> |
| <b>Medisinsk klinikk</b>                                           | <b>-2,3 %</b> | <b>-5,7 %</b>  | <b>-4,0 %</b> |
| <b>Hjerte-, Lunge- og Karklinikken</b>                             | <b>-1,0 %</b> | <b>-9,9 %</b>  | <b>-5,4 %</b> |
| <b>Klinikk for Kirurgi, Inflamasjonsmedisin og Transplantasjon</b> | <b>-5,1 %</b> | <b>-13,3 %</b> | <b>-9,2 %</b> |
| <b>Klinikk for Laboratoriemedisin</b>                              | <b>1,3 %</b>  | <b>7,2 %</b>   | <b>4,2 %</b>  |
| <b>Kreftklinikken</b>                                              | <b>0,0 %</b>  | <b>-2,2 %</b>  | <b>-1,1 %</b> |
| <b>Klinikk for Radiologi og Nukleærmedisin</b>                     | <b>-0,9 %</b> | <b>0,0 %</b>   | <b>-0,4 %</b> |
| <b>Kvinneklinikken</b>                                             | <b>-2,0 %</b> | <b>-9,6 %</b>  | <b>-5,8 %</b> |
| <b>Nevroklinikken</b>                                              | <b>-4,4 %</b> | <b>-10,6 %</b> | <b>-7,5 %</b> |
| <b>Ortopedisk Klinikk</b>                                          | <b>-6,0 %</b> | <b>-12,4 %</b> | <b>-9,2 %</b> |
| <b>Klinikk for Hode, Hals og Rekonstruktiv kirurgi</b>             | <b>-3,7 %</b> | <b>-6,6 %</b>  | <b>-5,2 %</b> |
| <b>Barneklinikken</b>                                              | <b>-2,1 %</b> | <b>-5,7 %</b>  | <b>-3,9 %</b> |
| <b>Teknologi og Innovasjonsklinikken</b>                           | <b>0,0 %</b>  | <b>1,5 %</b>   | <b>0,8 %</b>  |
| <b>Oslo Sykehusservice</b>                                         | <b>0,1 %</b>  | <b>-3,1 %</b>  | <b>-1,5 %</b> |
| <b>Direktørens stab</b>                                            | <b>6,5 %</b>  | <b>3,2 %</b>   | <b>4,9 %</b>  |
| <b>Fellesposter</b>                                                | <b>29,2 %</b> | <b>50,9 %</b>  | <b>40,0 %</b> |
| <b>OUS</b>                                                         | <b>1,3 %</b>  | <b>1,3 %</b>   | <b>1,3 %</b>  |

Tabell 3 Driftsresultat som prosent av samlede driftsinntekter per klinikk

Tabell 3 viser systematisk negative avvik i klinikkene som balanseres av store overskudd ved sentrale fellesposter. Avvikene øker i periode 2020-2023.

*Pessimisme* preger fastsettelse av Årsresultat for det nærmeste driftsår (år X). Budsjettering av fremtidens Årsresultat (år X + 4) er *optimistisk*. Årsresultatene justeres ned ettersom driftsåret nærmer seg. I 4 av 8 år oppnår sykehuset ikke sine finansielle mål - selv etter at resultatmålet er redusert. Styringen av OUS er ikke påvirket av normer for bærekraftig formuesforvaltning.

Observasjonene kan gi grunnlag for å stille spørsmål ved realismen i vedtatte investeringsplaner.

Det er et paradoks at klinikker med høyest ISF-refusjonsandel – og dermed størst incentiv til økt aktivitet – viser systematisk dårlige driftsresultat.

OUS har prioritert drift fremfor investeringer. Eier kan ha nytte av å diskutere «*norm for god drift*» samt hvordan en norm skal praktiseres.

Valg av ansvarsmodell forutsetter at det kommer en konsekvens om målsetningene ikke oppnås. Ingen klinikkledere har mistet jobben som følge av manglende finansielle resultater.

### Drøfting

Valg av perspektiv påvirker hva man anser som problemer og dermed mulighetsrom for løsninger. NOU 2023:8 er preget av HOD sin styring av de regionale helseforetak med et særlig fokus på finansieringsinstrumentene. Utredningen inntar dermed et «top-down» perspektiv på styring og impliserer at det nærmest er et 1:1 forhold i den økonomiske styringen helt ned til arbeidsfellesskapene. Tar man imidlertid (Czarniawska, 2009) sitt begrep «maurtue» inn over seg endres perspektivet. Man kan ikke forstå «maurtuen» uten å forstå maurenes adferd. Valgte data reflekterer sykehusansattes samhandling over tid innenfor gitte økonomiske rammer og tilgjengelig økonomiske informasjon. OUS husholderer med tildelt likviditet og prioriterer dagens drift på bekostning av investering. De presenterte data kan bidra til refleksjon om styringspraksis i norske sykehus.

Hva holdes kliniske enheter i norske sykehus finansielt ansvarlig for? Vår analyse peker på at det er utfordringer knyttet til bruk av «*resultatsenter*» internt i sykehus. I privat virksomhet er Årsresultat et akseptert prestasjonsmål. Det er et interessefellesskap mellom eier og ansatte knyttet til bedriftens overlevelse. Et slikt interessefellesskap kan man ikke ta for gitt i offentlige sykehus. I offentlig virksomhet er incentivene mer komplekse. I sykehus vil behandlende lege primært ha som incentiv å gjøre det som er best for pasienten. I store sykehus kan ansatte ha et distansert forhold til finansielle målsetninger. De systematisk negative driftsresultat i klinikkene vekker bekymring. Ved OUS er budsjettansvaret «*lagt i linja*». Hva dette innebærer er imidlertid uklart. Er ansvar knyttet til en gitt aktivitet, oppfyllelse av krav satt i Oppdragsdokument (eks. overholde ventelistefrister), driftsutgift, driftsinntekt eller driftsresultat? Modell for finansielt ansvar ved OUS er uklar.

Forretningsregnskapet er konstruert for å vise selskapets prestasjon: Årsresultat. Dette gir lite mening i sykehus. Våre data kan gi grunnlag for ytterligere refleksjoner. Aktivitetsbasert finansiering kan skape utfordringer når budsjettforutsetningene for aktiviteten svikter. Det synliggjør at sykehus sin rolle i samfunnet er langt mer enn «produksjon» (f.eks. beredskap). Nasjonale priser er sårbare for endringer i pasientsammensetning og oppgaver (eks. Covid).

Stilt overfor nasjonale prislister kan det være nyttig med et lokalt referansepunkt: hva kostet pasientbehandlingen ved vårt arbeidsfellesskap i fjor? Tidsrekker kan gi nyttig informasjon. Det kan gi et grunnlag for strategiske valg i dialog med eier forut for utarbeidelse av det detaljerte budsjettet. Slik informasjon kan bedre støtte «*beslutninger om fremtidige handlinger og stille folk til ansvar for handling i fortiden*» (Olson, 2020:11). OUS kan ha nytte av å utvikle mer avanserte verktøy for planlegging, allokering av ressurser og måling av prestasjon.

Å ta realistiske budsjettbeslutninger er utfordrende i sykehus. OUS budsjetterer optimistisk frem i tid, men pessimistisk for kommende år. I 4 av 8 år har OUS ikke oppnådd plan for Årsresultat. Valgte data kan tyde på et skille mellom planer (administrativ logikk) og handling (klinisk logikk). Budsjettenes funksjon kan fremstå som ekstern legitimering av sykehuset eksistens snarere enn strategiske dokumenter for ledelseskontroll. Sammenligner en med hva Pettersen rapporterte (1995) har

imidlertid budsjettets rolle som kontrollinstrument bedret seg. Siden Pettersens studie har sykehusene fått en ekstra oppgave: ansvar for investering. I tillegg har de blitt større. Dette har bidratt til at konteksten for styring har blitt mer kompleks. Våre data viser at det fremdeles er utfordringer knyttet til å hindre en spillsituasjon der *«ledelseskontroll er frikoblet fra tjenesteproduksjon»* (Pettersen, 1995:220).

Det langsiktige økonomiske problemet for sykehuset er å sikre investeringsevnen. I kommunal sektor anbefales «minst 3%» som norm for driftsresultat sett i forhold til brutto driftsinntekter for formues bevaring. Sykehus er en mer kapitalintensiv virksomhet. Dette kan tale for at sykehus med fordel kan sikte inn mot en høyere norm i sin budsjettering. Eier (HSØ) har i perioden 2010 – 2017 brukt formuleringer som «bærekraftig», «minst lik 2% mot slutten av 4- årsperioden» og «minst 2,5%». Formuleringene peker på at eier eksperimenterer med hva normen skal være. Dette kan gi utfordringer i den interne kommunikasjonen om finansielle størrelser. Å fastsette hva normen skal være for store og små sykehus kan gi bedre finansiell styring av spesialisthelsetjenesten.

## Konklusjon

Våre data peker på at det finansielle ansvar knyttet til kliniske enheter ved OUS er uklart. Det er risiko knyttet til å eksperimentere med modeller som profittsenter og standard kostnadssenter. Uklarhet knyttet til ansvarsmodell kan være en kilde til manglende måloppnåelse.

Analysen viser at det er krevende å styre driften i store sykehus samtidig som formuesforvaltning ivaretas. Det er behov for fastsettelse av «normer» for «god» formuesforvaltning for ulike typer sykehus.

## Referanseliste

- Czarniawska, B. (2009). Emerging Institutions: Pyramids or Anthills? *Organization Studies*, 30(4), 423-441. doi:10.1177/0170840609102282
- Kaplan, R. S., & Atkinson, A. A. (1998). *Advanced Management Accounting*: Prentice Hall.
- Kjøllesdal, K. S. (2022). Økonomisk styring av norske sykehus med regnskapsloven: Ble styringen bedre? *Samfunn og økonomi*, 1, 78-91.
- Olson, O. (2020). *A prologue to Financial Accounting* (Second edition ed.): Bas Publishing.
- Olson, O., Guthrie, J., & Humphrey, C. e. (1998). *Global warning - Debating International Developments in New Public Financial Management*. Bergen, Norway: Cappelen Akademisk Forlag.
- Pettersen, I. J. (1995). BUDGETARY CONTROL OF HOSPITALS — RITUAL RHETORICS AND RATIONALIZED MYTHS? *Financial Accountability & Management*, 11(3), 207-221. doi:https://doi.org/10.1111/j.1468-0408.1995.tb00405.x
- Schön, D. A. (1992). *The Reflective Practioner: How professionals Think in Action* (1st ed. ed.): Routledge.
- Yin, R. K. (2018). *Case study research and applications: design and methods* (Sixth Edition ed.). Los Angeles: SAGE Publications, Inc.