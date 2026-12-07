# La pagina "Scegli il tuo look"

Si legge quando il cliente dice "scegli il look", "apri la pagina", "voglio cambiare suoni / musica", o non sa che
stile usare, e quando `scegli.py` stampa `LEGGI: regole/pagina.md`. Come si applicano le scelte nel piano di ogni
reel: `regole/scelte.md`. PY e STUDIO sono quelli di SKILL.md.

lancia `PY STUDIO/strumenti/scegli.py` in sottofondo e di' in una riga che si è aperta nel browser. La pagina gira in
un programma staccato da Claude: resta aperta anche se il cliente chiude la chat o l'app (si spegne da sola dopo 2 ore
di pagina chiusa). Se il cliente dice che la pagina "si è staccata" o che le anteprime non si vedono, rilancia lo
stesso comando: riusa la pagina accesa o ne apre una nuova.
Tre strade: stile pronto, replica un reel (l'utente ti manda il link in chat: lo studi con `regole/replica.md`, o con
l'abilità `crea-stile` se chiede l'intervista, e ne fai uno stile nuovo, che poi compare nella pagina), crea il tuo
(parte da uno stile e cambia suoni e musica).
Quando scrive `SCELTE SALVATE`, di' in una riga cosa ha scelto.

Pagina Stile (come si sceglie il look): modello, look del video, font dei titoli (grandezza, grassetto, corsivo,
maiuscolo, ombra), sottotitoli (stile, font del testo, font delle parole in evidenza, lettere, colori), chiusura e
durata, testo fisso in alto, note. Finiscono in scelte.json ("titoli", "sott", "testo_fisso", "fisso") e le applica
`strumenti/ritocchi.py` da solo, in qualsiasi stile: tu nel piano non scrivi niente. Il colore del brand non è nella
pagina: sta in `DATI/profilo.json` ("colore": "#RRGGBB"), fatto in chat all'inizio (`regole/brand.md`). Gli effetti hanno la loro
pagina (scheda Effetti): il cliente accende quelli che gli piacciono, dove metterli lo decidi tu.
La scheda **VSL** (`pagina/vsl.html`) è un reparto a sé: non salva niente, mostra «VSL 1» e «VSL 2» (si tocca
quella che piace) e fa copiare la frase «Montami la VSL in stile 1» o «… in stile 2», che porta a `regole/vsl.md`.
La pagina (telefono con anteprima e 8 passi) salva tutto in `DATI/scelte.json`.
Le 3 caselle "stili salvati" stanno in `DATI/stili-salvati.json`: le usa la pagina, non serve toccarle. I 20 sottotitoli a scelta stanno in
`strumenti/sottotitoli.py`; le loro anteprime le rifà `anteprima_sottotitoli.py` (solo se ne cambi o aggiungi uno).
Colore del girato: `strumenti/colore.py` (6 look, la pelle resta naturale). Quello scelto nella pagina lo applica
`costruisci.py` da solo; per un video solo scrivi "colore" nel piano. Se l'utente chiede "che colore ci sta?",
`PY STUDIO/strumenti/colore.py proposte NOME` e mostragli `controllo/look.jpg`.
