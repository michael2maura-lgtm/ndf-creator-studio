# Copiare lo stile di un reel

Si legge quando il cliente dice "replica questo reel", "voglio uno stile come questo", "copia questo stile", o manda
il link o il file di un reel che gli piace. PY e STUDIO sono quelli di SKILL.md.

L'utente manda un link, un file o descrive un aspetto: quello è il brief. Non lo avvicini allo stile più simile che
c'è: ne rifai l'aspetto, movimenti compresi, sul video dell'utente. Si copiano l'ASPETTO e la STRUTTURA (tipo di
carattere, maiuscolo, colori, targhe, posizioni, ritmo dei sottotitoli, movimenti, ritmo dei tagli, tipo di grafiche,
carattere dei suoni). Mai le immagini, la musica, la voce, il logo, il nome o le parole di chi l'ha fatto, e mai dire
che il risultato è fatto con lui. Caratteri: quello gratuito più vicino; se lo studio non ce l'ha,
`PY STUDIO/strumenti/prendi_font.py "<nome>" --stile <stile>` lo scarica (solo licenze libere; se dice NON C'È usa il
più simile che c'è). Di' quale usi al posto dell'originale. Mai un font a pagamento.
1. **Prendi e studia ogni esempio.** `PY STUDIO/strumenti/prendi_esempio.py "<link o file>" [altri] --nome <nome>`,
   poi `PY STUDIO/strumenti/studia.py <nome>` per ognuno. Se dice SERVE LOGIN chiedi il permesso di usare l'accesso del
   browser (le parole sono nello strumento); solo con un sì rilancia con `--browser chrome`. GUARDA tutti i fogli,
   `tagli.jpg`, tutte le strisce di movimento e 2-3 fotogrammi grandi: i fogli dicono COSA c'è, le strisce COME si
   muove. I salti di suono sono le tue orecchie: controlla ogni salto sul fotogramma di quel secondo.
   Più esempi: un messaggio solo, "di ognuno ho visto questo (una riga): cosa prendi da quale?".
   Solo un'immagine (foto, screenshot, pin): prendi_esempio e studia la accettano (foto.png, dettagli.jpg, colori).
   Non dice ritmo, movimento e suono: una domanda, o scelte calme e lo dici.
2. **Crea lo stile e scrivilo.** `PY STUDIO/strumenti/stile_da_esempio.py <nome> --base <il modello più vicino: pulito, diviso-forte, colonne, confronto, domanda o lavagna>
   --esempio <nome>[,<altro>]`, poi compila `stile.md` (una riga per aspetto, niente "come nell'esempio") e cambia
   `stile.json` (colori, font, sottotitoli, transizione, mirino, finale, effetti).
3. **Rifallo sul video dell'utente**: le sue parole, le sue riprese, la sua durata. Si copia il ritmo, non i tempi.
   Monta con `"stile": "<nome>"` come sempre (passaggi 1-7).
4. **Confronta.** `PY STUDIO/strumenti/confronta.py <esempio> <lavoro> --a <secondi dell'esempio> --tuo <secondi
   del suo reel>`: a coppie, lo stesso tipo di momento (un titolo sotto un titolo), anche a metà di un'entrata dalle
   strisce. Esempio sopra, il suo reel sotto. Correggi quello che non torna, una volta.
   Poi dagli il foglio e una lista semplice: cosa è uguale, cosa non si è potuto rifare. Mai fingere.
5. **Sistemalo con lui e salvalo.** Le sue correzioni vanno nello stile. Quando gli piace: anteprima dello stile da
   quel reel (`anteprima.mp4` + `anteprima.jpg`), e di': "Salvato come Stile <nome>: lo trovi nella pagina; la
   prossima volta basta monta questo video." Stili salvati: `PY STUDIO/strumenti/stili.py elenco`; se dice "usa
   sempre questo", `stili.py usa "<nome>"`; per cambiargli nome, `stili.py rinomina "<nome>" "<nuovo>"`.
Limiti da dire chiari: la musica dell'esempio non si prende (c'è quella dello stile); niente effetti 3D o
rallentamenti dentro il video se lo studio non li ha.

Un'anteprima di uno stile è `anteprima.mp4` (il video intero, 540 px di larghezza, con l'audio) più la sua copertina
`anteprima.jpg` (un fotogramma con la faccia ferma e una scritta, mai una mano davanti) nella sua cartella: falla
quando crei uno stile nuovo, dal primo video approvato.
