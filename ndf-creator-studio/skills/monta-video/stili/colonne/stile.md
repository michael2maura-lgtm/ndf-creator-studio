# Stile Colonne

Per i consigli "per questo usa questo" (Michael, 2026-11-30): due intestazioni fisse in alto, poi una riga alla volta,
il caso a sinistra e la risposta a destra. Metodo visto nelle Colonne di Editing AI, grafica e codice nostri. Motore:
strumenti/grafica.py con `"layout": "colonne"`, pezzi in `strumenti/effetti_colonne.py`. Niente scontorno.

## Quando si usa
Quando la persona dà più consigli fatti a coppia: un problema e cosa usare, una situazione e cosa fare. Se nel video
non ci sono coppie caso → risposta, di' al cliente in una riga che va meglio Talking head.

## Il piano
- `"stile": "colonne"`.
- `{"tipo": "colonne", "da": 0.05, "intestazioni": ["IL PROBLEMA", "LA SOLUZIONE"], "gancio": ["riga", "riga nell'accento"],
  "gancio_a": <fine del gancio>}`. Le intestazioni si cambiano quando c'entrano di più altre parole ("SE HAI", "FAI COSÌ";
  "PRIMA", "ADESSO"); il gancio sono parole dette.
- Poi 3-6 `{"tipo": "coppia", "da": <quando dice il caso>, "caso": "2-4 parole", "risposta": "1-4 parole",
  "t": <quando dice la risposta>, "come": "vetro|nuda|filo|numero|app"}`, una dopo l'altra: la riga nuova manda via
  quella di prima. Varia "come": un numero detto → "numero"; un programma o un'app → "app"; poi alterna vetro, filo, nuda.
- Caso e risposta sono parole dette, accorciate. Mai numeri o nomi che la persona non dice.
