# Academic Qualis — Gebruikershandleiding

**Versie 1.0.0** · Auteur: **Melhym Quemel** — <mpquemel@gmail.com> · [Projectpagina](https://github.com/mpquemel/academicqualis)

## 1. Beschrijving

**Academic Qualis** (`academicqualis`) is een NVDA-add-on die met één sneltoets het **Qualis CAPES**-stratum van een wetenschappelijk tijdschrift opzoekt op basis van het **ISSN** dat naar het klembord is gekopieerd.

Met één enkele sneltoets kunt u:

- Het meest recente stratum van het tijdschrift en de beoordelingsperiode horen (bijvoorbeeld `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`).
- Een geschiedenisrapport openen met alle beoordelingsperioden die in de database zijn gevonden en alle beoordelingsgebieden van het tijdschrift.
- Volledig **offline** werken: de database is ingebouwd in de add-on; er wordt geen netwerkverbinding gemaakt en er wordt niets verzonden.

De add-on is bedoeld voor onderzoekers, studenten, redacteuren en referenten die het Qualis-stratum moeten weten tijdens het lezen van een artikel, het schrijven van een publicatie of het vergelijken van mogelijke tijdschriften.

## 2. Vereisten

- **NVDA 2026.1 of nieuwer** (Python 3.13, 64-bit).
- **Windows 10 of nieuwer**.
- **Geen internetverbinding vereist** — de database is lokaal en alleen-lezen.

## 3. Installatie

1. Download het pakket `academicqualis-1.0.0.nvda-addon`.
2. Open het bestand rechtstreeks, of ga naar **NVDA-menu → Extra → Add-on store → Installeren vanuit externe bron** en selecteer het gedownloade bestand.
3. Bevestig de installatievraag en herstart NVDA wanneer daarom wordt gevraagd.
4. Druk op **NVDA+Shift+Q** om een ISSN te controleren.

Om de add-on later te verwijderen: **NVDA-menu → Extra → Add-on store → Geïnstalleerde add-ons → Academic Qualis → Verwijderen**.

## 4. Opdrachten en sneltoetsen

| Sneltoets | Categorie | Actie |
|---|---|---|
| **NVDA+Shift+Q** | Academic Qualis | Controleert het ISSN op het klembord. **Eenmaal drukken:** spreekt het meest recente stratum en de periode uit. **Tweemaal drukken:** opent het Qualis Capes-geschiedenisrapport. **Derde keer drukken of vaker:** genegeerd (geen extra venster). |

U kunt deze invoerhandeling op elk moment aanpassen via **NVDA-menu → Voorkeuren → Invoerhandelingen → Academic Qualis**.

> **Tip.** Het script is gemarkeerd als "spreken op aanvraag": in de NVDA-spraakmodus *op aanvraag* (spraak alleen op verzoek) spreekt het indrukken van **NVDA+Shift+Q** toch het resultaat uit, omdat de opdracht een expliciet verzoek van de gebruiker is.

## 5. Hoe het ISSN wordt gelezen

1. Kopieer tekst die een ISSN bevat — het hoeft niet alleen het ISSN te zijn. U kunt bijvoorbeeld de hele zin `Gepubliceerd in Revista X, ISSN 0004-2749, jrg. 13` selecteren en op **Ctrl+C** drukken.
2. Druk op **NVDA+Shift+Q**.
3. De add-on haalt het eerste **geldige** ISSN uit de tekst: de indelingen `1234-5678` (met koppelteken) en `12345678` (zonder koppelteken) worden geaccepteerd, niet hoofdlettergevoelig voor het controlecijfer `X`.
4. Het ISSN wordt gevalideerd met het **controlecijfer** (ISO 3297). Getallen die geen echt ISSN zijn — een postcode, een datum zoals `20260708`, een telefoonnummer — worden genegeerd en het zoeken gaat verder in de tekst.
5. Pas na validatie wordt het tijdschrift opgezocht in de ingebouwde database.

> **Opmerking.** Als er meerdere ISSN's in de gekopieerde tekst staan, wordt het eerste geldige gebruikt. Voor een ander ISSN kopieert u alleen dat ISSN of past u de selectie aan.

## 6. Stapsgewijs gebruik

### 6.1 Eenmaal drukken — snel stratum

1. Kopieer een ISSN, bijvoorbeeld `0004-2749`.
2. Druk eenmaal op **NVDA+Shift+Q**.
3. NVDA spreekt uit: `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia (Impresso)`.

De melding bevat altijd de beoordelingsperiode, zodat een tijdschrift waarvan de laatste beoordeling ouder is dan de huidige vierjarige periode niet wordt verward met een actueel beoordeeld tijdschrift.

### 6.2 Tweemaal drukken — volledig geschiedenisrapport

1. Terwijl hetzelfde ISSN nog op het klembord staat, drukt u opnieuw (snel) op **NVDA+Shift+Q**.
2. NVDA opent het rapport **Qualis Capes-geschiedenis** in HTML-bladermodus, met:

- de **titel van het tijdschrift**;
- het **ISSN**;
- de **beoordelingsgebieden** — wanneer het tijdschrift meer dan één gebied heeft, worden ze allemaal vermeld (tot 50; bijv. *Arquivos Brasileiros de Oftalmologia* komt voor in 20 gebieden);
- de **beoordelingsgeschiedenis**, één regel per gevonden periode: `2010-2012: B1`, `2021-2024: A4`.

3. Navigeer door het rapport met de gebruikelijke toetsen van de NVDA-bladermodus: **H** voor koppen, **K** voor koppelingen, pijltjestoetsen om regel voor regel te lezen. Het rapport heeft een knop **Sluiten** en een knop **Kopiëren** (om de tekst naar het klembord te kopiëren).
4. Druk op **Enter** op de knop Sluiten (of op **Escape**) om terug te keren.

### 6.3 Wat de perioden betekenen

De ingebouwde database omvat vier beoordelingsperioden:

| Periode | Dekking |
|---|---|
| 2010-2012 | Gedeeltelijk (slechts een deel van de tijdschriften is opgenomen) |
| 2013-2016 | Gedeeltelijk |
| 2017-2020 | Gedeeltelijk |
| 2021-2024 | Volledige beoordeling (alle tijdschriften) |

Wanneer het tijdschrift geen beoordeling heeft in de meest recente periode, toont eenmaal drukken toch de laatst gevonden periode, duidelijk gedateerd — bijvoorbeeld `Qualis B4 (2010-2012), ...`.

> **Tip.** Om twee tijdschriften te vergelijken kopieert u het eerste ISSN, drukt u op **NVDA+Shift+Q**, kopieert u daarna het tweede ISSN en drukt u opnieuw. Als u de tweede keer te snel na de eerste keer drukt, vat de add-on dit op als tweemaal drukken en opent het rapport van het eerste tijdschrift; kopieer het nieuwe ISSN (Ctrl+C) tussen beide keren drukken — dat reset de reeks.

### 6.4 Het resultaat lezen in andere situaties

| Wat er gebeurt | Wat u hoort |
|---|---|
| Klembord bevat geen tekst of kan niet worden gelezen | `Klembord leeg of ongeldige indeling.` |
| Tekst bevat geen ISSN met een geldig controlecijfer | `Geen geldig ISSN gevonden op het klembord.` |
| Geldig ISSN, maar niet aanwezig in de database | `ISSN 0000-0000 niet gevonden in de Qualis-database.` |
| Tijdschrift gevonden | `Qualis <stratum> (<periode>), <titel>` |
| Database-index kan niet worden gelezen | `Kan de database niet lezen.` (details in het NVDA-logboek) |

## 7. Tips voor blinde en slechtziende gebruikers

- Het resultaat wordt uitgesproken via de spraakuitvoer van NVDA, en werkt dus met elke synthesizer en op elke spraaksnelheid.
- Het rapport bij tweemaal drukken is een systeemeigen, bladerbaar HTML-venster van NVDA: het respecteert uw NVDA-instellingen (leestekenniveau, bladermodus, voorlezen van koppelingen).
- In het rapport kopieert de knop **Kopiëren** de volledige tekst, zodat u deze in een e-mail, een rapport of een spreadsheet kunt plakken.
- Er wordt niets opgeslagen: de add-on houdt geen geschiedenis van uw opzoekopdrachten bij en schrijft geen enkel bestand weg.

## 8. Configuratie

Er is geen instellingenpaneel: de add-on heeft geen opties om te configureren. De sneltoets kan worden gewijzigd via **NVDA-menu → Voorkeuren → Invoerhandelingen → Academic Qualis**.

## 9. Probleemoplossing

- **"Klembord leeg of ongeldige indeling"** — het klembord bevat geen tekst of een andere toepassing houdt het bezet. Kopieer het ISSN opnieuw en probeer het nog eens.
- **"Geen geldig ISSN gevonden op het klembord"** — controleer of de gekopieerde tekst een ISSN bevat; het controlecijfer moet juist zijn (het laatste cijfer, dat ook `X` kan zijn). Voorbeeld van een geldig ISSN: `0004-2749`.
- **"ISSN ... niet gevonden in de Qualis-database"** — het tijdschrift is niet beoordeeld in Qualis (of het ISSN is gewijzigd). Controleer het ISSN dat door het tijdschrift is afgedrukt of op de pagina van CAPES/Plataforma Sucupira.
- **"Kan de database niet lezen"** — het gegevensbestand van de add-on is beschadigd; installeer de add-on opnieuw. Details verschijnen in het NVDA-logboek (**NVDA-menu → Extra → Logboek bekijken**).
- **De add-on zegt niets** — controleer de invoerhandeling onder **Invoerhandelingen** en controleer of de add-on is ingeschakeld onder **Add-on store → Geïnstalleerde add-ons**.

## 10. Versiegeschiedenis

### 1.0.0

- Eerste uitgave.
- Qualis Capes-opzoekfunctie op basis van ISSN, met controlecijfervalidatie volgens ISO 3297.
- Eenmaal drukken voor het meest recente stratum (met beoordelingsperiode), tweemaal drukken voor het volledige geschiedenisrapport.
- Ingebouwde Qualis 2010-2024-database (2021-2024 volledig), met de lijst van beoordelingsgebieden per tijdschrift.
- Interface en handleiding vertaald in 17 talen.

## 11. Privacy

De add-on werkt volledig offline: deze leest alleen de klembordtekst die u hebt gekopieerd en de lokale database die met het pakket wordt meegeleverd. De add-on maakt geen verbinding met het internet, verzendt geen gegevens en schrijft geen bestanden weg.

## 12. Licentie

GPL v2 — dezelfde licentie als NVDA.

## 13. Credits

- Auteur: Melhym Quemel — <mpquemel@gmail.com>
- Gegevens: CAPES / Plataforma Sucupira.
