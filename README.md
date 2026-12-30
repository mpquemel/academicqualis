# Academic Qualis — NVDA Add-on

**Version 1.0.0** · Author: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com)

An NVDA add-on that checks, in one keystroke, the **Qualis CAPES** stratum of a scientific journal from its **ISSN** in the clipboard.

## What it does

- **Single tap (NVDA+Shift+Q)** — announces the most recent stratum and evaluation period, e.g. `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`.
- **Double tap** — opens an accessible HTML history report with every evaluation period and all evaluation areas of the journal.
- **ISSN check-digit validation** (ISO 3297): only real ISSNs are queried; CEPs, dates and numbers are ignored.
- **Fully offline**: the database is embedded in the add-on; no network access, nothing sent anywhere.
- **17 languages** for the interface and the documentation.

## Installation

1. Download `academicqualis-1.0.0.nvda-addon` from the [Releases](../../releases) page.
2. Open the file, or use **NVDA menu → Tools → Add-on Store → Install from external source**.
3. Restart NVDA when asked.
4. Copy an ISSN and press **NVDA+Shift+Q**.

## Documentation

The full user manual is in `doc/en/readme.md` (and `readme.html` at the root), with translations in `doc/<lang>/` for: ar, de, en, es, fr, it, ja, ko, nl, pl, pt_BR, pt_PT, ru, sv, tr, zh_CN, zh_TW.

## License

GPL v2 — same license as NVDA. See [LICENSE](LICENSE).

## Author

Melhym Quemel — mpquemel@gmail.com
