# Clip vere e foto (b-roll)

Si legge prima di scrivere `piano.json` quando il reel ha clip o foto a tutto schermo (effetto B-roll, scena
`immagine`, Schermo diviso con le foto degli oggetti). PY, STUDIO e DATI sono quelli di SKILL.md.

Clip vere: con l'effetto B-roll la prima volta chiedi UNA volta al cliente "Hai foto o video tuoi di quello che racconti
(il locale, i prodotti, il lavoro)? Trascinali qui." e mettili in `DATI/immagini/` e `DATI/clip/` con il nome di
cosa mostrano: restano per i video dopo, usali per primi. Prima guarda quelle che ci sono in `DATI/clip/` e `DATI/immagini/`. Se manca quella giusta, cercala sul web
("pexels video <cosa, in inglese> vertical"), prendi un link pexels.com/video/...-<numero>/ e scaricala con
`PY STUDIO/strumenti/clip.py <link> <nome>`; guarda il `.jpg` che crea e usala solo se mostra davvero quello che
si dice. Dai alla clip il nome dell'oggetto quando c'è (soldi, porta, festa, sveglia, ufficio, fabbrica,
bollette...): così prende da sola il suo suono. Foto a tutto schermo (scena `immagine`, es. un corpo, un
prodotto, un luogo): stesso modo, con un link pexels.com/photo/...; finiscono in `DATI/immagini/`.
Una cosa PRECISA che su Pexels non c'è (una pianta, un luogo, un oggetto con il suo nome): Wikimedia Commons,
`PY STUDIO/strumenti/foto_wiki.py cerca "<cosa in inglese>" <nome>`, guarda il foglio delle candidate e
`foto_wiki.py prendi <nome> <numero>`. Tiene solo licenze sicure; se la foto chiede di citare l'autore,
didascalia.py ti dice la riga da aggiungere. Mai loghi o marchi di altre aziende.
