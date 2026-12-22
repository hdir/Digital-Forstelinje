# Oppdater høringssvar til NOU 2026: 12 Én helsetjeneste

Hent nye høringssvar som er publisert på [høringssiden](https://www.regjeringen.no/no/dokumenter/horing-nou-202612-en-helsetjeneste/id3190689/). Konverter dem til Markdown og gi dem metadata etter DF-profilen, på samme måte som svarene som allerede er samlet inn.

Les først [SKILL.md for konvertering og metadata](../skills/konvertering-og-metadata/SKILL.md). Les også DF-profilen i [metadata-schema.df.yaml](../data/metadata-schema.df.yaml), stammen i [metadata-schema.stamme.yaml](../data/metadata-schema.stamme.yaml) og eksemplet i [metadata-schema.df.eksempel.md](../data/metadata-schema.df.eksempel.md). Avsnittet «Innspillere og høringssvar» i [metadata-stamme-og-applikasjonsprofiler.md](../data/metadata-stamme-og-applikasjonsprofiler.md#innspillere-og-høringssvar) beskriver innspillerkategoriene og hvordan høringssvar modelleres.

Metadata lagres i sidefiler ved siden av originalen, ikke som front matter i Markdown. Hver sidefil har originalen som fokus. Markdown-versjonen er en avledet entitet (`MD-<id>`) med `wasDerivedFrom` til originalen.

## Filer

Alt ligger i `background/horing-nou-2026-12/`:

- `manifest.json` viser hva som er hentet. Fila oppdateres bare av skriptet.
- `input/` inneholder originalene og én sidefil `<navn>.metadata.md` per original. Høringen beskrives i sidefilen `input/horing-nou-2026-12.metadata.md`. Sidefilene genereres. Ikke rediger dem.
- `markdown/` inneholder konvertert Markdown uten front matter.
- `conversion-log.json` inneholder konverteringstidene. Fila oppdateres bare av skriptet.
- `klassifisering.json` inneholder vurderingene. Den har én post per svarnummer, og det er bare denne fila du skal redigere for hånd.
- `oversikt.md` genereres. Ikke rediger den.

## Steg

1. **Hent nye svar.** Kjør `py src/fetch_horingssvar.py`.
   - Hvis det står `New responses: 0  New documents: 0` og det ikke er feil, er det ingenting nytt. Si det til brukeren og stopp.
   - Hvis det kommer feil som HTTP 429, vent et par minutter og kjør skriptet på nytt. Allerede hentede svar lastes ikke ned igjen.
2. **Konverter.** Kjør `py src/convert_horingssvar.py`. Konverteringen tar omtrent 15 sekunder per fil, så bruk god ventetid.
   - Rapporter filer som feiler. Ikke skriv metadata for dem.
3. **Klassifiser nye svar.** Svar som har `status: collected` i manifestet, men ingen post i `klassifisering.json`, er nye. Les Markdown-filene til hvert nytt svar i sin helhet. Legg deretter til en post med svarnummeret (for eksempel `"054"`) som nøkkel, i samme format som de eksisterende postene:

   ```json
   {
     "agent_type": "Person | Organization | Agent",
     "stakeholder_category": "<kategori>",
     "category_basis": "<kategori>: kort begrunnelse på norsk.",
     "metadata_confidence": "high | medium | low",
     "documents": {
       "<filnavn i input/ med filendelse>": {
         "title": "Høringssvar fra <avsender> – NOU 2026: 12 Én helsetjeneste",
         "abstract": "1–3 nøytrale setninger om hovedsynspunktene.",
         "subject": ["3–7 emneord med små bokstaver"],
         "language": "nb | nn | en",
         "information_categories": ["stakeholder_view", "..."]
       }
     }
   }
   ```

   Regler:
   - Hvert dokument i svarets `documents` i manifestet skal ha en post under `documents`.
   - Kategoriene og reglene for dem står i schema-dokumentasjonen. Dette er de viktigste:
     - «Person som ikke har oppgitt navn (…)» får alltid kategorien `anonym` og `agent_type: Agent`. Skriv i `category_basis` hva innholdet tyder på.
     - En privatperson får `helsepersonell` bare når svaret selv sier at vedkommende skriver som helsepersonell.
     - Kategorien på regjeringen.no er bare et utgangspunkt.
   - Hvis avsender allerede har svart tidligere, skal kategorien være den samme som før. Validatoren kontrollerer dette.
   - Hvis navnet på regjeringen.no er feilstavet, legg til `"name": "<riktig navn>"` i posten. Se svar 053.
   - Når et svar har en kort følgetekst og en PDF med selve svaret, skal PDF-en ha hovedtittelen. Følgeteksten får tittelen «Følgetekst til høringssvar fra …».
   - Sammendraget skal ikke gjengi personlige helseopplysninger eller navn på tredjepersoner.
   - Ikke endre eksisterende poster med mindre brukeren ber om det.
   - Skriv `klassifisering.json` fra en UTF-8-fil eller med redigeringsverktøy. Ikke send Python-kode med æ, ø og å via stdin i PowerShell, for da blir tegnene til `?`.
4. **Skriv metadata.** Kjør `py src/build_horing_metadata.py`. Skriptet skriver sidefiler for alle dokumentene og for høringen, fjerner eventuell front matter fra `markdown/` og lager `oversikt.md` på nytt. Det skal stå `0 hoppet over`.
5. **Valider.** Kjør `py .llm/skills/konvertering-og-metadata/scripts/validate_df_metadata.py background/horing-nou-2026-12/input`. Validatoren kontrollerer:
   - sidefilene mot `metadata-schema.df.json`
   - at referansene løses
   - at agenter er definert likt i alle filer
   - at hver original har én sidefil og hver Markdown-fil er beskrevet én gang

   Rett alle feil, enten i `klassifisering.json` eller i skriptene, og kjør steg 4 og 5 på nytt.

## Rapport til brukeren

Gi en kort rapport på norsk med dette:

- Antall nye svar og dokumenter, med nummer, avsender og innspillerkategori.
- Svar uten innhold («uten merknader») og filer som feilet.
- Vurderinger som bør kontrolleres manuelt, for eksempel `metadata_confidence` medium eller low, grensetilfeller mellom helsepersonell og privatperson, og rettede avsendernavn.
- Den nye fordelingen på innspillerkategori, hentet fra `oversikt.md`.

Ikke commit endringene med mindre brukeren ber om det.
