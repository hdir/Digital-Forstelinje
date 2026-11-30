# Forslag til kapabilitetsbeskrivelser for digital veiviser – kommentar

Kommentar til endringene som ble gjort 30.11.2026 i [veiviser-kapabiliteter.md](../../../docs/strategi/veiviser-kapabiliteter.md), og forslag til radene som ikke ble endret.

## Hva som er lagt inn

22 av 24 rader har fått tillegg merket **Forslag**. Eksisterende tekst står urørt, og Veivisning og Tjenestekatalog er ikke endret.

- **Beskrivelse og verdi:** lagt til for de 16 kapabilitetene som bare var «nevnt».
- **Bare verdi:** lagt til for Målrettede helseråd, Kvalitetssikring og Samhandling, som hadde beskrivelse, men ingen verdi.
- **Modenhet:** lagt til for 22 rader, i samme inndeling som de to eksisterende (juridisk, forretningsmessig, teknisk/semantisk). Dimensjoner kildene ikke omtaler, er utelatt eller merket «ikke omtalt».
- **Kilder:** hvert forslag har en kode som peker til en kildetabell nederst i dokumentet. Bare kilder som er publisert i `docs` eller ligger åpent i `background` er brukt, ikke dokumentene i `private`.

## Forslag som er egne vurderinger

Tre forslag er vurderinger, ikke bare sammenstilling av kildene:

- **Plattform** foreslås tatt ut som kapabilitet, fordi den realiserer evner og ikke er en evne selv.
- **Administrering** foreslås vurdert tatt ut eller slått sammen med Bestilling, siden behovsanalysen anbefaler at Digital førstelinje bruker den uten å eie den.
- **Planlegging** og **Behandlingsplan** er skilt som felles evne og klinisk evne, men kan like gjerne slås sammen.

Modenhet for Triagering (juridisk) er utledet fra veivisning og målbildets veivalg, og er merket «trolig».

## Forslag til rader som allerede er beskrevet

Disse er ikke lagt inn i dokumentet.

### Veivisning

- Modenheten gjelder det fulle målbildet. Behovsanalysen peker på at et første trinn kan lages uten personidentifiserbare data, og er da juridisk mer modent enn raden sier.
- Legg til at første trinn har frist 31.12.2026 i TB2026-17, og at e-helsestrategiens veikart ikke har noen rad for veiviseren.
- Presiser at veivisning peker både til verktøy og til helsetjenester, altså to ulike kataloger.

### Tjenestekatalog

- Del raden i to: katalog over helsetilbud og oversikt over verktøy. De har ulikt innhold, ulike eiere og ulik modenhet.
- «Uavklart behov» stemmer dårlig med kildene. 2b-notatet dokumenterer behovet per rolle, og Akson viser at en fjerdedel ikke vet om tilbudet finnes i kommunen. Det uavklarte er forvaltning og eierskap.
- Akson beskriver katalogen som strukturert og liten i volum, med FHIR `HealthcareService` og eksisterende registre som grunnlag. Det kan stå under teknisk/semantisk.
- Forkortelsen «OKT» bør skrives ut.

### Kartlegging

- Avgrens mot Egen-rapportering: kartlegging ved inngangen, egenrapportering under oppfølging.

### Triagering

- Legg pasientsikkerhet til i verdien (lav risiko for undertriagering, som står i verdikjedefiguren for innbygger) og menneskelig eskalering som krav.

### Målrettede helseråd

- Velg ett navn, og avgrens mot Helseinformasjon: råd bruker individuelle opplysninger, informasjon gjør det ikke.

### Kvalitetssikring

- Beskrivelsen tar med CE-merking. 2b-notatet skiller skarpt mellom kvalitetsvurdering og regulatorisk godkjenning, så «kvalitetsvurdering» er et mer presist navn.

### Informasjonsforvaltning

- Beskrivelsen dekker bare faglig innhold, mens «felles semantisk modell mangler» går igjen som gap. Enten utvid den til kodeverk og semantikk, eller gi den et smalere navn.

### Samhandling

- Legg til varsling og hendelser. Landskapsbeskrivelsen peker på dette som det som mangler for sammenhengende forløp.

## Ikke gjort

- `docs/strategi/veiviser-kapabiliteter.drawio` er ikke oppdatert med forslagene.
- [Gjennomgangen av arkitekturbeskrivelsene](review-arkitekturbeskrivelser.md) omtaler en lenke til `private` i veiviserdokumentet. Den lenken er fjernet i gjeldende versjon, så det punktet er utdatert.
