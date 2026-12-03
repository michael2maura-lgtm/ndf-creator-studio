# Il brand (in chat, una volta sola)

Si legge quando il controllo stampa `LEGGI: regole/brand.md` (manca il colore in `DATI/profilo.json`: il brand non è
mai stato fatto; prima di montare si fa il brand, poi si monta) o quando il cliente dice "facciamo il mio brand",
"cambia i miei colori", "cambia il mio logo". L'intervista `crea-stile` si fa solo se il cliente la chiede.
PY, STUDIO e DATI sono quelli di SKILL.md.

Si fa in chat, mai con una pagina. Parte da solo la prima volta (manca il colore in `DATI/profilo.json`) o quando
l'utente dice "facciamo il mio brand", "cambia i miei colori", "cambia il mio logo". Strumento: `PY STUDIO/strumenti/brand.py`.
1. Una domanda sola: "Hai già il tuo brand? Allegalo qui, oppure mandami il logo e il link della tua landing o del tuo
   Instagram. Se non hai niente, ti faccio io qualche domanda." Quello che arriva vale tutto:
   - un brand già fatto (anche con Claude, un PDF, un file, delle immagini): lo leggi e prendi colori, font, tono, frasi;
   - il logo: `brand.py colori LOGO` dà i colori vivi più presenti;
   - la landing o il sito: leggi la pagina (testi, colori, font usati) e prendi tono, frasi sue e colori;
   - Instagram: dalla pagina pubblica nome, riga sotto il nome e foto profilo.
2. Chiedi SOLO quello che manca, una domanda per messaggio e al massimo tre: di solito il tono ("come parli ai tuoi
   clienti?") e le frasi che non vuoi dire mai. Mai chiedere codici di colore o nomi di font, né la parola da commentare
   (cambia a ogni video: vedi `chiusura` in `regole/scelte.md`).
3. Scegli tu: UN colore che accende titoli e parole importanti (quello più acceso del brand, non lo scuro); il font
   dei titoli e quello del testo tra quelli dello studio (`brand.py font`), il più simile a quelli del brand (un font
   che lo studio non ha: `prendi_font.py`, se no il più simile).
4. Scrivi `DATI/brand.md`, la scheda del brand in parole semplici: chi è e cosa fa, a chi parla, tono di voce, frasi
   sue da usare, frasi e parole mai, colori con il loro uso, font,
   cosa evitare nelle grafiche, da dove l'hai preso. Poi `brand.py salva` con un json (colore, nome, sotto,
   parole speciali, logo, foto, font_titoli, font_testo): scrive `DATI/profilo.json` e i font in `scelte.json`.
5. `brand.py prova` fa `DATI/brand-prova.jpg` (titolo, sottotitolo, scheda Segui e bottone con il suo brand): mostralo
   e chiedi "Ti piace così?". Se cambia qualcosa, lo correggi a parole e rifai la prova. Poi in una riga: "Fatto, da
   ora ogni video esce con il tuo brand."
Da lì in poi non si chiede più: il colore lo prende `comune.con_le_scelte` in ogni stile, le parole speciali entrano da
sole in `prepara.py` e `parole.py` (tu aggiungi con --nomi solo i nomi di QUEL video). Ogni volta che scrivi titoli, scritte o la chiusura di un reel, rileggi `DATI/brand.md`:
tono e parole del cliente, mai le frasi della lista "mai". I font scelti nella pagina Stile vincono su quelli del brand.
