---
focus: HNOU12-014-3
entities:
- id: HNOU12-014-3
  type: http://www.w3.org/ns/prov#Entity
  metadata:
    title: Allmenningens forbannelse, svarte svaner og økonomisk styring av norske sykehus – vedlegg til
      høringssvar fra Karl Sæbjørn Molne Kjøllesdal
    document_type: consultation_response
    information_categories:
    - stakeholder_view
    - research_or_method
    - empirical_evidence
    - economic_or_financial
    - organizational_or_governance
    language: nb
    abstract: Artikkelen analyserer den interne styringsmodellen i et stort norsk sykehus under fast bevilgning
      og aktivitetsbaserte inntektsmodeller. Den illustrerer risiko for selvisk beslutningstaking og reiser
      spørsmål om behov for bedre styringsinformasjon eller justering av den interne styringsmodellen.
    subject:
    - økonomistyring
    - intern styring
    - aktivitetsbasert finansiering
    - sykehus
    - budsjett
    accessRights: web_published
    web_published: true
    status: current
    metadata_confidence: medium
    format: md
    localPath: background/horing-nou-2026-12/markdown/014-karl-saebjorn-molne-kjollesdal-3.md
    notes: 'Svartype: Med merknad. Kategori på regjeringen.no: Privatperson. Står ikke på adresselisten.
      Kategori: privatperson: oppgir lang erfaring fra arbeid ved sykehus og forskning på økonomistyring,
      men skriver ikke som helsepersonell eller på vegne av en institusjon. Dokument 3 av 5 i samme høringssvar
      (svar nr. 014).'
    issued: '2026-11-23'
  qualifiedAttribution:
  - agent: agent-4998d2b1-9373-5387-9c23-416fd32982d8
    hadRole: http://purl.org/dc/terms/creator
  - agent: agent-f97e4e16-8911-5146-bf37-820224e34baa
    hadRole: http://purl.org/dc/terms/publisher
  wasGeneratedBy: CONVERT-HNOU12-014-3
  wasDerivedFrom:
  - ORIG-HNOU12-014-3
- id: ORIG-HNOU12-014-3
  type: http://www.w3.org/ns/prov#Entity
  metadata:
    format: pdf
    localPath: background/horing-nou-2026-12/input/014-karl-saebjorn-molne-kjollesdal-3.pdf
    onlineUrl: https://www.regjeringen.no/no/dokumenter/horing-nou-202612-en-helsetjeneste/id3190689/Download/?vedleggId=2dbfc009-5d31-48a5-bfed-f4d7fbc66b1f
    onlineStatus: verified
    retrievedDate: '2026-12-14'
    notes: 'Vedlegg «TXT_MAGMA svarte svaner v1.pdf». SHA-256: 1b1c479ef422eb0d986c66649117952551c3926b2168240f9fc7df46f157c18b.'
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
  - ORIG-HNOU12-014-3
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
- id: CONVERT-HNOU12-014-3
  type: http://www.w3.org/ns/prov#Activity
  label: Konvertering til Markdown med Datalab Marker API
  used:
  - ORIG-HNOU12-014-3
  wasAssociatedWith:
  - agent-788ff7a7-0fe4-5342-b481-42ca53461e0a
  - agent-091f0ef5-14ee-5f73-8bb0-f605f0015ef4
  startedAtTime: '2026-12-14T13:39:21Z'
  endedAtTime: '2026-12-14T13:39:38Z'
---

# Allmenningens forbannelse, svarte svaner og økonomisk styring av norske sykehus

Karl Sæbjørn Kjøllesdal, PhD i økonomistyring

## Innledning

Stortinget bevilger en fast økonomisk ramme til spesialisthelsetjenesten. Denne skal dekke både dagens drift og fremtidig investeringsbehov. I 2021 var bevilgningen til de regionale helseforetakene 178,7 mdrNOK. Priser og kvasi- markedsstrukturer er introdusert som myndighetens *“synlige hånd”* i fordelingen av bevilgningen frem til der aktiviteten gjennomføres. Norske sykehus finansieres ved en mix av ramme og aktivitetsbaserte inntekter. Flere modeller fordeler midlene videre frem til der pasienten får sine tjenester. Dialogen over tall og modeller er kompleks i spesialisthelsetjenestens vertikale strukturer.

Statsbudsjettet for 2022 ble høsten 2021 vedtatt med en prisvekst lik 1,3% som forutsetning. Prisveksten ble 5,8% (SSB). Prisveksten Finansdepartementet la til grunn for statsbudsjettet i 2023 var 2,8%. Statistisk Sentralbyrå sitt estimat er 4,9%. Norges Bank legger til grunn 4,8% i sine prognoser. Dette har fått mange til å reagere; *«største skivebom»* & *«innstramming gjennom feilberegning»* professor Einar Lie, Aftenposten 20. januar 2023) og *«systematisk selvskading»* Terje Erikstad (Dagens Næringsliv 2.februar 2023). Finansminister varslet tilleggsbevilgning i revidert statsbudsjett i juni 2023 (Aftenposten 3. februar 2023). Sykehuset styrte etter vedtatt budsjett desember 2022.

Det er ulike måter å tilnærme seg slike situasjoner. På den ene side kan man hevde at dette ikke er et stort problem? Helse er viktig for folk. Det vet både politikerne og aktører i sykehus. Eier kan jo løse problemet med å bevilge tilstrekkelig med penger. Om midlene kommer i form av ordinære budsjett, revidert nasjonalbudsjett eller underskudd som må håndteres så spiller det liten rolle. Pasienter må få sine tjenester. På den annen side: aktører innenfor helseforetakene må følge spillereglene – inkludert eventuelle kutt i bevilgningene. Opplever politikerne utfordringer knyttet til økonomi-styringen i sykehus kan imidlertid velgernes tillit i valg eroderes. Økonomistyring i sykehus dreier seg med andre ord om rasjonelle og irrasjonelle samfunnsprosesser. Aktørene er knyttet sammen i en kompleks prinsipal-agent situasjon og aktørene gjør sine erfaringer. Læring finner sted. I dette landskapet befinner sykehus sin modell for intern styring seg. Hvordan fungerer denne i praksis?

«Allmenningens forbannelse» er et begrep hentet fra William Forster Lloyd’s forelesninger i 1833 ved Oxford om styringsutfordringene knyttet til et fellesbeite. Lloyd beskrev hva som skjer når mange saueflokker har tilgang. En rasjonell saueeier har et incentiv til å tilføre et ekstra dyr på fellesbeitet. Men, felles ulykke er rett rundt hjørnet. Ettersom etterspørsel etter dyr følger befolkningen (tilbud av beiteland er fast), vil det komme en tid der saueeier vil være fanget av sin egne *«konkurrerende impulser»* (Hardin, 1998:682). Det *generelle* problemet er om friheten til å bruke en fellesressurs matcher ansvaret for å ivareta helheten. Kan begrepet «allmenningens forbannelse» gi innsikt i styringsutfordringene i norske sykehus? Norske offentlige sykehus stilles i det enkelte driftsår overfor

en fast økonomisk ramme. Innenfor denne rammen skal sykehuset husholdere med de tilførte midler til dagens drift og fremtidige investering. Det er mange aktører i sykehus hvis aktivitet skal dekkes inn under samme økonomiske begrensning. Aktørene ønsker å gi best mulig behandling for «sine» pasienter. Utvikling og endring i behandlingstilbud står sentralt. Ingen «tar livet av» sitt fag ved å redusere egen behandlings- kapasitet. Men, ekspansjon av driftsutgift ut over tilgjengelig midler svekker fremtidig investeringsevne. Velger man i tillegg å bygge for stort og/eller dyrt må man redusere i fremtidig driftsutgift – effektivisere – ytterligere. Vi vil bruke begrepet for å sette fokus på tilsiktede - og utilsiktede - effekter av styring av og i sykehus.

En organisasjons styringsmodell utvikles over tid. Organisasjoner lærer ved å justere seg til endringer i omgivelsene (eks. reformer) eller ved å endre sine normer for effektiv prestasjoner. Organisasjoner kan også lære av egne læringsprosesser. Å avslutte praksiser er også en form for læring. Organisasjoner kan velge å ikke lære (Brunsson, 1998).

Av og til utsettes samfunn for sjeldne hendelser ingen kunne forutse, men som får store konsekvenser. I litteraturen innen ulike fag omtales slike fenomener som f.eks. «svarte svaner». Covid-pandemien og kutt i bevilgningen kan oppleves som «svarte svaner» i sykehus. Posisjon i organisasjons-hierarkiet påvirker opplevelsen av hva som er en «svart svane». Behandler og pasientgrupper som rammes av «tiltak» vil naturlig nok oppleve budsjett- tilpasning som en «svart svane». Budsjettering og da særlig langtidsplanlegging fremskriver gjerne historiske tall, men den erfarne vet at planforutsetninger kan svikte.

I denne artikkelen setter vi fokus på styringsmodeller i norske sykehus. Stilt overfor en årlig fast økonomisk ramme: hvordan tilpasser aktørene i sykehuset seg?

## Metode og valg av data

Nedenfor redegjøres for valg av sykehus, sykehusets styringsmodell og rapporterte data. Data er hentet fra saker lagt frem for sykehusets styre (2016-2022)<sup>1</sup>.

### Valg av sykehus

Oslo Universitetssykehus er landets største sykehus. I faste 2015- priser brukte sykehuset i snitt 0,4 mdr kroner mer enn planlagt driftskostnad i perioden 2016-2021 (Kjøllesdal, 2022). Dette indikerer at budsjettet ikke fungerer så godt som ønskelig i styringen av sykehuset. Det er utfordringer i driften av sykehuset. Sykehuset står i årene fremover overfor store investeringer som krever god planlegging og gjennomføring innenfor gitte økonomiske styringsmål. OUS velges derfor som case.

### OUS sin styringsmodell

Sykehusets styringsmodell bygger på at økonomiansvaret ligger i linjen. Leder har ansvar for å styre innen gitt budsjett. Logikken i modellen kan beskrives som følger. Avskrivninger føres i regnskapet

---

<sup>1</sup> [Styret - Oslo universitetssykehus HF](https://www.oslo-universitetssykehus.no/om-oss/styret)

sentralt ved OUS. Årsresultat budsjetteres også sentralt. Ramme holdes tilbake for å dekke disse kostnadene. Resten av rammen fordeles videre nedover i organisasjonen. I den hierarkiske strukturen OUS inngår i er minst 4 ulike inntektsmodeller involvert før Stortingets bevilgning er omgjort til en klinikk eller avdeling sitt budsjett. På disse nivåene er budsjettet en kombinasjon av kostnadsbudsjett og inntektsramme inkl. et aktivitetskrav (DRG- poeng). Aktivitetskravet fremkommer ved at klinikkene estimerer behovet for helsetjenester innen sine ansvarsområder gitt nasjonal og regional prisliste og egen behandlingskapasitet. Inntektsbudsjettet setter grense for kostnadsbudsjettet. Kostnadsreduserende «tiltak» skal defineres for å få det hele til å gi et driftsresultat i klinikkene lik 0. Fig 1 illustrerer sammenhengene.

|                       | <b>Kostnads-nivå (år X-1)</b> | <b>Tiltak</b> | <b>Budsjett for år X</b> |
|-----------------------|-------------------------------|---------------|--------------------------|
| Driftsinntekt         |                               |               | 100                      |
| Driftsutgift          | 105                           | -5            | 100                      |
| <b>Driftsresultat</b> |                               |               | 0                        |

Fig 1 En illustrasjon av en sentral mekanisme i styringsmodellen ved OUS

### Valg av data

Vi har valgt å innhente informasjon fra årene 2016-2022. Årsresultat for klinikker og sykehus er sentral informasjon. Årsresultat er viktig for å lykkes med oppfølging av vedtatte investeringsplaner. Resultat som prosent av driftsinntekt gir informasjon om prioritering mellom dagens drift og investering. Aktivitetsbaserte inntekter er viktige for finansiering av sykehuset. Avvik fra budsjetterte DRG- poeng presenteres. Gjennomføringsprosent for «Tiltak» signaliserer om sykehuset lykkes med sine kostnadsreduserende planer. Informasjon om sammenhengen mellom indikatorer på sykehus- og klinikknivå kan gi innsikt i hvordan sykehusets styringsmodell fungerer i praksis.

## Analyse

Tabell 1 viser utviklingen i driftsresultat i valgt periode.

| Driftsresultat (mnok) per klinikk                  | 2016       | 2017       | 2018       | 2019       | 2020       | 2021       | 2022        |            | Snitt        |
|----------------------------------------------------|------------|------------|------------|------------|------------|------------|-------------|------------|--------------|
|                                                    |            |            |            |            |            |            | jan.23      | feb.23     |              |
| <b>Akuttklinikken</b>                              | 3          | - 35       | - 23       | - 41       | - 36       | - 105      | - 134       | - 134      | <b>- 53</b>  |
| <b>Prehospital klnikk</b>                          | - 3        | 32         | - 7        | - 45       | - 44       | - 50       | - 84        | - 84       | <b>- 29</b>  |
| <b>Klinikk Psykisk Helse og Avhengighet</b>        | 3          | - 35       | - 14       | - 14       | - 15       | - 71       | - 116       | - 116      | <b>- 38</b>  |
| <b>Medisinsk klinikk</b>                           | - 8        | - 57       | - 21       | - 36       | - 91       | - 85       | - 89        | - 88       | <b>- 55</b>  |
| <b>Hjerte-, Lunge- og Karklinikken</b>             | 1          | 13         | - 43       | - 21       | - 111      | - 139      | - 102       | - 103      | <b>- 57</b>  |
| <b>Klinikk for Kirurgi, Inflamasjonsmedisin og</b> | - 81       | - 56       | - 47       | - 44       | - 174      | - 152      | - 186       | - 187      | <b>- 106</b> |
| <b>Klinikk for Laboratoriemedisin</b>              | 20         | - 13       | 7          | 92         | 86         | 551        | 75          | 75         | <b>117</b>   |
| <b>Kreftklinikken</b>                              | - 1        | - 6        | 33         | - 25       | - 36       | - 19       | - 55        | - 64       | <b>- 17</b>  |
| <b>Klinikk for Radiologi og Nukleærmedisin</b>     | - 11       | - 3        | - 10       | - 7        | 9          | 13         | - 6         | - 6        | <b>- 2</b>   |
| <b>Kvinneklinikken</b>                             | - 6        | - 26       | - 18       | - 1        | - 57       | - 54       | - 119       | - 118      | <b>- 40</b>  |
| <b>Nevroklinikken</b>                              | - 45       | - 32       | - 38       | - 66       | - 125      | - 100      | - 120       | - 120      | <b>- 75</b>  |
| <b>Ortopedisk Klinikk</b>                          | - 18       | - 26       | - 39       | - 75       | - 116      | - 110      | - 69        | - 67       | <b>- 65</b>  |
| <b>Klinikk for Hode, Hals og Rekonstruktiv ki</b>  | - 7        | - 18       | - 60       | - 36       | - 52       | - 57       | - 90        | - 90       | <b>- 46</b>  |
| <b>Barneklinikken</b>                              | - 21       | - 34       | - 3        | - 38       | - 60       | - 63       | - 116       | - 115      | <b>- 48</b>  |
| <b>Teknologi og Innovasjonsklinikken</b>           | -          | -          | -          | -          | 43         | 23         | 33          | 33         | <b>14</b>    |
| <b>Oslo Sykehusservice</b>                         | 22         | - 3        | 3          | - 14       | - 75       | - 14       | - 165       | - 169      | <b>- 36</b>  |
| <b>Direktørens stab</b>                            | 162        | 161        | 95         | 15         | 23         | 25         | 12          | 12         | <b>70</b>    |
| <b>Fellesposter</b>                                | 263        | 385        | 557        | 733        | 1 218      | 916        | 1 260       | 1 704      | <b>825</b>   |
| <b>O US</b>                                        | <b>273</b> | <b>247</b> | <b>374</b> | <b>377</b> | <b>387</b> | <b>509</b> | <b>- 71</b> | <b>359</b> | <b>361</b>   |

Tabell 1 Driftsresultat per klinikk og Årsresultat

Rapportert Årsresultatet for 2022 primo januar 2023 var -71 mnok. Ved salderingen av statsbudsjettet for 2022 fikk Helse Sør-Øst RHF tilført mer midler<sup>2</sup>. OUS ble i februar 2023 tildelt 406 mnok for 2022. Årsresultatet ble dermed kraftig forbedret. Kolonnen med «snitt» viser at OUS totalt har hatt positive resultater. Oversikten viser at klinikkene systematisk ikke har levert driftsresultat lik 0. Det er disposisjoner på sykehusnivå som må til for å nå det planlagte årsresultat. Dette illustreres i særlig grad for 2022. Vi ser at transaksjoner på Fellesposter har blitt viktigere for å nå planlagt Årsresultat. Klinikker med høy andel DRG- finansiering har størst negativt avvik (eks. KIT og OPK). Klinikker uten DRG- finansiering har små avvik (eks. KRN). Klinikker med elektiv (planlagt) virksomhet synes lettere å styre enn de med større innslag av øyeblikkelig hjelp (eks. Kreftklinikken). KLM skiller seg ut under pandemien med uvanlig høye test- inntekter. Disse var ikke budsjettert. Tabell 2 viser Driftsresultat som prosent av driftsinntekt totalt og per klinikk.

<sup>2</sup> Styresak 002-2023 2. februar 2023

| Driftsresultat som % av DI                                         | 2016         | 2017         | 2018         | 2019         | 2020         | 2021         | 2022          |              | Snitt        |
|--------------------------------------------------------------------|--------------|--------------|--------------|--------------|--------------|--------------|---------------|--------------|--------------|
|                                                                    |              |              |              |              |              |              | jan.23        | feb.23       |              |
| <b>Akuttklinikken</b>                                              | 0 %          | -1 %         | -1 %         | -2 %         | -2 %         | -5 %         | -6 %          | -6 %         | <b>-2 %</b>  |
| <b>Prehospital klnikk</b>                                          | 0 %          | 3 %          | -1 %         | -4 %         | -4 %         | -4 %         | -7 %          | -7 %         | <b>-2 %</b>  |
| <b>Klinikk Psykisk Helse og Avhengighet</b>                        | 0 %          | -2 %         | -1 %         | -1 %         | -1 %         | -3 %         | -5 %          | -5 %         | <b>-2 %</b>  |
| <b>Medisinsk klinikk</b>                                           | -1 %         | -4 %         | -2 %         | -3 %         | -7 %         | -6 %         | -6 %          | -6 %         | <b>-4 %</b>  |
| <b>Hjerte-, Lunge- og Karklinikken</b>                             | 0 %          | 1 %          | -4 %         | -2 %         | -9 %         | -11 %        | -8 %          | -8 %         | <b>-5 %</b>  |
| <b>Klinikk for Kirurgi, Inflamasjonsmedisin og Transplantasjon</b> | -8 %         | -5 %         | -4 %         | -4 %         | -16 %        | -13 %        | -15 %         | -15 %        | <b>-9 %</b>  |
| <b>Klinikk for Laboratoriemedisin</b>                              | 1 %          | -1 %         | 0 %          | 4 %          | 4 %          | 18 %         | 3 %           | 3 %          | <b>4 %</b>   |
| <b>Kreftklinikken</b>                                              | 0 %          | 0 %          | 2 %          | -1 %         | -2 %         | -1 %         | -3 %          | -3 %         | <b>-1 %</b>  |
| <b>Klinikk for Radiologi og Nukleærmedisin</b>                     | -1 %         | 0 %          | -1 %         | -1 %         | 1 %          | 1 %          | -1 %          | -1 %         | <b>0 %</b>   |
| <b>Kvinneklinikken</b>                                             | -1 %         | -4 %         | -3 %         | 0 %          | -8 %         | -7 %         | -17 %         | -16 %        | <b>-6 %</b>  |
| <b>Nevroklinikken</b>                                              | -5 %         | -3 %         | -4 %         | -6 %         | -9 %         | -18 %        | -10 %         | -10 %        | <b>-8 %</b>  |
| <b>Ortopedisk Klinikk</b>                                          | -3 %         | -4 %         | -6 %         | -12 %        | -18 %        | -16 %        | -9 %          | -8 %         | <b>-10 %</b> |
| <b>Klinikk for Hode, Hals og Rekonstruktiv kirurgi</b>             | -1 %         | -2 %         | -7 %         | -4 %         | -6 %         | -6 %         | -10 %         | -10 %        | <b>-5 %</b>  |
| <b>Barneklinikken</b>                                              | -2 %         | -3 %         | 0 %          | -3 %         | -5 %         | -5 %         | -5 %          | -8 %         | <b>-4 %</b>  |
| <b>Teknologi og Innovasjonsklinikken</b>                           | 0 %          | 0 %          | 0 %          | 0 %          | 2 %          | 1 %          | 2 %           | 2 %          | <b>1 %</b>   |
| <b>Oslo Sykehusservice</b>                                         | 1 %          | 0 %          | 0 %          | -1 %         | -3 %         | -1 %         | -7 %          | -7 %         | <b>-1 %</b>  |
| <b>Direktørens stab</b>                                            | 10 %         | 10 %         | 6 %          | 1 %          | 5 %          | 6 %          | 2 %           | 2 %          | <b>6 %</b>   |
| <b>Fellesposter</b>                                                | 18 %         | 30 %         | 40 %         | 29 %         | 47 %         | 34 %         | 49 %          | 66 %         | <b>38 %</b>  |
| <b>OUS</b>                                                         | <b>0,9 %</b> | <b>1,2 %</b> | <b>1,6 %</b> | <b>1,5 %</b> | <b>1,5 %</b> | <b>1,8 %</b> | <b>-0,2 %</b> | <b>1,2 %</b> | <b>1,4 %</b> |

Tabell 2 Årsresultat som prosent av Driftsinntekt

OUS har ikke vært i nærheten av eiers målsetning om «god økonomisk drift» («minst 2,5% av driftsinntekt»). Dette er urovekkende da kravet ble formulert i 2015 og «effektivisering» av driften har vært en erklært målsetning i planleggingssammenheng. Differansen 2016-2022 er nær 2 mdr. Dette er tett opp mot midler brukt i samme periode på finansiell leie av Medisinteknisk utstyr. Dette illustreres i figur 2.

![Line chart: Annual results with "Good performance" vs. as % of operating income, 2016–2022.](014-karl-saebjorn-molne-kjollesdal-3/6de7dcb072cef2388026fb0f504084b2_img.jpg)

SUM Differanse: 1 895 MillNOK

y: percentage, 0,0 % to 3,0 %; x: years 2016–2022

| År   | Årsresultat ved "God drift" (%) | Årsresultat som % av Driftsinntekt (%) |
|------|---------------------------------|----------------------------------------|
| 2016 | ~2,5                            | ~0,9                                   |
| 2017 | ~2,5                            | ~1,2                                   |
| 2018 | ~2,5                            | ~1,6                                   |
| 2019 | ~2,5                            | ~1,5                                   |
| 2020 | ~2,5                            | ~1,5                                   |
| 2021 | ~2,5                            | ~1,8                                   |
| 2022 | ~2,5                            | ~1,2                                   |

A line chart with two series over 2016–2022. The blue line ("Årsresultat ved 'God drift'") is flat at about 2,5% across all years. The orange line ("Årsresultat som % av Driftsinntekt") starts near 0,9% in 2016, rises to a peak of about 1,8% in 2021, then falls back to roughly 1,2% in 2022, staying well below the blue line throughout. A legend on the right identifies the two series.

Line chart: Annual results with "Good performance" vs. as % of operating income, 2016–2022.

Fig 2 Avvik mellom målsetning for «god drift» og resultater.

Tabell 3 viser avvik fra planlagte DRG- poeng i klinikken.

| Avvik fra Budsjetterte DRG- poeng                                   | 2016          | 2017         | 2018          | 2019          | 2020          | 2021          | 2022          | Snitt         |
|---------------------------------------------------------------------|---------------|--------------|---------------|---------------|---------------|---------------|---------------|---------------|
| <b>Akuttklinikken</b>                                               | -37,9 %       | -33,0 %      | -8,0 %        | 24,5 %        | -10,2 %       | 5,4 %         | -17,4 %       | -9,6 %        |
| <b>Medisinsk klinikk</b>                                            | -0,7 %        | -4,6 %       | -2,1 %        | -1,8 %        | -6,4 %        | -1,7 %        | -5,3 %        | -2,8 %        |
| <b>Hjerte-, Lunge- og Karklinikken</b>                              | 0,5 %         | 3,2 %        | -0,2 %        | 1,5 %         | -8,1 %        | -10,8 %       | -3,7 %        | -2,2 %        |
| <b>Klinikk for Kirurgi, Inflamasjons-medisin og Transplantasjon</b> | -0,4 %        | 0,4 %        | -2,5 %        | -0,2 %        | -13,3 %       | -11,1 %       | -12,9 %       | -5,0 %        |
| <b>Klinikk for Laboratoriemedisin</b>                               | -5,3 %        | 14,4 %       | 6,0 %         | -0,5 %        | -2,4 %        | 22,3 %        | -19,2 %       | 1,9 %         |
| <b>Kreftklinikken</b>                                               | 4,8 %         | -0,4 %       | 6,4 %         | -1,1 %        | -4,0 %        | -2,2 %        | -3,9 %        | -0,1 %        |
| <b>Kvinneklinikken</b>                                              | 1,4 %         | -4,0 %       | -0,8 %        | -0,1 %        | -7,5 %        | -4,8 %        | -12,0 %       | -3,5 %        |
| <b>Nevroklinikken</b>                                               | -1,5 %        | 1,1 %        | -1,8 %        | -2,7 %        | -7,0 %        | -5,3 %        | -5,6 %        | -2,9 %        |
| <b>Ortopedisk Klinikk</b>                                           | 0,4 %         | 0,6 %        | 0,5 %         | -6,0 %        | -10,2 %       | -14,3 %       | -2,5 %        | -3,9 %        |
| <b>Klinikk for Hode, Hals og Rekonstruktiv kirurgi</b>              | 4,3 %         | 0,4 %        | -4,6 %        | -2,6 %        | -8,1 %        | -8,6 %        | -8,4 %        | -3,5 %        |
| <b>Barneklinikken</b>                                               | -4,3 %        | -2,3 %       | -0,4 %        | -0,2 %        | -13,1 %       | -10,1 %       | -16,8 %       | -5,9 %        |
| <b>OUS</b>                                                          | <b>-0,1 %</b> | <b>0,1 %</b> | <b>-1,5 %</b> | <b>-1,1 %</b> | <b>-8,6 %</b> | <b>-7,6 %</b> | <b>-7,7 %</b> | <b>-3,3 %</b> |

Tabell 3 Avvik fra budsjetterte DRG- poeng i klinikken

Oversikten viser at klinikken systematisk ikke når sine aktivitetsbaserte inntektsmål. Utslagene er store når sykdomspanoramaet (covid) endres raskt. Dette kan – som vi har sett - gi finansielle utfordringer.

Det meldes inn mange ulike tiltak hvert år for å redusere kostnadene. I tabell 4 vises gjennomføringsprosent på sykehusnivå.

| Gjennomførings-prosent for Tiltak | 2016        | 2017        | 2018        | 2019        | 2020        | 2021        | 2022        | snitt       |
|-----------------------------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| <b>OUS</b>                        | <b>73 %</b> | <b>66 %</b> | <b>67 %</b> | <b>73 %</b> | <b>49 %</b> | <b>54 %</b> | <b>59 %</b> | <b>63 %</b> |

Tabell 4 Gjennomføringsprosent for Tiltak

Det er svak gjennomføringskraft mht reduksjon av kostnader.

## Drøfting

I den finansielle styringen av sykehuset er fordeling av «tilgjengelig likviditet» sentral. Ulike modeller fordeler midler til aktivitet i sykehusenes arbeidsfellesskap. Våre data illustrerer at sykehusets styringsmodell gir muligheter til å planlegge optimistisk. Både knyttet til planlegging av DRG- poeng og tiltak. Praktisering av modellen gir et insentiv til å skyve problemet over på andre. Dette er et sammensatt problem.

Hardin påpeker at det er ingen «teknisk løsning» på problemet med styring av en fellesressurs. For å unngå katastrofen er *«en ærlig politikk med "gjensidig tvang, gjensidig avtalt" nødvendig»* (Hardin, 1998:683). Styring må til for å begrense forbruk og sikre bærekraft. Dette er ikke nytt for økonomer. Vårt bidrag er knyttet til å peke på utfordringer ved praktisering av OUS sin økonomistyringsmodell.

Analysen viser at klinikkledere prioriterer økt pasientbehandling. Aktivitetsbasert finansiering gir utfordringer når aktiviteten endres (ref. covid). Slik finansiering gir utfordringer når kapasiteten må tilpasses en lavere totalfinansiering. Kraftig endring kan på overordnet nivå fremstå som nødvendig,

men på arbeidsfellesskapsnivå oppleves som et sjokk – en «svart svane». I planleggingen av 2023 fikk hele sektoren et slik sjokk. Aktørers rolle og perspektiv påvirker opplevelsen av slike hendelser. Hvilke tilbud skal prioriteres bort? Hva betyr signalene prislistene gir? Det er vanskelig å kutte i tilbud med aktivitetsbasert finansiering. Ikke all aktivitet i sykehus er finansiert med slike ordninger.

Analysen viser at det er utfordringer ved prioritering av dagens drift opp mot fremtidige investeringer. Langsiktig evne til å investere prioriteres ned. Sterk styring av tilgjengelig likviditet må til for å tilfredsstille eiers målsetning om «god drift». Diskusjon av normer for «god drift» kan bidra. Vår analyse viser at ambisjon om årsresultat minst lik 2,5% av driftsinntekt fremdeles er en ambisjon. Tallene peker mot at gjennomføring av vedtatte investeringsplaner byr på store utfordringer i fremtiden. Investeringsbeslutninger bygger på en framskrivning av inntektene i et gitt referanseår. Erfaringene i 2022 og budsjett 2023 viser at dette er en optimistisk praksis. Hvordan hindre optimistisk planlegging? Hva er «god» tilbakemelding til arbeidsfellesskap i sykehus?

Ostrom peker på at folk i praksis kan kommunisere og finne veier for samarbeid (Ostrom, 2007). «Allmenningen» trenger derfor ikke lede til tragedie. Felles styre av allmenningen er ikke problemet. Mennesker kan lære å samarbeide om å styre en felles ressurs. Hvordan styre aktivitet i sykehus gitt en fast bevilgning bør derfor debatteres. Oppmerksomhet kan rettes mot elementer i aktuell styringsmodell og samspillet mellom disse. Bør modellen forbedres? Mangler informasjon? Eller er det praktiseringen av styringsmodellen som er problemet? Dette bør man snakke sammen om.

Ostrom snakker om «*læringsprosess*» for å løse «*komplekse problemer*» (2007:15181). Å prioritere mellom pasientbehov innen en fast ramme er et slikt komplekst problem. Når «svarte svaner» inntreffer evner man å vedta et budsjett ved å bruke makt, men pasienttilbud kan forsvinne. År med satsning på psykisk helse kan eroderes ved hjelp av et krav til «tiltak». «Svarte svaner» har potensiale i seg til å svekke tilliten i relasjoner og viljen til å investere i læringsprosesser.

Vår analyse peker også på at stilt overfor utfordringer endres ikke adferden. Man utsetter endring. Strategien synes å være «*sakte og upresis type læring*» (Brunsson, 1998:431). For raske endringsprosesser kan være destruktive. Problemet for sykehuset er at man «*overser de langsiktige problemene som de selv må løse i fremtiden*» (Brunsson, 1998:424).

## Konklusjon

Vår analyse illustrerer risiko for selvisk beslutningstaking innenfor et system med en faste bevilgning og aktivitetsbaserte inntektsmodeller. Begrepet «allmenningens forbannelse» kan skape oppmerksomhet om behovet for å samtale om den interne styringsmodell. Hvordan kan praktisering av denne gjøres bedre? Mangler klinikklederne relevant styringsinformasjon? Eller er det den interne styringsmodellen som med fordel kan justeres?

## Referanseliste

- Brunsson, K. (1998). NON-LEARNING ORGANIZATIONS. *Scandinavian Journal of Management*, 14(4), 421-432. doi:[https://doi.org/10.1016/S0956-5221\(98\)00002-5](https://doi.org/10.1016/S0956-5221(98)00002-5)
- Hardin, G. (1998). Extensions of "The Tragedy of the Commons". *Science*, 280(5364), 682-683. Retrieved from <http://www.jstor.org/stable/2895325>
- Kjøllesdal, K. S. (2022). Økonomisk styring av norske sykehus med regnskapsloven: Ble styringen bedre? *Samfunn og økonomi*, 1, 78-91.
- Ostrom, E. (2007). A diagnostic approach for going beyond panaceas. *PNAS*, 104(39), 15181-15187. doi:<https://doi.org/10.1073/pnas.0702288104>