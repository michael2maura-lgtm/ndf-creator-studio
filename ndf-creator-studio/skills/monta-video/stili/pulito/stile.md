# Stile Talking head

La persona parla in camera ed è la protagonista. Motore: strumenti/grafica.py.
Modello misurato su talking head veri che funzionano su Instagram (Michael, 05/12 e 06/12/2026).
Lo stile fissa solo la FORMA. Le scene si creano ogni volta da quello che dice il cliente.
Mai scene pronte uguali per tutti (Michael, 02/12 e 05/12/2026: «deve cambiare di volta in volta»).
Il vecchio catalogo di effetti pronti (timbro, loghi in fila, numero che esplode...) in questo stile non si usa:
ogni grafica è una scena libera ("tipo": "libera", formato in cima a strumenti/scena_libera.py), più il b-roll.

## La forma (uguale in ogni video)
Misure in px su 1080x1920; x e y sono il centro del pezzo.
- **Carattere:** i titoli sono in corsivo pesante ("font": "titoli", già nello stile.json), quasi sempre in
  MAIUSCOLO. Il corsivo elegante ("font": "corsivo") solo per una riga piccola di spiegazione, mai per le parole forti.
- **Colori:** bianco + il colore del brand (stile.json "accento", di serie giallo) + nero.
  Niente altri colori.
- **La pillola nera:** la parola chiave in colore d'accento su una pillola nera ("fondo": "pillola"). È il segno
  dello stile: c'è in quasi ogni scena con le parole.
- **Le parole forti sul petto:** la parola grande (misura 120-160) a y 1100-1180, sotto la pillola (misura 60-90)
  a y 1250-1290, sopra una riga piccola d'accento (misura 48-56) a y 1030-1050. Mai sopra la faccia.
- **La firma:** chi parla, una riga piccola in alto a destra (misura 32-36, x circa 800, y 250), dall'inizio alla
  fine ("entra": "taglio"). Il testo viene da DATI/profilo.json (cosa fa, non il nome). Se nel profilo non c'è,
  niente firma.
- **B-roll con le etichette:** sopra ogni b-roll, in alto a sinistra, un'etichetta con un pallino
  («● PRIMA COSA», misura 44-50, y 320) e, se serve, sotto il titolo grande della clip (misura 80-95, y 420-520,
  una parola bianca e una d'accento). I sottotitoli restano.
- **Inserti chiari:** "fondo": "chiaro" per spiegare (passaggi, schermate, prima/dopo). Dentro: le etichette in
  pillola nera, le schede bianche ("stile": "carta"), i numeri in corsivo pesante, le barre d'accento.
- **Emoji:** al massimo 2-3 in un video, piccole (w/h 140-160), accanto alla parola forte, solo dove c'è
  un'emozione (DATI/emoji/noto3d).
- **Ritmo:** qualcosa cambia ogni 2-3 secondi, e mai più di 4 secondi con l'immagine ferma.
  Le cose che cambiano sono un'inquadratura, una scena o una scritta grande.
- **Tre inquadrature:** largo, medio e stretto (1.0 / 1.12 / 1.24).
  - Cambiano da sole tra una frase e l'altra, al massimo ogni 2,5 s (stile.json "zoom_ogni", "zoom_livelli"); dove per 4 s
    non cambia niente, lo studio mette da solo una spinta lenta (stile.json "zoom_max_fermo").
  - Sulle 2-3 frasi più forti del video c'è uno zoom nel piano: lento per 1-1,5 s fino a 1.22-1.28, poi "fuori"
    sul taglio dopo (regole/zoom.md).
- **Gancio:** nei primi 0,2 s la frase del gancio è già scritta: due righe, la prima bianca grande, la seconda
  d'accento sulla pillola nera ("entra": "taglio", "sottotitoli": false). Lo zoom lento lo mette lo studio.
- **Tagli netti.** La sfumatura di luce solo sui cambi veri di argomento ("transizioni"): 2-3 in un minuto,
  mai più di una ogni 12 s.
- **Sottotitoli:** quelli scelti nella pagina (di serie "Semplici": una riga bianca sul petto, la parola chiave
  nel colore del brand). Si nascondono ("sottotitoli": false) quando la scena scrive già le parole dette.
- **Parole chiave** ("parole_chiave"): poche, una ogni 2-3 frasi.
- **Musica:** sempre, bassa sotto la voce, con l'emozione di quello che si dice (regole/suoni.md). Lo stile non ha
  una musica sua: si sceglie per ogni video con `musiche.py scegli <tono>` (SKILL.md) e va nel piano ("musica").
  1-2 "frasi_chiave" (la frase che pesa di più). Niente musica solo se il cliente l'ha spenta nella pagina o lo dice.
- **Suoni:** tutti quelli di regole/suoni.md, sempre: un whoosh su ogni b-roll e ogni inserto che entra, "pop" sulle
  parole forti, "livello" su ogni voce di un elenco, il suono dell'oggetto (soldi = cassa + monete, X = errore,
  scrivere = tastiera), un colpo nei 2-3 momenti più forti. Partono a fine parola ("suono_a" o "suoni" nel pezzo).
- **Finale:** quello scelto nella pagina. Con "niente", il video finisce sulla persona che parla.

## Le scene (create ogni volta)
Si legge il testo frase per frase e ci si chiede: «cosa vede chi guarda, mentre sente questo?».
La scena nasce da quella frase, con le sue parole e i suoi numeri.
- **Quante:** la densità la decide "Quanta grafica" della pagina: poca = il gancio e poi una ogni 15 s,
  la giusta = una ogni 8-10 s (di serie), tanta = una ogni 4-5 s. Per il resto del tempo si vede la persona pulita.
- **Ogni scena dice una cosa sola**, e cade sulla parola detta ("quando" = il secondo della parola, da parole.json).
  Resta finché quell'idea si spiega, non un tempo fisso.
- **Si guarda il fotogramma** prima di mettere i pezzi: spazio libero sul petto o sopra la testa, mai sulla faccia,
  mai sopra i sottotitoli.
- **Se nessuna frase lo chiede, niente scena.** Meglio la persona pulita che una grafica messa per riempire.
- **Varietà:** mai due scene costruite allo stesso modo di fila, mai la stessa scheda due volte nel video.
  Prima di scrivere le scene di un cliente, guarda i piani dei suoi ultimi video (DATI/lavori) e non rifare le stesse.
- **Vero, non inventato:**
  - parole, numeri e nomi sono solo quelli detti nel video;
  - se si nomina un'app o un marchio, si mostra il logo vero o la pagina vera ("cosa": "immagine"), mai un disegno generico;
  - il b-roll viene prima dalle clip del cliente (la cosa vera della storia: il suo posto, il suo cliente, il suo
    prodotto). Se non c'è, si cerca per QUELLA frase una clip precisa e bella (regole/clip.md: 3-4 candidate, si guarda
    il fotogramma, si tiene la migliore). Mai una clip generica presa perché c'era già. Belli o niente (Michael,
    06/12/2026): se nessuna è bella, al posto del b-roll va una scena grafica.
- **Gli effetti accesi nella pagina** dicono COSA il cliente vuole vedere (numeri, liste, confronti...): si fanno
  come scene libere in questa forma, sulle frasi in cui c'entrano.

## Regole «frase → scena» (esempi di forma, non da copiare: il contenuto viene sempre dal testo del cliente)
1. **Il gancio** («Pubblichi a caso?») → riga 1 bianca grande, riga 2 d'accento sulla pillola, già scritte dal primo
   fotogramma.
2. **Una parola forte** (un aggettivo, «mai», «gratis») → la parola grande in maiuscolo sul petto, con sopra la
   riga piccola d'accento che la introduce («molto più» → «SEMPLICE»).
3. **Una parola che ne corregge un'altra** («semplice, anzi intelligente») → la seconda prende il posto della prima
   nello stesso punto ("esce" sulla prima, "entra": "pop" sulla seconda).
4. **Un numero** → il numero grandissimo (misura 240-300) che sale fino al valore ("conta"), sotto la parola che lo
   spiega d'accento. Se poi il numero diventa un'altra cosa («15 domande = 15 contenuti»), la seconda frase
   sostituisce la prima.
5. **Dei passi** («prima cosa», «seconda cosa») → ogni passo ha la sua scena diversa: un passo sul b-roll con
   l'etichetta «● PRIMA COSA», il successivo come parola grande sul petto con «seconda cosa» sopra.
6. **Una cosa da scrivere o da cercare** (un prompt, una ricerca, un messaggio) → inserto chiaro: il nome dell'app
   sulla pillola nera, una scheda bianca, il testo che si scrive lettera per lettera ("entra": "scrivi", suono
   "tastiera"), e l'aggiunta in fondo sulla pillola d'accento.
7. **Un oggetto o un luogo** (le storie, l'ufficio, il telefono) → il b-roll vero con l'etichetta in alto a sinistra
   e il titolo grande in due colori.
8. **Una cosa che succede in ordine** (A porta a B porta a C) → inserto chiaro con le tappe sulla pillola nera, una
   freccia che si disegna ("cosa": "svg", "entra": "disegna"), l'ultima tappa grande con la barra d'accento sotto.
9. **Un elemento dell'app** (l'adesivo domande, un tasto, una notifica) → una scheda bianca sul petto con il nome in
   corsivo pesante e sotto, in corsivo elegante, la riga che lo spiega.
10. **Un problema risolto, un risultato** → la parola grande («RISOLTO») con un'emoji accanto e sotto la riga d'accento
    che dice per quanto o per chi.
11. **La promessa o il beneficio finale** → due parole: la prima bianca grande, la seconda sulla pillola
    («CONTATTI / QUALIFICATI»).
12. **La chiamata all'azione** («commenta INFO») → l'azione bianca grande e la parola da scrivere sulla pillola, con
    suono "pop".
13. **Un'emozione o una cosa personale** → niente scena: persona pulita e uno zoom lento.
14. **Una domanda a chi guarda** → la domanda in due righe sopra la testa o sul petto, l'ultima parola sulla pillola
    con il punto di domanda.

## Controlli
- costruisci.py avvisa con NOTA ZONA e NOTA FACCIA se un pezzo esce dalla zona di Instagram o copre la faccia:
  si sposta e si rifà. Sul b-roll e per la firma in alto la NOTA FACCIA non conta (sotto non c'è la faccia).
- foto.py sui momenti delle scene: niente scritte tagliate, niente sopra la faccia, niente sopra i sottotitoli,
  la pillola tutta dentro lo schermo.
