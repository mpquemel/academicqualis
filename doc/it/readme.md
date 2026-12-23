# Academic Qualis — Manuale d'uso

**Versione 1.0.0** · Autore: **Melhym Quemel** — <mpquemel@gmail.com> · [Pagina del progetto](https://github.com/mpquemel/academicqualis)

## 1. Descrizione

**Academic Qualis** (`academicqualis`) è un componente aggiuntivo per NVDA che verifica, con una sola combinazione di tasti, lo strato **Qualis CAPES** di una rivista scientifica a partire dal suo **ISSN** copiato negli appunti.

Con un'unica scorciatoia puoi:

- Ascoltare lo strato più recente della rivista e il periodo di valutazione (ad esempio, `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`).
- Aprire un report storico con tutti i periodi di valutazione presenti nel database e tutte le aree di valutazione della rivista.
- Lavorare completamente **offline**: il database è integrato nel componente aggiuntivo; non viene effettuato alcun accesso alla rete e nessun dato viene inviato.

Il componente aggiuntivo è pensato per ricercatori, studenti, redattori e revisori che hanno bisogno di conoscere lo strato Qualis mentre leggono un articolo, scrivono un testo scientifico o confrontano riviste candidate.

## 2. Requisiti

- **NVDA 2026.1 o successivo** (Python 3.13, 64-bit).
- **Windows 10 o successivo**.
- **Nessuna connessione a internet richiesta** — il database è locale e di sola lettura.

## 3. Installazione

1. Scarica il pacchetto `academicqualis-1.0.0.nvda-addon`.
2. Apri direttamente il file, oppure vai su **Menu NVDA → Strumenti → Store dei componenti aggiuntivi → Installa da sorgente esterna** e seleziona il file scaricato.
3. Conferma la richiesta di installazione e riavvia NVDA quando richiesto.
4. Premi **NVDA+Shift+Q** per verificare un ISSN.

Per rimuoverlo in seguito: **Menu NVDA → Strumenti → Store dei componenti aggiuntivi → Componenti aggiuntivi installati → Academic Qualis → Rimuovi**.

## 4. Comandi e scorciatoie da tastiera

| Scorciatoia | Categoria | Azione |
|---|---|---|
| **NVDA+Shift+Q** | Academic Qualis | Verifica l'ISSN presente negli appunti. **Singola pressione:** annuncia lo strato e il periodo più recenti. **Doppia pressione:** apre il report storico Qualis Capes. **Terza pressione o successive:** ignorate (nessuna finestra aggiuntiva). |

Puoi personalizzare questo gesto in qualsiasi momento in **Menu NVDA → Preferenze → Gesti di immissione → Academic Qualis**.

> **Suggerimento.** Lo script è contrassegnato come "parla su richiesta": nella modalità vocale *su richiesta* di NVDA, premendo **NVDA+Shift+Q** il risultato viene comunque pronunciato, poiché il comando rappresenta una richiesta esplicita dell'utente.

## 5. Come viene letto l'ISSN

1. Copia un testo che contenga un ISSN — non è necessario copiare solo l'ISSN. Ad esempio, puoi selezionare l'intera frase `Pubblicato su Revista X, ISSN 0004-2749, vol. 13` e premere **Ctrl+C**.
2. Premi **NVDA+Shift+Q**.
3. Il componente aggiuntivo estrae dal testo il primo ISSN **valido**: accetta i formati `1234-5678` (con trattino) e `12345678` (senza trattino), senza distinzione tra maiuscole e minuscole per la cifra di controllo `X`.
4. L'ISSN viene convalidato tramite la sua **cifra di controllo** (ISO 3297). I numeri che non sono un vero ISSN — un codice postale, una data come `20260708`, un numero di telefono — vengono ignorati e la ricerca prosegue nel testo.
5. Solo dopo la convalida la rivista viene cercata nel database integrato.

> **Nota.** Se nel testo copiato compaiono più ISSN, viene utilizzato il primo valido. Per cercarne un altro, copia solo quell'ISSN o modifica la selezione.

## 6. Utilizzo passo dopo passo

### 6.1 Singola pressione — strato rapido

1. Copia un ISSN, ad esempio `0004-2749`.
2. Premi **NVDA+Shift+Q** una volta.
3. NVDA annuncia: `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia (Impresso)`.

L'annuncio include sempre il periodo di valutazione, così che una rivista la cui ultima valutazione è precedente al quadriennio attuale non venga confusa con una valutata di recente.

### 6.2 Doppia pressione — report storico completo

1. Con lo stesso ISSN ancora negli appunti, premi nuovamente **NVDA+Shift+Q** (rapidamente).
2. NVDA apre il report **Storico Qualis Capes** in modalità navigazione HTML, con:

- il **titolo della rivista**;
- l'**ISSN**;
- le **aree di valutazione** — quando la rivista appartiene a più di un'area, vengono elencate tutte (fino a 50; ad esempio *Arquivos Brasileiros de Oftalmologia* compare in 20 aree);
- lo **storico delle valutazioni**, una riga per ciascun periodo trovato: `2010-2012: B1`, `2021-2024: A4`.

3. Naviga nel report con i consueti tasti della modalità navigazione di NVDA: **H** per le intestazioni, **K** per i link, le frecce per leggere riga per riga. Il report dispone di un pulsante **Chiudi** e di un pulsante **Copia** (per copiare il testo negli appunti).
4. Premi **Enter** sul pulsante Chiudi (oppure **Escape**) per tornare indietro.

### 6.3 Significato dei periodi

Il database integrato copre quattro periodi di valutazione:

| Periodo | Copertura |
|---|---|
| 2010-2012 | Parziale (compare solo una parte delle riviste) |
| 2013-2016 | Parziale |
| 2017-2020 | Parziale |
| 2021-2024 | Valutazione completa (tutte le riviste) |

Quando la rivista non ha una valutazione nel periodo più recente, la singola pressione mostra comunque l'ultimo periodo trovato, chiaramente datato — ad esempio `Qualis B4 (2010-2012), ...`.

> **Suggerimento.** Per confrontare due riviste, copia il primo ISSN, premi **NVDA+Shift+Q**, poi copia il secondo ISSN e premi di nuovo. Se la seconda pressione avviene troppo rapidamente dopo la prima, il componente aggiuntivo la interpreta come una doppia pressione e apre il report della prima rivista; copia il nuovo ISSN (Ctrl+C) tra le due pressioni — questo azzera la sequenza.

### 6.4 Lettura del risultato in altre situazioni

| Cosa succede | Cosa ascolti |
|---|---|
| Gli appunti non contengono testo o non possono essere letti | `Appunti vuoti o formato non valido.` |
| Il testo non contiene alcun ISSN con cifra di controllo valida | `Nessun ISSN valido trovato negli appunti.` |
| ISSN valido ma non presente nel database | `ISSN 0000-0000 non trovato nel database Qualis.` |
| Rivista trovata | `Qualis <strato> (<periodo>), <titolo>` |
| Impossibile leggere l'indice del database | `Impossibile leggere il database.` (dettagli nel log di NVDA) |

## 7. Consigli per utenti ciechi e ipovedenti

- Il risultato viene annunciato tramite la sintesi vocale di NVDA, quindi funziona con qualsiasi sintetizzatore e a qualsiasi velocità di lettura.
- Il report della doppia pressione è una finestra HTML navigabile nativa di NVDA: rispetta le tue impostazioni di NVDA (livello di punteggiatura, modalità navigazione, lettura dei link).
- Nel report, il pulsante **Copia** copia l'intero testo in modo da poterlo incollare in un'e-mail, un documento o un foglio di calcolo.
- Nulla viene memorizzato: il componente aggiuntivo non conserva la cronologia delle tue ricerche e non scrive alcun file.

## 8. Configurazione

Non esiste un pannello delle impostazioni: il componente aggiuntivo non ha opzioni da configurare. La scorciatoia può essere modificata in **Menu NVDA → Preferenze → Gesti di immissione → Academic Qualis**.

## 9. Risoluzione dei problemi

- **"Appunti vuoti o formato non valido"** — gli appunti non contengono testo oppure un'altra applicazione li sta bloccando. Copia nuovamente l'ISSN e riprova.
- **"Nessun ISSN valido trovato negli appunti"** — verifica che il testo copiato contenga un ISSN; la cifra di controllo deve essere corretta (l'ultima cifra, che può essere `X`). Esempio di ISSN valido: `0004-2749`.
- **"ISSN ... non trovato nel database Qualis"** — la rivista non è valutata in Qualis (oppure il suo ISSN è cambiato). Controlla l'ISSN stampato dalla rivista o nella pagina CAPES/Plataforma Sucupira.
- **"Impossibile leggere il database"** — il file dei dati del componente aggiuntivo è danneggiato; reinstalla il componente aggiuntivo. I dettagli compaiono nel log di NVDA (**Menu NVDA → Strumenti → Visualizza log**).
- **Il componente aggiuntivo non annuncia nulla** — verifica il gesto in **Gesti di immissione** e controlla che il componente aggiuntivo sia abilitato in **Store dei componenti aggiuntivi → Componenti aggiuntivi installati**.

## 10. Cronologia delle versioni

### 1.0.0

- Versione iniziale.
- Ricerca Qualis Capes basata su ISSN, con convalida della cifra di controllo secondo ISO 3297.
- Singola pressione per lo strato più recente (con periodo di valutazione), doppia pressione per il report storico completo.
- Database Qualis 2010-2024 integrato (2021-2024 completo), con l'elenco delle aree di valutazione per ciascuna rivista.
- Interfaccia e manuale tradotti in 17 lingue.

## 11. Privacy

Il componente aggiuntivo funziona interamente offline: legge solo il testo copiato negli appunti e il database locale incluso nel pacchetto. Non si connette a internet, non invia dati e non scrive file.

## 12. Licenza

GPL v2 — stessa licenza di NVDA.

## 13. Crediti

- Autore: Melhym Quemel — <mpquemel@gmail.com>
- Dati: CAPES / Plataforma Sucupira.
