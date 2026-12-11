# Il gancio: i primi 2-5 secondi

Vale per ogni modello e ogni stile (anche Pulito). I primi secondi decidono se chi scorre resta: se se ne va lì,
il resto del reel non lo vede nessuno. Molti guardano senza audio, quindi conta prima quello che si legge, poi quello
che si muove, per ultimo quello che si sente.

## Cosa c'è sempre nel gancio
- **Un titolo corto** (3-5 parole) nei primi 2 secondi, vicino agli occhi della persona: sopra la testa o di fianco,
  mai sulla faccia e mai nella parte bassa (lì ci sono descrizione, nome e tasti di Instagram). Il carattere più
  grande che ci sta, niente corsivi difficili da leggere. Il titolo non ricopia la frase: ne dà il senso e lascia una
  domanda aperta. Si usa il titolo del modello. Nei modelli senza titoli (Pulito) il testo del gancio sono i
  sottotitoli: devono esserci dal primo secondo, grandi, con la parola in evidenza; non si aggiunge un titolo.
- **Testo, immagine e voce dicono la stessa cosa.** Il titolo e l'eventuale effetto nascono dalla prima frase detta.
  Un effetto che mostra altro confonde e fa scorrere via: meglio niente.
- **Movimento**: uno zoom lento verso la faccia nei primi 2-3 secondi (lo studio lo mette da solo se nel piano non c'è
  già uno zoom o una grafica; mai di scatto all'inizio, vedi regole/zoom.md).
- **Solo nel gancio** (primi 5 secondi) cambia qualcosa ogni 1-2 secondi: lo zoom, il titolo che entra, la parola
  in evidenza, un effetto allineato alla frase. Dopo il gancio torna il ritmo del modello (uno ogni 4-10 s).
- **Suoni**: pochi e bassi, solo sull'entrata del titolo o su un colpo vero. Mai un suono su ogni parola.

## Il gancio scelto nella pagina (scelte.json "gancio", passo «Il gancio», solo con «Crea il tuo»)
- **un gancio** (la chiave di `effetti.GANCI`): nel piano mettilo nei primi secondi (da 0, circa 2,5-3 s), con
  l'elemento e la "versione" scritti in `effetti.GANCI` ("effetto", "versione"), e il testo preso dalla PRIMA FRASE
  detta (parole e secondi da `parole.json`), mai inventato. Esempi: Numero gigante sul numero detto; Domanda e
  risposta su domanda + risposta dette; Parola dietro di te / Parola di vetro / Luce spenta sulla parola forte della
  frase; Testatina con il tema detto. Vale anche se l'effetto non è acceso tra gli effetti (comune.py lo accende).
- **Se non va con la prima frase** (un numero ma nella frase non c'è; una domanda ma la frase non lo è; per le scene
  la persona troppo vicina o il muro senza spazio): non forzarlo. Usa il gancio che ci sta meglio e di' al cliente
  in UNA riga perché, prima di montare.
- **studio** (o nessuna scelta): scegli tu il gancio dalla prima frase, tra quelli di `effetti.GANCI` accesi o il
  titolo dello stile. **niente**: nessun effetto nei primi secondi, solo sottotitoli grandi e lo zoom lento.
- Dopo il gancio lo stesso effetto può tornare nel video solo se è acceso tra gli effetti.

## Il controllo "in silenzio" (passo 8, prima di consegnare)
Claude non sente l'audio: guarda i fotogrammi dei primi 5 secondi del video FINITO (0,5 · 1,5 · 2,5 · 4 s) e si chiede:
- senza audio, si capisce di cosa parla il video? C'è un titolo leggibile vicino agli occhi?
- il titolo e l'immagine dicono la stessa cosa della prima frase della trascrizione?
- qualcosa cambia tra un fotogramma e l'altro (zoom, titolo, effetto)?
Se una risposta è no, si corregge il piano e si rifà, una volta. Se il problema è nella frase detta (nessun contesto
nella prima frase), non si inventa niente: si dice all'utente in una riga che il gancio parlato è debole e perché.
