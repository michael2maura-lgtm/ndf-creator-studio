# Stile Talking head

La persona parla in camera ed è la protagonista. Motore: strumenti/grafica.py.
Modello misurato su talking head veri che funzionano su Instagram (Michael, 05/12/2026).
Lo stile fissa solo la FORMA. Le scene si creano ogni volta da quello che dice il cliente.
Mai scene pronte uguali per tutti (Michael, 02/12 e 05/12/2026: «deve cambiare di volta in volta»).

## La forma (uguale in ogni video)
- **Ritmo:** qualcosa cambia ogni 2-3 secondi, e mai più di 4 secondi con l'immagine ferma.
  Le cose che cambiano sono un'inquadratura, una scena o una scritta grande.
- **Tre inquadrature:** largo, medio e stretto (1.0 / 1.12 / 1.24).
  - Cambiano da sole tra una frase e l'altra, al massimo ogni 2,5 s (stile.json "zoom_ogni", "zoom_livelli"); dove per 4 s
    non cambia niente, lo studio mette da solo una spinta lenta (stile.json "zoom_max_fermo").
  - Sulle 2-3 frasi più forti del video (un numero, «mai», la promessa, la domanda che pesa) c'è uno zoom nel piano:
    lento per 1-1,5 s fino a 1.25-1.3, poi "fuori" sul taglio dopo (regole/zoom.md).
- **Gancio:** uno zoom lento nei primi 2,6 s (lo mette lo studio).
  Sopra va una scena libera con la frase forte del gancio, con le parole dette.
- **Tagli netti.** La sfumatura di luce solo sui cambi veri di argomento ("transizioni"): 2-3 in un minuto,
  mai più di una ogni 12 s.
- **Sottotitoli** su due livelli:
  - quelli scelti nella pagina, piccoli, sul petto;
  - in più, la parola forte grande in una scena libera, circa una ogni 5-8 s.
- **Parole chiave** ("parole_chiave"): poche, una ogni 2-3 frasi, nella riga, nel colore del brand.
- **Musica:** sempre, bassa sotto la voce, con l'emozione di quello che si dice (regole/suoni.md).
  Niente musica solo se il cliente l'ha spenta nella pagina o lo dice.
- **Suoni:** solo sulle cose che entrano, scelti sul significato. Mai un suono attaccato per forza a una scena.
- **Finale:** quello scelto nella pagina. Con "niente", il video finisce sulla persona che parla.

## Le scene (create ogni volta: "tipo": "libera", formato in cima a strumenti/scena_libera.py)
Si legge il testo frase per frase e ci si chiede: «cosa vede chi guarda, mentre sente questo?».
La scena nasce da quella frase, con le sue parole e i suoi numeri.
- **Quante:** circa il 20-30% del video ha una scena sopra o un inserto.
  La densità la decide "Quanta grafica" della pagina: poca = il gancio e poi una ogni 15 s, la giusta = una ogni
  8-10 s (di serie), tanta = una ogni 4-5 s. Per il resto del tempo si vede la persona pulita.
- **Che tipo:** cambia secondo la frase.
  - **Sopra la persona** ("fondo": "no"): parole forti e numeri sul petto o sopra la testa, mai sulla faccia.
  - **Inserto a tutto schermo** ("scuro" o "chiaro"): 2-5 s, per spiegare qualcosa (un passaggio, un confronto,
    un calcolo, una frase scritta). Entra ed esce con un taglio netto.
  - **Persona sfocata dietro** ("sfocato"): per il numero o la frase che deve pesare di più.
- **Varietà:** mai due scene costruite allo stesso modo di fila, e mai più di due uguali nel video.
  Prima di scrivere le scene di un cliente, guarda i piani dei suoi ultimi video (DATI/lavori) e non rifare le stesse.
- **Vero, non inventato:**
  - parole, numeri e nomi sono solo quelli detti nel video;
  - se si nomina un'app o un marchio, si mostra il logo vero o la pagina vera ("cosa": "immagine"), mai un disegno generico;
  - se il cliente ha clip sue (DATI/broll o la cartella del video), il b-roll viene prima da lì.
- **Gli effetti accesi nella pagina** valgono sempre: si mettono sulle frasi in cui c'entrano, insieme alle scene libere.

## Regole «frase → scena» (esempi di forma, non da copiare: il contenuto viene sempre dal testo del cliente)
- Si dice **un numero** → il numero diventa il protagonista: grande, che sale fino al valore ("conta"), con sotto
  in corsivo la parola che lo spiega. Se pesa molto, persona sfocata dietro.
- **Due cose a confronto** (prima/dopo, sbagliato/giusto) → inserto con le due parti, la seconda entra quando la dice.
- **Dei passi** («prima cosa», «seconda cosa») → una scheda di vetro sul petto con il numero del passo e la parola chiave;
  a ogni passo cambia.
- **Una frase da scrivere o da cercare** (un prompt, una ricerca, un messaggio) → inserto chiaro con la scheda e il
  testo che si scrive lettera per lettera.
- **Una parola forte** (un aggettivo, «mai», «gratis») → la parola grande sul petto, con un fondo d'accento un po'
  storto, oppure in corsivo sopra e maiuscolo sotto.
- **Un'emozione o una cosa personale** → niente scena: persona pulita e uno zoom lento.
- **Un oggetto o un luogo** → il b-roll vero o un disegno semplice ("cosa": "svg") che si traccia mentre lo dice.
- **Domanda a chi guarda** → la domanda scritta in corsivo sopra la testa, con un punto di domanda d'accento.

## Controlli
- costruisci.py avvisa con NOTA ZONA e NOTA FACCIA se un pezzo esce dalla zona di Instagram o copre la faccia:
  si sposta e si rifà.
- foto.py sui momenti delle scene: niente scritte tagliate, niente sopra la faccia, niente sopra i sottotitoli
  (sopra la persona, i sottotitoli si nascondono con "sottotitoli": false quando la scena è sul petto).
