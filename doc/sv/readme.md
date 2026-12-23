# Academic Qualis — Användarhandbok

**Version 1.0.0** · Författare: **Melhym Quemel** — <mpquemel@gmail.com> · [Projektsida](https://github.com/mpquemel/academicqualis)

## 1. Beskrivning

**Academic Qualis** (`academicqualis`) är ett NVDA-tillägg som med en enda tangenttryckning kontrollerar **Qualis CAPES**-nivån för en vetenskaplig tidskrift utifrån dess **ISSN** som kopierats till urklipp.

Med ett enda kortkommando kan du:

- Höra tidskriftens senaste nivå och utvärderingsperiod (till exempel `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`).
- Öppna en historikrapport med alla utvärderingsperioder som finns i databasen och alla tidskriftens utvärderingsområden.
- Arbeta helt **offline**: databasen är inbyggd i tillägget, ingen nätverksåtkomst sker och ingenting skickas någonstans.

Tillägget riktar sig till forskare, studenter, redaktörer och granskare som behöver känna till Qualis-nivån medan de läser en artikel, skriver en uppsats eller jämför tänkbara tidskrifter.

## 2. Krav

- **NVDA 2026.1 eller senare** (Python 3.13, 64-bit).
- **Windows 10 eller senare**.
- **Ingen internetanslutning krävs** — databasen är lokal och skrivskyddad.

## 3. Installation

1. Ladda ner paketet `academicqualis-1.0.0.nvda-addon`.
2. Öppna filen direkt, eller gå till **NVDA-menyn → Verktyg → Tilläggsbutik → Installera från extern källa** och välj den nedladdade filen.
3. Bekräfta installationsfrågan och starta om NVDA när du uppmanas till det.
4. Tryck på **NVDA+Shift+Q** för att kontrollera ett ISSN.

För att ta bort det senare: **NVDA-menyn → Verktyg → Tilläggsbutik → Installerade tillägg → Academic Qualis → Ta bort**.

## 4. Kommandon och kortkommandon

| Kortkommando | Kategori | Åtgärd |
|---|---|---|
| **NVDA+Shift+Q** | Academic Qualis | Kontrollerar det ISSN som finns i urklipp. **Enkeltryck:** läser upp den senaste nivån och perioden. **Dubbeltryck:** öppnar historikrapporten för Qualis Capes. **Tredje tryckningen eller fler:** ignoreras (inget extra fönster). |

Du kan anpassa detta kommando när som helst i **NVDA-menyn → Inställningar → Inmatningskommandon → Academic Qualis**.

> **Tips.** Skriptet är markerat som "tala på begäran": i NVDA:s talläge *på begäran* (tal på förfrågan) läser **NVDA+Shift+Q** ändå upp resultatet, eftersom kommandot är en uttrycklig begäran från användaren.

## 5. Hur ISSN läses av

1. Kopiera text som innehåller ett ISSN — det behöver inte bara vara själva ISSN-numret. Du kan till exempel markera hela meningen `Publicerad i Revista X, ISSN 0004-2749, vol. 13` och trycka på **Ctrl+C**.
2. Tryck på **NVDA+Shift+Q**.
3. Tillägget hämtar ut det första **giltiga** ISSN-numret ur texten: det godtar formaten `1234-5678` (med bindestreck) och `12345678` (utan bindestreck), utan skiftlägeskänslighet för kontrollsiffran `X`.
4. ISSN-numret valideras med sin **kontrollsiffra** (ISO 3297). Nummer som inte är ett riktigt ISSN — ett postnummer, ett datum som `20260708`, ett telefonnummer — ignoreras och sökningen fortsätter genom texten.
5. Först efter valideringen slås tidskriften upp i den inbyggda databasen.

> **Obs.** Om flera ISSN förekommer i den kopierade texten används det första giltiga. För ett annat ISSN kopierar du bara det ISSN-numret eller justerar markeringen.

## 6. Användning steg för steg

### 6.1 Enkeltryck — snabb nivå

1. Kopiera ett ISSN, till exempel `0004-2749`.
2. Tryck på **NVDA+Shift+Q** en gång.
3. NVDA läser upp: `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia (Impresso)`.

Uppläsningen innehåller alltid utvärderingsperioden, så att en tidskrift vars senaste utvärdering är äldre än den aktuella fyraårsperioden inte förväxlas med en aktuell.

### 6.2 Dubbeltryck — fullständig historikrapport

1. Med samma ISSN fortfarande i urklipp trycker du på **NVDA+Shift+Q** igen (snabbt).
2. NVDA öppnar rapporten **Qualis Capes-historik** i HTML-bläddringsläge, med:

- **tidskriftens titel**;
- **ISSN**;
- **utvärderingsområdena** — när tidskriften har fler än ett område listas alla (upp till 50; t.ex. förekommer *Arquivos Brasileiros de Oftalmologia* inom 20 områden);
- **utvärderingshistoriken**, en rad per hittad period: `2010-2012: B1`, `2021-2024: A4`.

3. Navigera i rapporten med NVDA:s vanliga tangenter för bläddringsläge: **H** för rubriker, **K** för länkar, piltangenter för att läsa rad för rad. Rapporten har knappen **Stäng** och knappen **Kopiera** (för att kopiera texten till urklipp).
4. Tryck på **Enter** på knappen Stäng (eller **Escape**) för att återgå.

### 6.3 Vad perioderna betyder

Den inbyggda databasen omfattar fyra utvärderingsperioder:

| Period | Täckning |
|---|---|
| 2010-2012 | Partiell (endast en del av tidskrifterna finns med) |
| 2013-2016 | Partiell |
| 2017-2020 | Partiell |
| 2021-2024 | Fullständig utvärdering (alla tidskrifter) |

När tidskriften inte har någon utvärdering under den senaste perioden visar enkeltrycket ändå den senast hittade perioden, tydligt daterad — till exempel `Qualis B4 (2010-2012), ...`.

> **Tips.** För att jämföra två tidskrifter kopierar du det första ISSN-numret, trycker på **NVDA+Shift+Q**, kopierar sedan det andra ISSN-numret och trycker igen. Om den andra tryckningen kommer för snabbt efter den första tolkar tillägget det som ett dubbeltryck och öppnar rapporten för den första tidskriften; kopiera det nya ISSN-numret (Ctrl+C) mellan de två tryckningarna — då återställs sekvensen.

### 6.4 Uppläsning av resultatet i andra situationer

| Vad som händer | Vad du hör |
|---|---|
| Urklipp innehåller ingen text eller kan inte läsas | `Urklipp är tomt eller har ogiltigt format.` |
| Texten saknar ISSN med giltig kontrollsiffra | `Inget giltigt ISSN hittades i urklipp.` |
| Giltigt ISSN men finns inte i databasen | `ISSN 0000-0000 hittades inte i Qualis-databasen.` |
| Tidskrift hittad | `Qualis <nivå> (<period>), <titel>` |
| Databasindexet kan inte läsas | `Kunde inte läsa databasen.` (detaljer i NVDA-loggen) |

## 7. Tips för blinda och synskadade användare

- Resultatet läses upp via NVDA:s tal, så det fungerar med valfri talsyntes och i valfri talhastighet.
- Rapporten vid dubbeltryck är ett inbyggt HTML-fönster för bläddringsläge i NVDA: det följer dina NVDA-inställningar (skiljeteckennivå, bläddringsläge, uppläsning av länkar).
- I rapporten kopierar knappen **Kopiera** hela texten så att du kan klistra in den i ett e-postmeddelande, en rapport eller ett kalkylblad.
- Ingenting sparas: tillägget för ingen historik över dina sökningar och skriver inga filer.

## 8. Konfiguration

Det finns ingen inställningspanel: tillägget har inga alternativ att konfigurera. Kortkommandot kan ändras i **NVDA-menyn → Inställningar → Inmatningskommandon → Academic Qualis**.

## 9. Felsökning

- **"Urklipp är tomt eller har ogiltigt format"** — urklipp innehåller ingen text eller så låser ett annat program det. Kopiera ISSN-numret igen och försök på nytt.
- **"Inget giltigt ISSN hittades i urklipp"** — kontrollera att den kopierade texten innehåller ett ISSN; kontrollsiffran måste stämma (den sista siffran, som kan vara `X`). Exempel på ett giltigt ISSN: `0004-2749`.
- **"ISSN ... hittades inte i Qualis-databasen"** — tidskriften är inte utvärderad i Qualis (eller så har dess ISSN ändrats). Kontrollera det ISSN som anges av tidskriften eller på CAPES/Plataforma Sucupira-sidan.
- **"Kunde inte läsa databasen"** — tilläggets datafil är skadad; installera om tillägget. Detaljer visas i NVDA-loggen (**NVDA-menyn → Verktyg → Visa logg**).
- **Tillägget säger ingenting** — kontrollera kommandot i **Inmatningskommandon** och att tillägget är aktiverat i **Tilläggsbutik → Installerade tillägg**.

## 10. Versionshistorik

### 1.0.0

- Första utgåvan.
- ISSN-baserad sökning i Qualis Capes med validering av kontrollsiffra enligt ISO 3297.
- Enkeltryck för den senaste nivån (med utvärderingsperiod), dubbeltryck för fullständig historikrapport.
- Inbyggd Qualis 2010-2024-databas (2021-2024 fullständig), med listan över utvärderingsområden per tidskrift.
- Gränssnitt och handbok översatta till 17 språk.

## 11. Integritet

Tillägget fungerar helt offline: det läser endast den urklippstext du har kopierat och den lokala databasen som följer med paketet. Det ansluter inte till internet, skickar inga data och skriver inga filer.

## 12. Licens

GPL v2 — samma licens som NVDA.

## 13. Erkännanden

- Författare: Melhym Quemel — <mpquemel@gmail.com>
- Data: CAPES / Plataforma Sucupira.
