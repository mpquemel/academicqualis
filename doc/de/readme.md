# Academic Qualis — Benutzerhandbuch

**Version 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Projektseite](https://github.com/mpquemel/academicqualis)

## 1. Beschreibung

**Academic Qualis** (`academicqualis`) ist ein NVDA-Add-on, das mit einem einzigen Tastenkürzel die **Qualis CAPES**-Einstufung einer wissenschaftlichen Fachzeitschrift anhand ihrer in die Zwischenablage kopierten **ISSN** abfragt.

Mit einem einzigen Tastenkürzel können Sie:

- Die aktuellste Einstufung der Zeitschrift und den Bewertungszeitraum anhören (zum Beispiel `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`).
- Einen Verlaufsbericht mit allen in der Datenbank gefundenen Bewertungszeiträumen und allen Bewertungsbereichen der Zeitschrift öffnen.
- Vollständig **offline** arbeiten: Die Datenbank ist fest im Add-on integriert; es findet kein Netzwerkzugriff statt und es werden keinerlei Daten versendet.

Das Add-on richtet sich an Forschende, Studierende, Herausgeber und Gutachter, die beim Lesen eines Artikels, beim Schreiben einer Arbeit oder beim Vergleichen infrage kommender Fachzeitschriften die Qualis-Einstufung kennen müssen.

## 2. Voraussetzungen

- **NVDA 2026.1 oder neuer** (Python 3.13, 64-bit).
- **Windows 10 oder neuer**.
- **Keine Internetverbindung erforderlich** — die Datenbank ist lokal und schreibgeschützt.

## 3. Installation

1. Laden Sie das Paket `academicqualis-1.0.0.nvda-addon` herunter.
2. Öffnen Sie die Datei direkt oder gehen Sie zu **NVDA-Menü → Extras → Add-on-Store → Aus externer Quelle installieren** und wählen Sie die heruntergeladene Datei aus.
3. Bestätigen Sie die Installationsabfrage und starten Sie NVDA neu, wenn Sie dazu aufgefordert werden.
4. Drücken Sie **NVDA+Shift+Q**, um eine ISSN zu prüfen.

Um das Add-on später zu entfernen: **NVDA-Menü → Extras → Add-on-Store → Installierte Add-ons → Academic Qualis → Entfernen**.

## 4. Befehle und Tastenkürzel

| Tastenkürzel | Kategorie | Aktion |
|---|---|---|
| **NVDA+Shift+Q** | Academic Qualis | Prüft die ISSN in der Zwischenablage. **Einmaliges Drücken:** sagt die aktuellste Einstufung und den Zeitraum an. **Zweimaliges Drücken:** öffnet den Qualis Capes-Verlaufsbericht. **Drittes Drücken oder mehr:** wird ignoriert (kein zusätzliches Fenster). |

Sie können diesen Befehl jederzeit unter **NVDA-Menü → Einstellungen → Eingaben → Academic Qualis** anpassen.

> **Tipp.** Das Skript ist als „auf Anfrage sprechen“ markiert: Im NVDA-Sprachmodus *auf Anfrage* (Sprachausgabe nur auf Anforderung) wird das Ergebnis beim Drücken von **NVDA+Shift+Q** dennoch angesagt, da der Befehl eine ausdrückliche Anforderung des Benutzers ist.

## 5. Wie die ISSN gelesen wird

1. Kopieren Sie einen Text, der eine ISSN enthält — es muss nicht ausschließlich die ISSN sein. Sie können zum Beispiel den ganzen Satz `Veröffentlicht in Revista X, ISSN 0004-2749, Bd. 13` markieren und **Ctrl+C** drücken.
2. Drücken Sie **NVDA+Shift+Q**.
3. Das Add-on extrahiert die erste **gültige** ISSN aus dem Text: Es akzeptiert die Formate `1234-5678` (mit Bindestrich) und `12345678` (ohne Bindestrich) und unterscheidet bei der Prüfziffer `X` nicht zwischen Groß- und Kleinschreibung.
4. Die ISSN wird anhand ihrer **Prüfziffer** (ISO 3297) validiert. Zahlen, die keine echte ISSN sind — eine Postleitzahl, ein Datum wie `20260708`, eine Telefonnummer — werden ignoriert, und die Suche wird im Text fortgesetzt.
5. Erst nach erfolgreicher Validierung wird die Zeitschrift in der integrierten Datenbank nachgeschlagen.

> **Hinweis.** Wenn im kopierten Text mehrere ISSNs vorkommen, wird die erste gültige verwendet. Für eine andere kopieren Sie nur die gewünschte ISSN oder passen Sie die Auswahl an.

## 6. Schritt-für-Schritt-Anleitung

### 6.1 Einmaliges Drücken — schnelle Einstufung

1. Kopieren Sie eine ISSN, zum Beispiel `0004-2749`.
2. Drücken Sie einmal **NVDA+Shift+Q**.
3. NVDA sagt an: `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia (Impresso)`.

Die Ansage enthält immer den Bewertungszeitraum, damit eine Zeitschrift, deren letzte Bewertung älter als der aktuelle Vierjahreszeitraum ist, nicht mit einer aktuell bewerteten verwechselt wird.

### 6.2 Zweimaliges Drücken — vollständiger Verlaufsbericht

1. Während dieselbe ISSN noch in der Zwischenablage liegt, drücken Sie erneut (schnell) **NVDA+Shift+Q**.
2. NVDA öffnet den Bericht **Qualis Capes-Verlauf** im HTML-Lesemodus mit:

- dem **Titel der Zeitschrift**;
- der **ISSN**;
- den **Bewertungsbereichen** — wenn die Zeitschrift mehr als einen Bereich hat, werden alle aufgeführt (bis zu 50; z. B. erscheint *Arquivos Brasileiros de Oftalmologia* in 20 Bereichen);
- dem **Bewertungsverlauf**, eine Zeile pro gefundenem Zeitraum: `2010-2012: B1`, `2021-2024: A4`.

3. Navigieren Sie im Bericht mit den üblichen NVDA-Tasten im Lesemodus: **H** für Überschriften, **K** für Links, Pfeiltasten zum zeilenweisen Lesen. Der Bericht verfügt über eine Schaltfläche **Schließen** und eine Schaltfläche **Kopieren** (um den Text in die Zwischenablage zu kopieren).
4. Drücken Sie **Enter** auf der Schaltfläche Schließen (oder **Escape**), um zurückzukehren.

### 6.3 Bedeutung der Zeiträume

Die integrierte Datenbank deckt vier Bewertungszeiträume ab:

| Zeitraum | Abdeckung |
|---|---|
| 2010-2012 | Teilweise (nur ein Teil der Zeitschriften ist enthalten) |
| 2013-2016 | Teilweise |
| 2017-2020 | Teilweise |
| 2021-2024 | Vollständige Bewertung (alle Zeitschriften) |

Wenn eine Zeitschrift im aktuellsten Zeitraum nicht bewertet wurde, zeigt das einmalige Drücken dennoch den letzten gefundenen Zeitraum klar datiert an — zum Beispiel `Qualis B4 (2010-2012), ...`.

> **Tipp.** Um zwei Zeitschriften zu vergleichen, kopieren Sie die erste ISSN, drücken Sie **NVDA+Shift+Q**, kopieren Sie dann die zweite ISSN und drücken Sie erneut. Erfolgt das zweite Drücken zu schnell nach dem ersten, wertet das Add-on dies als zweimaliges Drücken und öffnet den Bericht der ersten Zeitschrift; kopieren Sie die neue ISSN (Ctrl+C) zwischen beiden Tastendrücken — dadurch wird die Sequenz zurückgesetzt.

### 6.4 Lesen des Ergebnisses in anderen Situationen

| Was passiert | Was Sie hören |
|---|---|
| Zwischenablage enthält keinen Text oder kann nicht gelesen werden | `Zwischenablage leer oder ungültiges Format.` |
| Text enthält keine ISSN mit gültiger Prüfziffer | `Keine gültige ISSN in der Zwischenablage gefunden.` |
| Gültige ISSN, aber nicht in der Datenbank vorhanden | `ISSN 0000-0000 nicht in der Qualis-Datenbank gefunden.` |
| Zeitschrift gefunden | `Qualis <Einstufung> (<Zeitraum>), <Titel>` |
| Datenbankindex kann nicht gelesen werden | `Fehler beim Lesen der Datenbank.` (Details im NVDA-Protokoll) |

## 7. Tipps für blinde und sehbehinderte Benutzer

- Das Ergebnis wird über die NVDA-Sprachausgabe angesagt und funktioniert daher mit jeder Sprachausgabe und in jeder Sprechgeschwindigkeit.
- Der Bericht beim zweimaligen Drücken ist ein natives, navigierbares HTML-Fenster von NVDA: Er berücksichtigt Ihre NVDA-Einstellungen (Satzzeichenstufe, Lesemodus, Vorlesen von Links).
- Im Bericht kopiert die Schaltfläche **Kopieren** den gesamten Text, sodass Sie ihn in eine E-Mail, einen Bericht oder eine Tabelle einfügen können.
- Es wird nichts gespeichert: Das Add-on führt keinen Verlauf Ihrer Abfragen und schreibt keine Dateien.

## 8. Konfiguration

Es gibt kein Einstellungsfenster: Das Add-on hat keine konfigurierbaren Optionen. Das Tastenkürzel kann unter **NVDA-Menü → Einstellungen → Eingaben → Academic Qualis** geändert werden.

## 9. Fehlerbehebung

- **„Zwischenablage leer oder ungültiges Format“** — Die Zwischenablage enthält keinen Text oder eine andere Anwendung blockiert sie. Kopieren Sie die ISSN erneut und wiederholen Sie den Vorgang.
- **„Keine gültige ISSN in der Zwischenablage gefunden“** — Prüfen Sie, ob der kopierte Text eine ISSN enthält; die Prüfziffer muss korrekt sein (die letzte Stelle, die auch `X` sein kann). Beispiel einer gültigen ISSN: `0004-2749`.
- **„ISSN ... nicht in der Qualis-Datenbank gefunden“** — Die Zeitschrift wird im Qualis nicht bewertet (oder ihre ISSN hat sich geändert). Prüfen Sie die von der Zeitschrift abgedruckte ISSN oder sehen Sie auf der Seite von CAPES/Plataforma Sucupira nach.
- **„Fehler beim Lesen der Datenbank“** — Die Datendatei des Add-ons ist beschädigt; installieren Sie das Add-on neu. Details erscheinen im NVDA-Protokoll (**NVDA-Menü → Extras → Protokoll anzeigen**).
- **Das Add-on sagt nichts an** — Überprüfen Sie den Befehl unter **Eingaben** und stellen Sie sicher, dass das Add-on unter **Add-on-Store → Installierte Add-ons** aktiviert ist.

## 10. Versionsverlauf

### 1.0.0

- Erstveröffentlichung.
- ISSN-basierte Qualis Capes-Abfrage mit Prüfziffernvalidierung nach ISO 3297.
- Einmaliges Drücken für die aktuellste Einstufung (mit Bewertungszeitraum), zweimaliges Drücken für den vollständigen Verlaufsbericht.
- Integrierte Qualis-Datenbank 2010-2024 (2021-2024 vollständig) mit der Liste der Bewertungsbereiche je Zeitschrift.
- Benutzeroberfläche und Handbuch in 17 Sprachen übersetzt.

## 11. Datenschutz

Das Add-on arbeitet vollständig offline: Es liest lediglich den von Ihnen kopierten Text aus der Zwischenablage und die lokale Datenbank, die mit dem Paket ausgeliefert wird. Es stellt keine Internetverbindung her, sendet keine Daten und schreibt keine Dateien.

## 12. Lizenz

GPL v2 — dieselbe Lizenz wie NVDA.

## 13. Urheber und Quellen

- Autor: Melhym Quemel — <mpquemel@gmail.com>
- Daten: CAPES / Plataforma Sucupira.
