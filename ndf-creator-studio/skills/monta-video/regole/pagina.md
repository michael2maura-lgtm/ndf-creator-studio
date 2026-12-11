# La pagina "Scegli il tuo look"

Si legge quando il cliente dice "scegli il look", "apri la pagina", "voglio cambiare suoni / musica", o non sa che
stile usare, e quando `scegli.py` stampa `LEGGI: regole/pagina.md`. Come si applicano le scelte nel piano di ogni
reel: `regole/scelte.md`. PY e STUDIO sono quelli di SKILL.md.

lancia `PY STUDIO/strumenti/scegli.py` in sottofondo e di' in una riga che si è aperta nel browser. La pagina gira in
un programma staccato da Claude: resta aperta anche se il cliente chiude la chat o l'app (si spegne da sola dopo 2 ore
di pagina chiusa). Se il cliente dice che la pagina "si è staccata" o che le anteprime non si vedono, rilancia lo
stesso comando: riusa la pagina accesa o ne apre una nuova.
La pagina ha **due reparti** (Michael, 07/12/2026) e il cliente sceglie **una cosa sola**: scegliendo in un reparto,
quello scelto nell'altro si spegne. scelte.json "reparto" dice quale:
- **Stili pronti** ("pronti"): per ora Talking head. Lo sceglie e basta: lo studio crea le scene dal testo; il cliente
  sceglie solo chiusura, durata e musica.
- **Formati** (08/12/2026): la prima domanda è «Come vuoi il tuo video?». La prima carta è **Crea il tuo** (da vuoto: Talking head, "crea") e poi
  sceglie tutto: look, font, sottotitoli, effetti e quanta grafica, chiusura, testo fisso, note. Oppure **un formato**
  (Confronto, Colonne, Schermo diviso, Domanda e risposta: "reparto": "formati") con la sua forma fissa: cambia solo
  font, sottotitoli, chiusura, durata e musica; gli altri pezzi restano in pagina con il lucchetto e il perché.
  Oppure da uno stile suo (anche da un reel che gli piace: link in chat, lo studi con `regole/replica.md`, o con
  l'abilità `crea-stile` se chiede l'intervista). I passi sono sempre aperti; l'ultimo è «I tuoi preferiti».
Gli effetti della pagina Effetti e "quanta grafica" valgono solo con «Crea il tuo» (in Formati): con un formato o uno stile pronto
`comune.py` usa gli effetti dello stile. Senza "reparto" (scelte salvate prima del 07/12) valgono come prima.
Ai clienti i reparti si chiamano sempre così: Stili pronti, Formati (con dentro «Crea il tuo», da vuoto, come prima carta, poi i formati).
Quando scrive `SCELTE SALVATE`, di' in una riga cosa ha scelto.

In «Formati», con «Crea il tuo», ci sono: come vuoi il tuo video, look del video, font dei titoli (grandezza, grassetto, corsivo, maiuscolo,
ombra), sottotitoli (stile, font del testo, font delle parole in evidenza, lettere, colori), il gancio (una carta: scelte.json
"gancio", vedi `regole/gancio.md`), effetti e quanta grafica,
chiusura e durata, testo fisso in alto, note. Finiscono in scelte.json ("titoli", "sott", "testo_fisso", "fisso") e le
applica `strumenti/ritocchi.py` da solo, in qualsiasi stile: tu nel piano non scrivi niente. Il colore del brand non è nella
pagina: sta in `DATI/profilo.json` ("colore": "#RRGGBB"), fatto in chat all'inizio (`regole/brand.md`). Gli effetti hanno la loro
pagina (dal passo «Gli effetti» di «Crea il tuo»): il cliente accende quelli che gli piacciono, dove metterli lo decidi tu.
La scheda **VSL** (`pagina/vsl.html`) è un reparto a sé: non salva niente, mostra «VSL 1» e «VSL 2» (si tocca
quella che piace) e fa copiare la frase «Montami la VSL in stile 1» o «… in stile 2», che porta a `regole/vsl.md`.
La pagina (telefono con anteprima e i passi del reparto) salva in `DATI/scelte.json` solo il reparto scelto.
I 3 «preferiti» (ultimo passo di «Formati») stanno in `DATI/stili-salvati.json`: le usa la pagina, non serve toccarle. I 20 sottotitoli a scelta stanno in
`strumenti/sottotitoli.py`; le loro anteprime le rifà `anteprima_sottotitoli.py` (solo se ne cambi o aggiungi uno).
Colore del girato: `strumenti/colore.py` (6 look, la pelle resta naturale). Quello scelto nella pagina lo applica
`costruisci.py` da solo; per un video solo scrivi "colore" nel piano. Se l'utente chiede "che colore ci sta?",
`PY STUDIO/strumenti/colore.py proposte NOME` e mostragli `controllo/look.jpg`.
