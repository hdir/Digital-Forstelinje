# Gjennomgang av arkitekturbeskrivelsene for Digital førstelinje

Gjennomgang av innholdet i [docs](../../../docs) per 30.11.2026: 21 markdown-filer, 2 HTML-visninger og 19 Draw.io-filer med 61 sider. `strategi/veiviser-kapabiliteter.md` med tilhørende figur ble lagt til mens gjennomgangen pågikk og er tatt med, men er ikke sporet i git ennå. Bakgrunnsmaterialet i `background` og `private` (bare konverterte markdown-dokumenter) er brukt som fasit for hva arkitekturen skal svare på. Interne dokumenter er omtalt med tittel, ikke gjengitt.

Gjennomgangen følger skillene `virksomhetsarkitekt` og `archimate-modelleringv2`. Draw.io-filene er lest maskinelt (elementtyper, farger, relasjoner og sidenavn), ikke vurdert visuelt. Layout, overlapp og lesbarhet er derfor ikke kontrollert.

## Hovedfunn

Enkeltdelene holder gjennomgående god kvalitet. Målbildeanalysen og rollemodellen for rapport 2b er grundige, kildebelagte og tydelige på hva som er tolkning. Svakheten ligger mellom delene: den røde tråden som [metamodellen](../../../docs/why/index.md) lover (interessent → mål → tiltak → kapabilitet → rolle/prosess → tjeneste → applikasjon), er brutt mellom nesten hvert ledd.

1. **Fire ulike målsett lever side om side.** Forsiden viser et annet målsett enn målbildeanalysen, og de to eldre målfigurene bruker «Outcome» om noe annet enn analysen gjør.
2. **Ni kapabilitetslister uten felles navn eller ID-er.** Samme evne heter tjenestekatalog, verktøykatalog, verktøyoversikt, katalogtjenester og «oppdaging».
3. **To rollemodeller og fem interessentlister som bare delvis er avstemt.** Leverandører mangler i verdiforslaget, og kommuner er ikke egen interessent selv om de er en hovedgruppe i helsereforminnspillene.
4. **Tyngden ligger i motivasjons- og strategilaget.** Prosesser, informasjonsobjekter, applikasjons- og teknologilag er nesten ikke beskrevet, og prinsipper og krav finnes ikke.
5. **Veiviseren, som er navet i oppdraget, er bare beskrevet som en kapabilitetsliste.** Roller, tjenester og informasjon mangler. Økosystemet for verktøy er godt dekket på rolle- og markedssiden, men ikke på samhandlings- og datasiden.
6. **Nettstedet har publiseringsfeil.** Flere ferdige dokumenter står utenfor menyen, test- og promptfiler ligger i `docs`, og målbildeanalysen lenker til filer i `private`.

Anbefalingen er å ikke lage flere frittstående analyser nå, men å etablere fire felles kataloger (mål, interessent/aktør/rolle, kapabilitet og begrep) og knytte eksisterende figurer til dem. Se [Anbefaling og rekkefølge](#anbefaling-og-rekkefølge).

## Dekning mot metamodellen

| Ledd i metamodellen | Hva som finnes | Vurdering |
|---|---|---|
| Interessent, driver, barriere, verdi | `interessent/concern.md`, `verdi.md`, `helsereform.md` | God bredde. To barriereanalyser som ikke er koblet til hverandre. |
| Mål og outcome | `interessent/goals.md`, `malbilde-analyse.md`, forsidefiguren | Grundig, men fire målsett. |
| Prinsipp, krav, beskrankning | Tre krav i målfigurene («Samarbeide med NHN», «stegvis tilnærming», «Anvende Helsenorge») | Mangler i praksis. |
| Tiltak og veikart | `strategi/tiltak-kapabiliteter.md`, `business/digital-forstelinje-veikart.html` | Finnes, men med fire ulike faseinndelinger og blanding av tiltak, arbeidspakke og leveranse. |
| Verdikjede og kapabilitet | `strategi/value-chain.md`, `value-chain-apper.md`, `veiviser-kapabiliteter.md`, `helsepersonellplan-2040-digitale-kapabiliteter.md` | Rikt, men ni lister uten kobling. |
| Aktør og rolle | `business/aktor-rolle-malbilde.md`, `marked-roller-ansvar-2b.md` | Sterkeste del. Avstemmingen er forklart i tekst, ikke modellert. |
| Forretningsprosess og -tjeneste | Pasientflyt i grunnstrukturen, «Felles verktøyoversikt» som tekst | Svakt. Ingen prosess for kvalitetsvurdering, anskaffelse, tildeling eller oppfølging. |
| Informasjon | – | Mangler. |
| Applikasjon | `application/index.md` (én skisse), `business/oversikt-arkitekturlandskap-e-helsetjenester.md` | Landskapet for dagens tjenester er godt. Målbildet for økosystemet er en skisse uten navngitte tjenester eller standarder. |
| Teknologi | – | Mangler. Trolig riktig prioritering nå. |

## Funn: usammenheng på tvers av arbeidet

### 1. Mål

- **Fire målsett.** (a) G1–G3 med E1–E4 i [målbildeanalysen](../../../docs/interessent/malbilde-analyse.md), (b) fem mål på siden `goals-program`, der G3 er delt i tre, (c) fem «Fra … til …»-mål på siden `goals-TB`, og (d) seks mål på forsidefiguren `verdikjede-maal` («Klare mer selv», «Behandle flere med færre hender», «Behandling på lavest mulig omsorgsnivå» med flere). Ingen av dem viser til de andre.
- **Bildetekstene i `goals.md` stemmer ikke med innholdet.** Siden `goals-TB` beskrives som mål fra tildelingsbrevet, men inneholder mål som ikke står i TB2026-17 (digital helsetvilling, «godkjent og dokumentert effekt og refusjon»). Ordlyden fra tildelingsbrevet står på `goals-program`.
- **«Outcome» brukes om to ting.** Målbildeanalysen modellerer effektmål som Outcome og holder resultatmål utenfor. `goals-TB` og `goals-program` legger Outcome-elementene i grupper kalt «Resultatmål».
- **Virkemidler er modellert som mål.** «Finansiering og insentivordninger», «Standardisering og tydelig godkjenningsordning» og «Utvikle økosystemet for 3.parts applikasjoner» er Outcome i de eldre figurene. Målbildeanalysen sier uttrykkelig at finansiering og rammebetingelser er forutsetninger, ikke virkninger.
- **Refusjon er forutsatt ett sted og frarådet et annet.** Målet «Fra varierende kvalitet til godkjent og dokumentert effekt og refusjon» står mot vurderingen i 2b-notatet om at én refusjonsordning «neppe er riktig startpunkt».
- **2b-notatet er ikke koblet til målene i 2a.** Notatet sier at tiltakene skal justeres «når samfunnsmål og effektmål fra rapport 2a foreligger», mens målbildeanalysen allerede bruker de foreløpige målene (V1–V8 og seks resultatmål). Særlig tre resultatmål mangler motstykke i kjernemodellen:
    - Kompetanse hos helsepersonell: «Innføringsstøtte» er plassert under roller som kan vente.
    - Bærekraftig finansiering: «Finansieringsansvarlig» er plassert samme sted, riktignok med merknad om tidlig utredning.
    - Innsyn i og kontroll over helseopplysninger: ingen rolle eller evne har ansvaret for samtykke, innsyn og deling.

### 2. Interessenter, aktører og roller

- **Fem interessentlister.**

    | Kilde | Interessenter |
    |---|---|
    | Verdiforslag (`stakeholder-value`) | Innbygger, Helsepersonell, Virksomheter i helsesektoren, NHN, Helsedirektoratet, HOD |
    | Concerns (`*-concern`) | Innbygger, Helsepersonell, Leverandører, Virksomheter, Helsedirektoratet |
    | Verdikjeder | Innbygger, Helsepersonell, Leverandør, Helsevirksomheter, Myndighet |
    | Aktørkatalogen | Innbygger, Helsepersonell, Helsevirksomhet, Næringslivsaktør, Nasjonal infrastrukturaktør, Myndighet |
    | Helsereforminnspill | Sju grupper, blant annet kommuner, ideelle organisasjoner og forskning |

    Leverandører har ikke verdiforslag, NHN og HOD har ikke concerns, og kommuner, brukerorganisasjoner, FHI, DMP og Datatilsynet er ikke interessenter i DF-modellene selv om 2b-notatet gir dem roller eller tilsyn.

- **Rollekatalogen og kjernemodellen er avstemt i tekst, men ikke helt.** Katalogen har 6 aktører og 23 roller, kjernemodellen 10 roller pluss 15 som kan vente. Avvik:
    - «Strategisk eier» finnes ikke i katalogen, som samler alt under «Myndighet».
    - «Faglig bidragsyter» (to ganger i katalogen) er ikke plassert i kjernemodellen. Trolig hører den til økosystemforumet.
    - Katalogen gir «Innkjøper» bare til Myndighet. Kjernemodellen gir den også til kommuner, helseforetak og innbyggeren.
    - Sammendraget i katalogen nevner «utprøver», «driftsansvarlig» og «videreutvikler», som ikke står i tabellen eller figuren.
    - «Behandler og oppfølger» og «Anbefaler og tildeler» har overlappende definisjoner.
- **Sløyfetabellen og kjernefiguren viser ikke det samme.**

    | Sløyfe i tabellen | I figuren |
    |---|---|
    | Rammer: Økosystemforvalter → Verktøyleverandør og Tjenesteyter | Ingen slike piler. Økosystemforvalter er bare koblet til Kvalitetsvurderer, Strategisk eier og Effekt- og forbedringsansvarlig. |
    | Bruk: Tjenesteyter ↔ Bruker | Ingen direkte relasjon. Går via Behandler. |
    | Behandling: Verktøyleverandør → Behandler | Ingen direkte relasjon. Går via Plattform. |
    | Læring: Bruker, Tjenesteyter og Verktøyleverandør → Effekt- og forbedringsansvarlig | All flyt går via Plattform. |

    Det siste punktet er mer enn tegneteknikk. Figuren gjør plattformen til formidler av bruks- og utfallsdata, noe tabellen ikke sier. Verktøytipset tar forbehold («ikke en beslutning om sentral lagring»), men valget bør stå i teksten.
- **Tjenesten «Verktøyoversikt» og økosystemforumet er beskrevet som ArchiMate-elementer, men ikke tegnet.** Figuren har bare roller.

### 3. Kapabiliteter, tiltak og faser

- **Ni kapabilitetslister.** `verdikjede-overordnet` (16), `økosystem` (28), `tjeneste-kjede` (11), `kapabilitetskart-okosystem` (19 pluss 8 ressurser), `tiltak-programmet` (12), det nye veiviserkartet (25), Helsepersonellplan-notatet (7), «Evnene» i 2b-notatet (11) og kapittel 6.5 i landskapsdokumentet (8). De to kartene for økosystemet overlapper uten å være avstemt, og veiviserkartet overlapper med `verdikjede-overordnet` uten å vise til den.
- **Tiltaksfigurene blander elementtyper.** Målbildeanalysen fastslår at plan er Course of Action, prosjektarbeid Work Package og leveranse Deliverable. I `tiltak-kapabiliteter.drawio` er arbeidsspor og programledelse Course of Action, og leveranser som «Anskaffelsesstrategi – selvhjelpsverktøy», «Kunnskap- og erfaringsoppsummering» og «Nasjonal veiviser konsept 12c» er kapabiliteter. «Digital veiviser» er kapabilitet her, men Course of Action i målbildeanalysen.
- **Gruppen «Prosjekter nevnt i Tildelingsbrev» er upresis.** Den inneholder Nettlegen (forankret i TB2026-15) og «Kvalitetsvurdering av helseapper», men ikke deloppdrag 4 om forebygging og helsekompetanse.
- **Fire faseinndelinger.** Fase 1 og 2 samt tre trinn i 2b-notatet, tre løp i Helsepersonellplan-notatet, kort/mellomlang/lang sikt i behovsanalysen og tidsbåndene i veikartet. Ingen felles tidsakse.
- **Veikartet dekker ikke oppdraget.** Det viser tiltak fra e-helsestrategien og oppgir selv at veiviser, nettlege og automatiserte tjenester mangler. Det er altså et veikart for omgivelsene, ikke for Digital førstelinje.

### 4. Begreper

| Tema | Varianter i bruk | Hvorfor det betyr noe |
|---|---|---|
| Verktøyene | digitale selvhjelps- og behandlingsverktøy, helseapper, apper, 3.parts applikasjoner, helseverktøy, digitale verktøy | Målbildet har en definisjon som bør gjelde overalt. |
| Oversikten | tjenestekatalog, verktøykatalog, verktøyoversikt, katalogtjenester, «oppdaging og orkestrering» | Tjenestekatalog (helsetjenester) og verktøykatalog (verktøy) er to ulike ting som veiviseren trenger begge. |
| Kvalitet | kvalitetsvurdering, kvalitetssikring, godkjenning, godkjenningsordning | 2b-notatet skiller skarpt mellom kvalitetsvurdering og regulatorisk godkjenning. Verdikjedene og målfigurene bruker «godkjenning» om begge. |
| KI-tjenesten | offentlig KI-tjeneste for helserelaterte spørsmål, målrettede helseråd, personlige helseråd, KI-helseråd | Samme tiltak under fire navn. |
| Evne | kapabilitet, evne, førstelinjeevne, funksjon | Brukes om hverandre. |
| Egeninnsats | selvhjelp, egenmestring, egenbehandling, veiledet selvhjelp, eBehandling | Skillet selvhjelp/helsehjelp er et av veivalgene i målbildet og styrer ansvar og finansiering. |

`background/ordlister-og-begrepsdefinisjoner.md` lister kilder til definisjoner, men `docs` har ingen egen begrepsliste.

### 5. Landskap og applikasjon

- **Figur og tabell i landskapsdokumentet avviker.** Figuren har pilen Kjernejournal → Journalinnsyn («delt journal-/kritisk info») som ikke står i koblingstabellen i kapittel 3. Tabellen kobler Pasientens rekvisisjoner til «Oppgave / Hendelsesvarsel», figuren bare til Hendelsesvarsel. Kapittel 6.1 sier at PIL «inngår i den felles grunnmuren (kap. 4)», men figuren har ingen PIL-boks.
- **Koblingen Pasientens måledata → Journalinnsyn er en tolkning.** Kilden sier «gjennom Helsenorge», ikke hvilken tjenestegruppe.
- **Landskapet og økosystemskissen møtes ikke.** Helsenorge-gruppen «Verktøy» er der økosystemet treffer dagens landskap, men er bare en boks. Skissen i `application/index.md` har generiske tjenester («Integrasjonslag», «Datadeling», «Innlogging») uten kobling til HelseID, Innbygger-STS, personvernkomponenten, Pasientens måledata eller Velferdsteknologisk knutepunkt.
- **Målarkitekturen for datadeling i digital hjemmeoppfølging er ikke brukt.** Den ligger i `background/samhandling/markdown` og er det nærmeste eksisterende mønsteret for data fra innbyggerens verktøy til fagsystem.
- **Teksten bærer spor av arbeidsprosessen.** «Dette rettet blant annet opp i den tidligere påstanden …» (kap. 3) og «slik brukeren av dette dokumentet peker på» (kap. 6.1) hører ikke hjemme i en arkitekturbeskrivelse. «Direktoratet for e-helse/Norsk helsenett opererer allerede med …» (kap. 5) bør oppdateres. Direktoratet ble innlemmet i Helsedirektoratet i 2024.
- **Pasientflyten i grunnstrukturen har ingen digital førstelinje.** Figuren viser fastlege, legevakt, sykehus og sykehjem, men ikke Helsenorge, veiviser, nettlege eller selvhjelp. Kommunale lavterskeltilbud (Rask psykisk helsehjelp, helsestasjon, frisklivssentral) mangler også.

### 6. Publisering og modellhygiene

- **Menyen i `mkdocs.yml` mangler ferdige dokumenter:** `marked-roller-ansvar-2b.md`, `aktor-rolle-malbilde.md`, `helsepersonellplan-2040-digitale-kapabiliteter.md` og den interaktive kjernemodellen. README-sjekklisten er utdatert (bare «Verdi og stakeholders» er krysset av).
- **Filer som ikke bør publiseres ligger i `docs`:** `business/grunnstruktur.md` er en prompt, `interessent/demo-barrierer.drawio` og `test-barriere.drawio` er forsøk, og `konvertering-og-metadata-prosess.md` og `why/ai-verdi-kjede.drawio` handler om arbeidsmetoden i repoet, ikke om Digital førstelinje.
- **Målbildeanalysen lenker til `private/markdown`** (sju steder) og oppgir filnavn og linjenumre. Lenkene er brutt på nettstedet, og linjenumre blir feil når kildene konverteres på nytt. 2b-notatet bruker en bedre form: «internt arbeidsdokument, publiseres senere».
- **Det nye veiviserdokumentet gjengir et internt arbeidsdokument.** Det lenker til `private/markdown` og gjengir kapabilitetsbeskrivelser og foreløpige modenhetsvurderinger derfra. Avklar om innholdet kan publiseres før filen sjekkes inn. Figuren bruker dessuten `#D5E8D4` og `#DAE8FC` i stedet for strategifargen, og teksten omtaler fargene som mørk og lys blå.
- **To lenkestiler til `background`.** Relative lenker ut av `docs` (14 stykker i tre filer) virker ikke på det bygde nettstedet. GitHub-lenkene i 2b-notatet virker.
- **Veikartet viser til feil mappe.** `digital-forstelinje-radar-veikart-data.md` ligger i `background/annet/analyser`, ikke i `background/annet/markdown`.
- **Sidenavn som ikke treffer.** `application/index.md` ber om siden `3partsintegrasjon`, men siden heter `okosystem-runtime`. Veiviserdokumentet ber om «Kapabilitetskart for digital veiviser», mens sidene heter `Kapabilitetskart` og `Illustrerte relasjoner`, så den andre siden vises ikke. Fire andre figurer har samme avvik, men bare én side i filen.
- **15 av 61 Draw.io-sider er ikke i bruk**, blant annet `tiltak-arkitektur`, `barrierer-pr-interessent`, `intern-prosess` og første side i `prosess.drawio`.
- **Feil i figurene.** Liste i [vedlegget](#vedlegg-konkrete-feil-i-figurene).
- **Tre representasjoner av kjernemodellen** (markdown, Draw.io og HTML, pluss en PowerPoint i `private`) må vedlikeholdes hver for seg.
- **Avvik fra modelleringsskillen.** De to landskapsfigurene bruker vanlige bokser i standardfargene til Draw.io, ikke ArchiMate-elementer. Grønnfargen kan leses som teknologilag. Bare målbildeanalysen og kjernemodellen har verktøytips.

## Forslag: tydeligere arkitekturbeskrivelser

1. **Én målmodell.** La G1–G3, E1–E4 og R1 i målbildeanalysen være autoritative. Merk `goals-TB` og `goals-program` som historiske eller ta dem ut, og bytt målene på forsidefiguren med G1–G3. Flytt «Finansiering», «Standardisering» og tilsvarende fra Outcome til krav eller kapabilitet.
2. **Én interessent-, aktør- og rolleliste.** Bruk aktørkatalogen som grunnlag, legg til Strategisk eier, kommune som egen aktør og tilsynsmyndighetene, og vis i én tabell hvilke katalogroller hver kjernerolle dekker. Bruk samme interessentnavn i verdi, concerns og verdikjeder.
3. **Ett kapabilitetskart i to nivåer.** Forslag til inndeling, som dekker alle ni listene:

    | Nivå 1 | Eksempler på nivå 2 | Dekker i dag |
    |---|---|---|
    | Førstelinjeevner (innbygger og behandler) | Kartlegging, triagering, veivisning, målrettede helseråd, egenmestring, veiledet selvhjelp, plan og oppfølging | `verdikjede-overordnet`, veiviserkartet |
    | Økosystem og marked | Kvalitetsvurdering, verktøyoversikt, anskaffelse og avtale, finansiering, innføringsstøtte, effektmåling | `kapabilitetskart-okosystem`, «Evnene» i 2b |
    | Grunnmur | Tjenestekatalog, samhandling og hendelser, identitet og samtykke, informasjonsforvaltning, logging | `økosystem`, `tjeneste-kjede`, landskapsdokumentet kap. 6.5 |
    | Styring | Strategisk retning, regelverk, normering, gevinstoppfølging | `økosystem`, Helsepersonellplan-notatet |

    Gi hver kapabilitet en ID og bruk den i alle figurer og tabeller.
4. **Skill tiltak, arbeidspakke og leveranse** i tiltaksfigurene, slik målbildeanalysen allerede beskriver. Da blir det mulig å vise hvilke leveranser som bygger hvilke kapabiliteter.
5. **Lag en sporbarhetstabell på forsiden.** Én rad per deloppdrag i TB2026-17, med kolonner for mål, kapabilitet, rolle, tjeneste og lenke til beskrivelsen. Tomme celler viser hva som mangler.
6. **Tegn det teksten allerede sier.** Legg tjenesten «Verktøyoversikt», informasjonsobjektet for verktøy og økosystemforumet inn i kjernefiguren, og rett avvikene mot sløyfetabellen.
7. **Legg til en begrepsliste** i `docs` med 15–20 begreper, først og fremst de i tabellen under funn 4.
8. **Rydd i publiseringen.** Oppdater menyen, flytt prompt, test- og metodefiler ut av `docs`, bruk én lenkestil og én omtaleform for interne kilder.

## Videre arbeid for et mer komplett rammeverk

### Digital førstelinje samlet

- **Tjenestekonsept som én sammenhengende modell.** Konseptskissen har ni tjenestetyper, tildelingsbrevet fem deloppdrag og tiltaksfigurene seks prosjekter. Lag én figur som viser hvordan de henger sammen, og legg den over pasientflyten i grunnstrukturen slik at det går fram hvor digital førstelinje møter fastlege, legevakt, kommune og sykehus.
- **Arkitektur for veiviseren.** Deloppdrag 5 er navet. `verdikjede-overordnet` og det nye veiviserkartet lister kapabilitetene, og veiviserkartet sier selv at grenser, overlapp og ansvar er uavklart. Det som mangler er roller, ansvar for kunnskapskilder og svar, tjenestekatalog som informasjonsobjekt, og valget mellom én inngang med «dirigent» og flere deltjenester. Behovsanalysen i `background/df/results` peker på at første trinn kan realiseres uten personidentifiserbare data. Det bør stå som en arkitekturbeslutning.
- **Forholdet til tilgrensende oppdrag.** `claude-relationships-df.md` viser at blant annet TB2026-83 (Mitt sykehusvalg), TB2026-52 (helseteknologiordningen), TB2026-50 (digital samhandling) og NHN 2026-05 leverer forutsetninger. Oversikten bør løftes inn i `docs` som avhengighetskart.
- **Felles veikart.** Én tidsakse med overgangsarkitekturer (for eksempel 2027, 2028–2030 og senere) som erstatter de fire faseinndelingene.
- **Prinsipper og krav.** Kandidater finnes allerede spredt i teksten: «digitalt når det går, menneskelig når det trengs», ikke-digitalt alternativ, risikoproporsjonale krav, atskilte funksjoner for vurdering, innkjøp og evaluering, plattformen gjør ingen faglig vurdering, data gjenbrukes bare med avklart formål, menneskelig eskalering ved KI.
- **Risiko og forsvarlighet som eget tverrsnitt.** Undertriagering, utsatt nødvendig behandling og digital ulikhet er nevnt enkeltvis. De bør knyttes til kapabiliteter og krav.

### Økt bruk av digitale verktøy og helseapper

- **Koble 2b til 2a.** Lag en tabell fra tiltakene og evnene i 2b-notatet til V1–V8 og resultatmål 1–6, og lukk hullene som er nevnt under funn 1.
- **Beskriv prosessene bak rollene.** Fire prosesser bærer modellen: kvalitetsvurdere og oppføre, anskaffe og avtale, tildele og følge opp i forløp, og måle effekt og revurdere. Verdikjedene for leverandør, virksomhet og myndighet er et godt utgangspunkt, men trinnene er ikke koblet til roller.
- **Del modellen etter segment.** 2b-notatet skiller mellom selvhjelp uten oppfølging, egenmestring med oppfølging og verktøy som inngår i helsehjelp. Roller, dataflyt og finansiering er ulike, og figurene bør vise det.
- **Modeller adopsjon på tre nivåer.** Forskningsartikkelen «Readiness for Delivering Digital Health at Scale» i `background/forskning` deler modenhet i makro (marked, infrastruktur, politikk), meso (virksomhet) og mikro (fagperson og innbygger). Barrierene fra helsereforminnspillene og fagrådet kan sorteres på samme måte og kobles til tiltak. I dag står de to barriereanalysene ved siden av hverandre.
- **Indikatorer.** Målbildeanalysen sier at effektmålene må operasjonaliseres. Knytt indikatorer for bruk, tilgang, effekt og ressursbruk til kapabiliteten for effektmåling og til de tre målenivåene (pasient, verktøy, populasjon).

### Økosystem for selvhjelps- og behandlingsapper

- **Livsløp for et verktøy som informasjonsmodell.** Tilstander (utviklet, vurdert, oppført, anskaffet, tildelt, i bruk, revurdert, avviklet) med ansvarlig rolle per overgang. Avviklingen av Slutta og Gå10 viser at siste del mangler i dag.
- **Informasjonsobjekter.** Verktøy med produktopplysninger, kvalitetsvurdering, avtale, tildeling, plan, egenmåling, utfallsdata og samtykke. Dette er grunnlaget for kravene til verktøyoversikten og til utfallsdata «i standard format».
- **Samhandlingsmønstre mellom verktøy og tjenesten.** Landskapsdokumentet beskriver tre strategier og behovet for hendelser. Bruk dem på fire konkrete flyter: tildeling fra fagsystem, innlogging og samtykke, egenmålinger og utfallsdata tilbake til behandler, og aggregerte data til evaluering. Her bør målarkitekturen for digital hjemmeoppfølging, Pasientens måledata, Pasientens planer og helsedataforordningens krav til apper vurderes samlet.
- **Beslutningslogg for veivalgene.** Målbildet lister ti sentrale veivalg. Lag en tabell som viser hvilke 2b-notatet foreslår svar på (Helsedirektoratets rolle, Helsenorges rolle, finansiering, forvaltning over tid), hvilke som er delvis berørt (nivå på kvalitetskrav, grensen selvhjelp/helsehjelp) og hvilke som står åpne (obligatoriske grensesnitt, grad av nasjonal styring).
- **Plattformens rolle som dataformidler.** Avklar om utfallsdata skal gå via plattformen eller direkte fra tjeneste og leverandør til evalueringsmiljøet (se funn 2). Valget påvirker dataansvar, rettslig grunnlag og kostnader hos NHN.
- **Sammenlign med andre lands økosystemer på samme rollesett.** 2b-notatet nevner Tyskland, Sverige og Belgia for finansiering. Samme sammenligning for kvalitetsvurdering, katalog og datadeling vil vise hva som faktisk er nytt i den norske modellen.

## Anbefaling og rekkefølge

| Alternativ | Innhold | Vurdering |
|---|---|---|
| 0. Fortsette som nå | Nye analyser lages ved behov | Hver analyse er god, men avstanden mellom dem øker, og nettstedet blir vanskeligere å lese. |
| 1. Rydde og etablere felles kataloger | Tiltakene under, i dagens verktøy (markdown og Draw.io) | **Anbefales.** Lav kostnad, bygger på det som finnes, og gjør hullene synlige. |
| 2. Ett modellrepositorium | Én ArchiMate-modell der figurene er visninger | Gir reell konsistens, men krever verktøybytte og opplæring. Bør vurderes når katalogene er stabile. |

Foreslått rekkefølge for alternativ 1:

1. Rett feilene i [vedlegget](#vedlegg-konkrete-feil-i-figurene) og publiseringsfeilene under funn 6.
2. Velg autoritativ målmodell og oppdater forsiden og `goals.md`.
3. Lag de tre andre katalogene (interessent/aktør/rolle, kapabilitet, begrep) og sporbarhetstabellen.
4. Avstem kjernefiguren mot sløyfetabellen og koble 2b til 2a.
5. Beskriv veiviseren og de fire samhandlingsflytene for verktøy.
6. Samle fasene i ett veikart, og legg til prinsipper og beslutningslogg.

Forutsetninger: Punkt 2 og 3 krever at programmet tar stilling til hvilke målformuleringer og rollenavn som gjelder. Punkt 5 avhenger av avklaringer med Norsk helsenett om Helsenorge.

## Vedlegg: konkrete feil i figurene

| Fil og side | Feil |
|---|---|
| `business/intern-prosess.drawio` | Etiketten «Utvikle» inneholder innlimt, kodet diagramdata. |
| `notes/london-aktor.drawio` | Samme feil i «KI prosjektet», «Oslo kommune» og «NHN». |
| `strategi/value-chain.drawio`, `verdikjede-pasient` | 8 av 24 piler er ikke festet i begge ender. |
| `strategi/value-chain.drawio`, `verdikjede-helsepersonell` | 7 av 22 piler er ikke festet. |
| `strategi/value-chain.drawio`, `verdikjede-virksomheter` og `verdikjede-myndighet` | Verdiene er nesten ikke koblet til trinnene. Flere «verdier» er egentlig behov eller forutsetninger. |
| `strategi/value-chain.drawio`, flere sider | «Innnbygger», «Katlegging», «Lagring?». Enkeltkapabiliteter har avvikende farge (`#FFCCCC`). |
| `strategi/value-chain-apper.drawio` | «makedsplass», 3 piler ikke festet. |
| `strategi/tiltak-kapabiliteter.drawio` | «Arbeidssport 2», relasjoner merket «delmengde?», gruppe og kapabilitet heter begge «Økosystem». |
| `interessent/motivasjon-interessent.drawio`, `helsedirektoratet-concern` | Outcome med teksten «?», 3 piler ikke festet. «Styring internt er rotete» bør omformuleres på et åpent nettsted. |
| `interessent/motivasjon-interessent.drawio`, `goals-*` | «tyelig», «Rammner». |
| `business/oversikt-arkitekturlandskap-e-helsetjenester.drawio` | Én pil fra ID-porten/Innbygger-STS mangler mål. Timeavtaler, Oppgave og Helsekontakter står uten relasjoner. |
| `application/applikasjon-3part.drawio` | «Applikasjons spesifikk integrasjon» peker på seg selv. Aktørene er tegnet som forretningsroller i et applikasjonsdiagram. |
| `business/aktor-rolle-malbilde.md` | Overskriften «Kilder» er tom. |
| `interessent/malbilde-analyse.md` | Figuren `DF-samlet-oversikt` vises to ganger. Linjehenvisningen til Leveranse 2a er 709–753 i teksten og 709–736 i figuren. |

Antall ufestede piler og elementtyper er hentet maskinelt fra Draw.io-filene. Noen ufestede piler kan være bevisste tegnehjelpere.
