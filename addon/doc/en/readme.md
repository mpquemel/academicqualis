# Academic Qualis — User Manual

**Version 1.0.0** · Author: **Melhym Quemel** — <mpquemel@gmail.com> · [Project page](https://github.com/mpquemel/academicqualis)

## 1. Description

**Academic Qualis** (`academicqualis`) is an NVDA add-on that checks, in one keystroke, the **Qualis CAPES** stratum of a scientific journal from its **ISSN** copied to the clipboard.

With a single shortcut you can:

- Hear the most recent stratum of the journal and the evaluation period (for example, `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`).
- Open a history report with every evaluation period found in the database and all evaluation areas of the journal.
- Work completely **offline**: the database is built into the add-on; no network access is made and nothing is sent anywhere.

The add-on is aimed at researchers, students, editors and reviewers who need to know the Qualis stratum while reading an article, writing a paper or comparing candidate journals.

## 2. Requirements

- **NVDA 2026.1 or later** (Python 3.13, 64-bit).
- **Windows 10 or later**.
- **No internet connection required** — the base is local and read-only.

## 3. Installation

1. Download the `academicqualis-1.0.0.nvda-addon` package.
2. Open the file directly, or go to **NVDA menu → Tools → Add-on Store → Install from external source** and select the downloaded file.
3. Confirm the installation prompt and restart NVDA when asked.
4. Press **NVDA+Shift+Q** to check an ISSN.

To remove it later: **NVDA menu → Tools → Add-on Store → Installed add-ons → Academic Qualis → Remove**.

## 4. Commands and Keyboard Shortcuts

| Shortcut | Category | Action |
|---|---|---|
| **NVDA+Shift+Q** | Academic Qualis | Checks the ISSN in the clipboard. **Single tap:** announces the most recent stratum and period. **Double tap:** opens the Qualis Capes history report. **Third tap or more:** ignored (no extra window). |

You can customize this gesture at any time in **NVDA menu → Preferences → Input Gestures → Academic Qualis**.

> **Tip.** The script is marked as "speak on demand": in NVDA's speech mode *on demand* (speech on request), pressing **NVDA+Shift+Q** still speaks the result, because the command is an explicit request from the user.

## 5. How the ISSN is read

1. Copy text that contains an ISSN — it does not need to be only the ISSN. For example, you can select the whole sentence `Published in Revista X, ISSN 0004-2749, vol. 13` and press **Ctrl+C**.
2. Press **NVDA+Shift+Q**.
3. The add-on extracts the first **valid** ISSN from the text: it accepts the formats `1234-5678` (with hyphen) and `12345678` (without hyphen), case-insensitive for the check digit `X`.
4. The ISSN is validated with its **check digit** (ISO 3297). Numbers that are not a real ISSN — a CEP, a date like `20260708`, a phone number — are ignored and the search continues along the text.
5. Only after validation the journal is looked up in the built-in database.

> **Note.** If several ISSNs appear in the copied text, the first valid one is used. For a different one, copy just that ISSN or adjust the selection.

## 6. Step-by-step usage

### 6.1 Single tap — quick stratum

1. Copy an ISSN, for example `0004-2749`.
2. Press **NVDA+Shift+Q** once.
3. NVDA announces: `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia (Impresso)`.

The announcement always includes the evaluation period, so a journal whose last evaluation is older than the current quadrennium is not confused with a current one.

### 6.2 Double tap — full history report

1. With the same ISSN still in the clipboard, press **NVDA+Shift+Q** again (quickly).
2. NVDA opens the **Qualis Capes history** report in HTML browse mode, with:

- the **journal title**;
- the **ISSN**;
- the **evaluation areas** — when the journal has more than one area, all of them are listed (up to 50; e.g. *Arquivos Brasileiros de Oftalmologia* appears in 20 areas);
- the **evaluation history**, one line per period found: `2010-2012: B1`, `2021-2024: A4`.

3. Navigate the report with the usual NVDA browse mode keys: **H** for headings, **K** for links, arrows to read line by line. The report has a **Close** button and a **Copy** button (to copy the text to the clipboard).
4. Press **Enter** on the Close button (or **Escape**) to return.

### 6.3 What the periods mean

The built-in database covers four evaluation periods:

| Period | Coverage |
|---|---|
| 2010-2012 | Partial (only part of the journals appear) |
| 2013-2016 | Partial |
| 2017-2020 | Partial |
| 2021-2024 | Complete evaluation (all journals) |

When the journal has no evaluation in the most recent period, the single tap still shows the last period found, clearly dated — for example `Qualis B4 (2010-2012), ...`.

> **Tip.** To compare two journals, copy the first ISSN, press **NVDA+Shift+Q**, then copy the second ISSN and press again. If the second press is too fast after the first, the add-on understands it as a double tap and opens the report of the first journal; copy the new ISSN (Ctrl+C) between the two presses — that resets the sequence.

### 6.4 Reading the result in other situations

| What happens | What you hear |
|---|---|
| Clipboard has no text or cannot be read | `Clipboard empty or invalid format.` |
| Text has no ISSN with a valid check digit | `No valid ISSN found in the clipboard.` |
| Valid ISSN but not in the database | `ISSN 0000-0000 not found in the Qualis database.` |
| Journal found | `Qualis <stratum> (<period>), <title>` |
| Database index cannot be read | `Failed to read the database.` (details in the NVDA log) |

## 7. Tips for blind and low-vision users

- The result is announced through NVDA's speech, so it works with any synthesizer and at any speech rate.
- The double-tap report is a native NVDA browseable HTML window: it respects your NVDA settings (punctuation level, browse mode, reading of links).
- On the report, the **Copy** button copies the whole text so you can paste it into an e-mail, a report or a spreadsheet.
- Nothing is stored: the add-on does not keep a history of your queries and does not write any file.

## 8. Configuration

There is no settings panel: the add-on has no options to configure. The shortcut can be changed in **NVDA menu → Preferences → Input Gestures → Academic Qualis**.

## 9. Troubleshooting

- **"Clipboard empty or invalid format"** — the clipboard has no text or another application is holding it. Copy the ISSN again and repeat.
- **"No valid ISSN found in the clipboard"** — check that the copied text has an ISSN; the check digit must be correct (the last digit, which may be `X`). Example of a valid ISSN: `0004-2749`.
- **"ISSN ... not found in the Qualis database"** — the journal is not evaluated in Qualis (or its ISSN changed). Check the ISSN printed by the journal or in the CAPES/Plataforma Sucupira page.
- **"Failed to read the database"** — the add-on's data file is damaged; reinstall the add-on. Details appear in the NVDA log (**NVDA menu → Tools → View log**).
- **The add-on says nothing** — confirm the gesture in **Input Gestures** and that the add-on is enabled in **Add-on Store → Installed add-ons**.

## 10. Version History

### 1.0.0

- Initial release.
- ISSN-based Qualis Capes query, with ISO 3297 check-digit validation.
- Single tap for the most recent stratum (with evaluation period), double tap for the full history report.
- Built-in Qualis 2010-2024 database (2021-2024 complete), with the list of evaluation areas per journal.
- Interface and manual translated into 17 languages.

## 11. Privacy

The add-on works entirely offline: it reads only the clipboard text you copied and the local database shipped with the package. It does not connect to the internet, does not send data and does not write files.

## 12. License

GPL v2 — same license as NVDA.

## 13. Credits

- Author: Melhym Quemel — <mpquemel@gmail.com>
- Data: CAPES / Plataforma Sucupira.
