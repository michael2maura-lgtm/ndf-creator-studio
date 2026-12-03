# Effetti, grafiche e scene: dove stanno e come si scrivono

Si legge prima di scrivere `piano.json` quando il reel ha grafiche o effetti (gli stili pronti li hanno tutti).
Quali effetti usare lo dicono le scelte del cliente (`regole/scelte.md`). PY e STUDIO sono quelli di SKILL.md.

## Il motore grafica (tutti gli stili pronti)
Gli stili pronti hanno tutti
`"motore": "grafica"`: motion graphics sopra la persona (titoli, targhette, parola gigante, cornice, telefono,
contatore). Formato in cima a `strumenti/grafica.py`, esempi di elementi in `esempi/grafica.json` ed
`esempi/impact-semplice.json`. Ogni grafica nasce da una frase detta in quel momento, con le parole dette.
Catalogo degli effetti in `strumenti/effetti.py`.

## Gli effetti in più
Effetti nuovi (barra, scontrino, carrello, sondaggio, voto, podio, top, freccia, postit, citazione): formato in cima
a `strumenti/effetti_nuovi.py`; parole sparse, pallini, copertina di rivista, schede con le barre, cartellini
legati, parole giganti dietro, nomi colpiti, B-roll a tutto schermo (sparse, pallini, rivista, schede, cartellini, scritte, colpiti, broll):
formato e quando usarli in cima a `strumenti/effetti_piu.py`; sfondo che si apre, sfondo sfocato con scritta, luce
dietro la testa, collage di carta, il video in un reel (dentro, sfocato, raggi, collage, reel): in cima a
`strumenti/effetti_scena.py`; scritta che si cancella, lettere che cadono, carte a ventaglio, polaroid, messaggio
vocale (cancella, lettere, ventaglio, polaroid, vocale): in cima a `strumenti/effetti_carte.py`; scritta che si
colora, carosello, tasti che piovono, fumetto, cartello (colora, carosello, tasti, fumetto, cartello): in cima a
`strumenti/effetti_parole.py`; elenco che si accende, le cose dal basso, muro di reel, capitolo, nastro che scorre
(elenco, scalata, mosaico, capitolo, nastro): in cima a `strumenti/effetti_liste.py`; le immagini dietro di me,
lista che scorre, messaggio in arrivo, apertura tipografica (immagini, scorri, messaggio, fondale): in cima a
`strumenti/effetti_sfondi.py`.
Usa solo gli effetti accesi nella pagina Effetti (scelte.json "effetti"): dove metterli lo decidi tu, sulla frase che
li giustifica, con numeri e nomi veri detti nel video (mai inventati).

## Stili dei clienti fatti prima dei modelli
Stili dei clienti senza `"motore": "grafica"` (copie fatte prima dei modelli): scene a tutto schermo (`testo`,
`capitolo`, `clip`, `omino`, `chat`, `telefono`, `schema`), formato in cima a `strumenti/costruisci.py` e
`strumenti/scene.py`, esempi in `esempi/racconto.json` e `esempi/spiegazione.json`.

## Una grafica o una scena nuova
Una grafica o una scena NUOVA (che non c'è nel catalogo, una scena disegnata, un modello nuovo): prima leggi le guide
per animare in `riferimenti/motion/LEGGIMI.md` (dice quali e quando) e falla seguendo quelle regole.
