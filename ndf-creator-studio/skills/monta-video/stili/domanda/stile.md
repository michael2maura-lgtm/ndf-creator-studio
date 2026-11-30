# Stile Domanda e risposta

Il format per educare e spiegare (Michael, 2026-11-30), con il metodo del reel di Andrei (andrei.marketing.god, "Il
sito web non serve a niente"): si apre con la domanda, poi la risposta con le cose importanti disegnate. Grafica e
codice nostri. Motore: strumenti/grafica.py con `"layout": "domanda"`, pezzi in `strumenti/effetti_domanda.py`.

## Prima di montare: la domanda e il nome (una domanda alla volta)
1. Chiedi al cliente se la domanda viene da un **commento vero**. Se sì: il testo del commento e il nome di chi l'ha
   scritto, e che quella persona sia d'accordo a vederlo nel video.
2. Se non c'è un commento: scrivi tu la domanda partendo da quello di cui parla nel video (una frase, massimo circa 60
   caratteri, chiara e senza riempitivi), mostragliela e chiedi se va bene. Poi chiedi quale nome mettere sopra; se
   non ne vuole uno, l'adesivo resta senza nome. **Mai un nome inventato da te.**

## Aspetto (lo fa da solo)
- La persona un po' più piccola e in basso per tutto il video: sopra la testa c'è il posto dei pannelli.
- Dal primo fotogramma: il titolo in riquadri bianchi in alto e l'adesivo bianco della domanda sotto il mento, fermi,
  senza animazione d'ingresso; spariscono quando comincia la risposta. Lì niente sottotitoli.
- Poi i sottotitoli scelti nella pagina, sotto il mento.

## Il piano
- `"stile": "domanda"`.
- `{"tipo": "domanda", "da": 0, "a": <quando comincia la risposta>, "titolo": ["RIGA 1", "RIGA 2"], "nome": "...",
  "testo": "La domanda?"}`. Il titolo è il gancio: 2-5 parole dette nel video. Taglia la pausa tra la domanda e la
  risposta, e niente "bella domanda": si va dritti alla risposta.
- Poi 2-4 pannelli `{"tipo": "risposta", "da": s, "a": s, ...}` attaccati alla risposta, uno per punto:
  - sopra la testa (di serie) o `"schermo": true`: schermo scuro con il disegno grande e la persona nel cerchio
    (al massimo uno ogni due, per variare);
  - dentro: `"titolo"` (di cosa parla, 1-3 parole), `"voci"` (2-3 righe con ✓/✗ e il loro `t`), `"flusso"` (2-3
    passaggi, "Il video → Claude → Reel pronto"), `"grande"` (un numero o un simbolo), `"timbro"` (la frase che
    chiude, "LA SVOLTA"). Ogni cosa entra quando la persona la dice (`t` da parole.json).
- Tutto quello che va sui pannelli l'ha detto la persona: mai numeri o risultati inventati.
