# Correzioni del cliente

Si legge quando la pagina di revisione stampa `CORREGGI` (con la riga `LEGGI: regole/correzioni.md`) o quando il
cliente chiede in chat di cambiare qualcosa in un video già fatto. PY e STUDIO sono quelli di SKILL.md.

Dalla pagina di revisione (riga `CORREGGI n note`): leggi `lavori/NOME/note.json`; ogni nota con "fatta": false ha
il testo, `t` (il secondo del video finito, quello che ha visto) e `t_piano` (lo stesso momento nei tempi del piano:
usa questo). Correggi tutte le note in una volta sola, fai la versione dopo, poi in note.json metti a ogni nota
"fatta": true e in "risposta" una riga su cosa hai fatto ("tolta la scritta", "foto degli oli cambiata"); se una
nota non si può fare, dillo nella risposta e in chat. Poi riapri la pagina sulla versione nuova (revisione.py NOME),
con le note fatte che si vedono spuntate. `APPROVATO vN`: il video è finito; se ha note, leggile comunque.
Una correzione per questo video si fa nel `piano.json` o nel `tagli.json` di questo video, poi si rifà dal passaggio
che è cambiato e si crea la versione dopo (v2, v3: le vecchie restano). Tagli cambiati dopo il piano:
`regole/taglio.md` spiega come spostare il piano da solo (`rimappa.py`).
Cambiati solo suoni o musica: `costruisci.py NOME` e poi `rendi.py NOME --solo-audio` (secondi, non minuti).
Rifai un video alla volta, quello chiesto, con un solo controllo rapido: l'utente non vuole aspettare né sprecare.
Una correzione entra nello stile o nelle regole SOLO se l'utente dice "sempre" o "d'ora in poi", e con il suo ok.
