# La VSL, il giro in breve

Si legge quando il cliente dice "monta la mia VSL", "montami la VSL", "fai la VSL". Leggi tutto il file prima di
cominciare e seguilo. PY e STUDIO sono quelli di SKILL.md.
La pagina dello studio ha una scheda **VSL** a sé (`pagina/vsl.html`), separata da stili ed effetti, con due VSL:
- «VSL 1», frase «Montami la VSL in stile 1»: l'aspetto di sempre (fondo scuro con la griglia, persona nel riquadro
  a destra, sottotitoli) con le scene create dal testo;
- «VSL 2», frase «Montami la VSL in stile 2»: l'aspetto della VSL di Michael («VSL Michael DEF»), sezione «Lo stile
  2» qui sotto (07/12/2026).
Tutte e due vogliono dire questo giro, da capo; cambia solo l'aspetto delle grafiche. Se il cliente dice solo «monta
la mia VSL» senza stile, è la VSL 1. Le scelte della pagina dei reel non c'entrano.

Video di vendita orizzontale (16:9) da un girato lungo: motore a parte (`vsl_*.py`), i reel non si toccano.
Il cliente scrive solo la frase: niente prompt da incollare, niente domande sullo stile. Il modo di lavorare, le
grafiche, il ritmo, la musica e le misure sono in `regole/vsl.md`: leggilo tutto prima di cominciare e seguilo.
Durata finale 10, al massimo 15 minuti. Colori e font sono quelli del suo brand (passo 0: manca il brand, prima quello).
1. **Materiali.** NOME = nome breve della VSL. `PY STUDIO/strumenti/vsl_materiali.py "NOME"`: apre la cartella
   «VSL» (dentro «1 - Clip da montare», c'è già dall'installazione) e stampa la riga da dirgli (cosa metterci e dove
   si trova): dilla così. Intanto trova il girato: il video lungo più recente nella cartella VSL, se non c'è in
   «1 - Clip da montare», e fai partire la trascrizione (passo 2), che è lunga.
   Quando scrive "fatto": `vsl_materiali.py "NOME" --guarda`, guarda i file e chiedi SOLO quello che manca e che
   serve a quello che dice nel video, una domanda per messaggio. Se non ha niente, si va avanti con le clip.
2. **Trascrizione e tagli.** `PY STUDIO/strumenti/prepara.py "<video>" NOME` in background (20 minuti di grezzo:
   circa 6 minuti). Poi `tagli.json` (regole/vsl.md, passo 2) e `PY STUDIO/strumenti/vsl_taglia.py NOME`. Leggi
   `testo.txt` tutto: frasi doppie, parole sentite male (correggile in `parole.json`), durata.
3. **Grafiche.** Scrivi `vsl.json` con le regole di regole/vsl.md (gancio movimentato, riquadri, numeri, barra,
   frase, chiusura, clip prima dai suoi materiali poi da Pexels, musica dalle basi energiche). Nei momenti che
   spiegano (il meccanismo, gli elenchi, i confronti, le metafore) metti le **scene create dal testo** ("scena",
   sezione «Le scene» qui sotto): ogni VSL ha scene sue, mai uguali a quelle di un'altra.
4. **Controllo sui fotogrammi.** `PY STUDIO/strumenti/vsl_monta.py NOME --anteprima` e guarda tutto il foglio.
   Correggi `vsl.json` e riguarda solo i fotogrammi cambiati (`--anteprima --tempi 12.5,40`), finché è giusto.
5. **Un render solo.** `PY STUDIO/strumenti/vsl_monta.py NOME` in background (15 minuti di VSL: circa 8-9 minuti).
   Controlla le misure stampate (-16 LUFS, picco sotto -1 dBTP), mettigli il video in Download con un nome chiaro e
   di' in una riga quanto dura e dove si trova. Quando la approva: `vsl_materiali.py "NOME" --archivia` sposta girato
   e materiali in «VSL/Già usati/NOME», così la cartella resta pronta per la prossima.
**Correzioni** solo sul pezzo che ha detto: cambi quella grafica o quel taglio, riguardi solo quei fotogrammi, poi un
render. Cambiata solo la musica: `vsl_monta.py NOME --solo-audio` (secondi). Tagli cambiati: rifai `vsl_taglia.py`
e sposta i tempi di `vsl.json` dopo il pezzo cambiato.

# VSL orizzontale (16:9), versione semplice

Quando il cliente scrive "monta la mia VSL". Motore separato dai reel: `vsl_taglia.py`, `vsl_grafica.py`,
`vsl_scena.py` (le scene create dal testo, con i mattoncini della scena libera dei reel), `vsl_monta.py`. I reel verticali (taglia.py, costruisci.py, grafica.py) non si toccano.

Modo di lavorare preso dalla VSL di riferimento (solo il modo, mai il suo aspetto: colori e font del cliente):
- **Gancio (primo minuto) movimentato**: lampo di apertura, clip che cambiano ogni 2-4 secondi su quello che dice,
  una grafica sopra di lei sul numero forte, clip sul risultato sognato. Circa metà clip/grafiche, metà lei.
- **Dopo il gancio** la persona quasi sempre in video; il ritmo lo danno gli stacchi con lo zoom a ogni taglio.
- Grafiche solo nei momenti decisivi: metodo, passaggi, numeri. Barra dei passaggi in basso per tutto il capitolo.
- Chiusura con la sua frase ("clicca il pulsante qui sotto") in un riquadro bianco, lei nella cornice al centro.

Com'è la versione semplice: la persona quasi sempre in video, sottotitoli in basso parola per parola, zoom leggeri
sulla faccia ai tagli, scritte in un riquadro sopra la persona sulle frasi chiave, grafiche a schermo pieno solo nei
momenti decisivi (con la persona in un riquadro piccolo a destra). Durata tipica: 10, al massimo 15 minuti.

## Passi (PY = il Python dello studio, riga `STATO PY:` del controllo nel Passo 0)

0. **Cartella dei materiali** (decisa da Michael, 07/12/2026). È «VSL» dentro «1 - Clip da montare»: la crea
   l'installazione (e l'avvio, per chi ha già lo studio), così il cliente ce l'ha già. Quando scrive "monta la mia
   VSL": `PY strumenti/vsl_materiali.py "<nome VSL>"` la APRE sullo schermo (Finder sul Mac, Esplora file su Windows)
   e stampa la riga da dire al cliente: cosa trascinarci (il video della VSL, foto delle clienti, chat, foto o video
   del prodotto, la sua musica se ne ha una) e dove si trova: "NDF Creator Studio → 1 - Clip da montare → VSL".
   Quando scrive "fatto": `PY strumenti/vsl_materiali.py "<nome VSL>" --guarda` elenca cosa c'è. Guarda i file
   (le foto e un fotogramma dei video) e chiedi SOLO quello che manca, legato a quello che dice nel video, una
   domanda per messaggio: "Parli di Paola al minuto 4: hai la sua foto?". Il materiale del cliente viene prima
   delle clip di Pexels; la sua musica, se c'è, prima della libreria dello studio.
1. `PY strumenti/prepara.py "<video>" <nome>` — trascrizione di tutto il grezzo (20 minuti di grezzo: circa 6 minuti).
2. Leggi `trascrizione.txt` e scrivi `tagli.json`: l'ultima ripresa buona di ogni frase, come per i reel.
   Le VSL hanno molte frasi ripetute più volte: tieni la ripresa intera e pulita, mai mezza frase di una e mezza
   dell'altra. Whisper mette l'inizio delle parole un po' prima della voce: parti 0,1-0,2 s prima della prima parola.
3. `PY strumenti/vsl_taglia.py <nome>` — taglio, pause tolte, voce pulita (DeepFilterNet), zoom, parole sui tempi del
   taglio. Scrive `testo.txt`. Correggi a mano in `parole.json` le parole sentite male (nomi, numeri).
4. Leggi `testo.txt` e scrivi `vsl.json` con le grafiche (tempi in secondi del video tagliato):
   - `lampo`: 0,4 s di luce del brand all'apertura (o a un cambio di capitolo).
   - `riquadro`: 2-5 parole che riassumono la frase chiave, `*parola*` nel colore del brand. 3-4 secondi.
     Sulle promesse, sui numeri, sul nome del metodo. Una ogni 20-40 secondi al massimo: non su ogni frase.
     `"stile"`: "scuro" (di serie), "chiaro" (bianco, testo scuro), "forte" (nel colore del brand, per la parola più forte).
   - `contatore`: il numero forte che sale da 0 accanto alla persona, con la scritta che si scrive e le figure
     che si moltiplicano (`"numero": 297, "testo": "donne aiutate"`; `"x"`, `"y"` per spostarlo dalla faccia).
   - `frase`: una frase decisiva bianca su schermo pieno, parole che entrano una dopo l'altra (3-4 s).
   - `barra`: `"passi": [...]`, `"attivo": [[secondo, indice], ...]`; resta per tutto il capitolo, le grafiche a
     schermo pieno ci passano sopra. Con la barra i sottotitoli salgono da soli.
   - `chiusura`: `"testo"` = le parole che dice la persona per la chiamata finale.
   - `clip`: sopra la persona quando dice una cosa che si può far vedere (nel gancio soprattutto), 1,5-3 s.
     Prima il materiale del cliente, poi Pexels: `PY strumenti/clip.py <numero> <nome> --orizzontale` (1920x1080,
     fino a 8 s) e GUARDA i fotogrammi prima di usarla: deve mostrare quello che si dice, niente scritte in inglese.
     La persona resta in un riquadro piccolo in basso a destra (`"persona": false` per toglierla); `"nome"` mette
     l'etichetta in basso a sinistra (chi parla in una testimonianza). 
   - `numeri`: quando la persona elenca dei passi o dei punti. Le etichette sono le parole che dice lei nel video
     (da testo.txt), mai inventate né prese da altri video. Il riquadro della persona si adatta da solo (grande fino
     a 3 numeri, poi più piccolo); `"persona": "grande" / "media" / "piccola" / false` per sceglierlo. Una grafica per ogni passo detto, breve (4-6 s),
     con le voci già dette che restano (tempo prima di "da") e `"totale"` per tenere fermi i posti.
   - `scena`: la scena creata sul momento dal testo (sezione «Le scene» qui sotto, formato in cima a
     `strumenti/vsl_scena.py`).
5. `PY strumenti/vsl_monta.py <nome> --anteprima` — foglio di fotogrammi presi dal montaggio vero
   (`controllo/foglio-vsl.jpg`). Guardalo TUTTO: scritte che coprono la bocca, testo tagliato, sottotitoli sopra le
   grafiche, tempi sbagliati. Correggi `vsl.json` e riprova: sono secondi, il video non si crea.
   Colori: quelli del brand del cliente (DATI/profilo.json "colore"). Per una prova fatta per un cliente da questo
   computer: una cartella dati di prova con il suo colore e `NDF_STUDIO_DATI=<cartella>` davanti ai comandi, così
   il profilo di Michael resta com'è.
6. Solo quando il foglio è giusto: `PY strumenti/vsl_monta.py <nome>` — un render solo
   (`finale/<nome>-vN.mp4`, 8 Mbit/s). Per 15 minuti: circa 8-9 minuti di attesa. Alla fine stampa volume e picco
   vero: devono stare intorno a -16 LUFS e sotto -1 dBTP.

## Le scene (create ogni volta dal testo)

Decisione di Michael (07/12/2026): la VSL resta con l'aspetto di sempre (Poppins, il colore del brand, il fondo
scuro tinto con la griglia leggera, la persona nel riquadro con la cornice del brand, sottotitoli, barra, chiusura),
ma COSA si vede nei momenti che spiegano nasce ogni volta dal testo, come nei reel di «lui». Prima tutte le VSL
avevano le stesse 8 grafiche e cambiavano solo i colori: «vengono tutte uguali».
Si legge il testo frase per frase e ci si chiede: «cosa vede chi guarda, mentre sente questo?». La scena nasce da
quella frase, con le sue parole e i suoi numeri, e si compone con i mattoncini (testo, scheda, disegno svg,
immagine, barra) nell'aspetto della VSL.
- **Dove:** nei momenti che spiegano: il meccanismo, la metafora, l'elenco di quello che ha già provato, il
  confronto giusto/sbagliato, il perché. Una ogni 30-60 secondi nel corpo della VSL; nel gancio restano le clip e il
  lampo. Le grafiche fisse restano per quello che fanno bene (lampo, clip, contatore, barra, frase, chiusura); il
  riquadro e i numeri solo se nessuna scena dice meglio la stessa cosa.
- **Due modi:**
  - accanto alla persona (`"fondo": "no"`): pezzi piccoli nello spazio libero di lato (guarda il fotogramma), mai
    sulla faccia; su una parete chiara le scritte vanno su pillola nera o scheda di vetro, mai bianche nude
    (anche la riga piccola in corsivo); sul vetro scuro il colore del brand si usa nella versione chiara
    (`"colore": "luce"`), perché quello pieno si legge poco;
  - a schermo pieno (`"fondo": "scuro"`, `"persona": "piccola"` o `"media"`): la persona resta nel riquadro a destra
    e la scena sta a sinistra (x fino a circa 1250 con "piccola", 1200 con "media"). Mai più di 20 secondi di fila.
- **Esempi di forma** (provati sulla VSL della personal trainer, 07/12/2026; il contenuto viene sempre dal testo):
  1. «senza diete da fame, senza palestra, senza trattamenti» → tre pillole di lato, ognuna barrata da una linea
     disegnata quando la dice;
  2. «la causa, non il sintomo» → due schede affiancate: quella giusta nel colore del brand, l'altra spenta e barrata;
  3. una lista lunga di cose già provate → le tessere che compaiono una a una mentre le nomina, poi sotto la frase
     che chiude («NIENTE È DURATO») nel colore del brand;
  4. una metafora (la vasca) → il disegno che si traccia mentre la racconta, con la parola chiave sopra;
  5. la metafora spiegata (bicchiere, rubinetto, scarico) → una mappa a righe: a sinistra la parola della metafora,
     a destra cosa vuol dire nella vita del cliente, scritta lettera per lettera;
  6. due cose a confronto (sangue e linfa) → due schede con la riga piccola sotto, poi in basso la parola che risolve;
  7. qualcosa che sale o scende → due barre che si riempiono fino al valore detto.
- **Vero, non inventato:** parole, numeri e nomi solo quelli detti nel video; loghi, prodotti e foto vere dalla
  cartella dei materiali (`"cosa": "immagine"`).
- **Varietà:** mai due scene costruite allo stesso modo di fila; prima di scrivere le scene di un cliente guarda le
  sue VSL precedenti (lavori/*/vsl.json) e non rifare le stesse.
- **Suoni:** pochi, come le altre grafiche: "pop" sulla parola forte, "click" sulle voci di un elenco, "impatto" sulla
  frase che chiude. Niente whoosh.
- **Tempo:** tutte le scene si disegnano insieme in un passaggio solo (8 scene, 78 secondi: circa 3-7 minuti), poi
  restano pronte: cambiando una scena si ridisegnano solo quelle cambiate.

## Lo stile 2 (VSL 2, frase «Montami la VSL in stile 2»)

Decisione di Michael (07/12/2026, «Mi piace» sui minuti 3-6 della VSL della personal trainer): la VSL ha l'aspetto
della SUA VSL («VSL Michael DEF», guardata tutta, un fotogramma ogni 4 secondi). Il giro, i tagli, le misure e la
musica restano quelli di sopra; cambiano le grafiche. Le scene restano create ogni volta dal testo.
- **Fondo e persona:** le scene a schermo pieno hanno `"fondo": "nero"`: il colore del brand del cliente molto scuro
  (stessa tinta: viola notte, marrone caldo, verde bosco, blu notte) con la sua luce in basso. Mai quasi nero per
  tutti: Michael, 07/12/2026, «il fondo deve essere inerente al brand della persona». La persona sta
  nella bolla tonda in basso a destra (`"persona": "bolla"`); anche le clip hanno `"persona": "bolla"`. La frase più forte del pezzo (una ogni 2-3 minuti) va su `"fondo": "brand"`.
- **Niente sottotitoli** (`"sottotitoli": false` in vsl.json): nella VSL di Michael non ci sono.
- **Le scritte:** entrano tutte con `"entra": "sfuma"` (da sfocate a nitide), la frase intera insieme, non parola per
  parola. Titoli in "titoli" con `"ricco": true`: *parola* nel colore del brand, _parola_ in corsivo elegante del
  brand, ==parola== con l'evidenziatore (si stende con `"evidenzia": secondo`), ~~parola~~ grigia barrata. Sopra,
  un'etichetta piccola in maiuscolo (font "JetBrainsMono.ttf", 24 px, colore "luce") che dice di cosa si parla.
  I testi lunghi a sinistra (`"allinea": "sinistra"`, x 150), quelli corti al centro. Grandi: titoli 80-130 px,
  parole da sole 130-170 px, numeri 150-330 px (per i titoli `"largo": 1500, "fattore": .56`).
- **I numeri** detti (297, 8 ore, -2 kg) grandi in "corsivo" nel colore del brand con `"bagliore": true`; il numero
  che conta sale con "conta".
- **Le parole da sole:** ogni 30-40 secondi una frase breve detta in quel momento, grande, al centro, SENZA la bolla
  (scena senza "persona"): «Due settimane di _illusione._», «Esiste davvero _un modo?_».
- **Forme di scena** (dalla VSL di Michael; il contenuto viene sempre dal testo, mai due uguali di fila):
  1. tre schede in fila (`"cosa": "scheda"`, stile "scuro", l'ultima "accento") con un numero e la riga piccola sotto:
     «0 carboidrati · -2 kg · +2 kg con un piatto di pasta», «10 outfit · 3 taglie · 1 aperitivo»;
  2. tre passi con le frecce disegnate in mezzo, l'ultimo nel colore del brand: «Cammini → Si contrae → Spinge su»;
  3. la lista 01. 02. 03. con il numero in corsivo, il titolo e la riga piccola sotto (l'ordine, i passi del metodo);
  4. due schede a confronto, quella spenta con la lista barrata e quella nel colore del brand con la risposta:
     «Un bicchiere» contro «Lo scarico»;
  5. la lista con i pallini del brand (chi è la persona, cosa si fa insieme);
  6. le storie: nome grande, il tempo in etichetta, i risultati in numeri corsivi con la riga sotto;
  7. la frase in corsivo tra virgolette (un pensiero, un'obiezione);
  8. parole che si accumulano una sotto l'altra («Fatica. Sudore. Nessun *risultato.*»).
- **Clip:** di più che nella VSL 1, come Michael: una ogni 15-25 secondi, 2,5-4 secondi l'una, su quello che dice in
  quel momento; tra le scene torna la faccia a schermo pieno.
- **Suono:** "carta" (il foglio appoggiato) sulle scritte che entrano; niente pop, click o impatto (Michael:
  «quel suono lì non mi piace», 07/12/2026).

## Ritmo: se la persona è lenta, la VSL si fa più dinamica da sola

Lo decide lo studio, il cliente non deve chiederlo. `vsl_taglia.py` misura sulla trascrizione delle riprese scelte
le parole al minuto e la pausa media tra le frasi, e scrive `ritmo.json`. È "lenta" sotto 165 parole al minuto o
con pause medie sopra 0,5 s (la personal trainer della prova: 158 parole al minuto, pause di 0,41 s).
Se è lenta:
- velocità +3-5% (quanto basta per avvicinarsi a 168 parole al minuto, mai oltre il 5%, come i reel: la voce deve
  restare naturale; con di più i clienti sentono "troppo veloce, sembra che tagli", 23/11/2026). Voce e video insieme, il tono della voce non cambia. `--velocita 1`
  per lasciarla com'è;
- pause tra le frasi corte (stringi.py, già di serie: dopo il taglio resta un piccolo respiro, circa 0,28 s);
- zoom sulla faccia più spessi (al massimo ogni 1,8 s invece di 2,5);
- nei tratti piatti più clip o grafiche: mai più di circa 15-20 secondi di fila senza una clip, una scritta o una
  grafica (invece di 30-40). Le clip mostrano quello che dice in quel momento (cibo su "alimentazione",
  allenamento in casa su "movimenti da fare a casa");
- la musica resta bassa come sempre (la base è energica, vedi sotto): l'energia non si ottiene alzandola.
L'energia della voce NON si tocca: niente filtri, equalizzatori o compressori per "ravvivarla". Se il tono è piatto,
la spinta la danno il montaggio e la musica.

## Misure e audio

Decise con Michael e misurate sulle sue VSL di riferimento ("VSL Michael DEF" -16,5 LUFS, "fatto da me"
-16,6 LUFS; la VSL di un altro creator sta a -18,1 con picchi sopra 0 dB, cioè satura: da non imitare).
Vengono dalle misure e dal mestiere, non da regole di altri programmi.
- 1920x1080, con gli stessi fotogrammi al secondo del girato (25 o 30): mai convertiti.
- Voce finale intorno a -16 LUFS integrati, picco vero sotto -1 dBTP, loudnorm in due passate.
- Musica sotto: per la VSL si scelgono SOLO basi energiche, da VSL che vende: sicure, positive, con un battito
  chiaro. Mai brani lenti o da rilassamento (Michael sulla prova con "rilassante country": "molto da insonnia").
  Stanno in DATI/musica/vsl, gratuite con licenza per video commerciali online, mai canzoni commerciali; i brani
  "rilassante" della libreria dei reel non si usano nelle VSL. Se la cartella è vuota, niente musica (lo studio lo
  dice). Non fidarsi di una misura automatica dei battiti: è stata provata e ha scelto proprio il brano moscio.
  Michael sceglie ascoltando: 2-3 spezzoni di 15-20 secondi in Download con un nome chiaro, mai decidere al buio.
  Livello, deciso da Michael ascoltando: a 17 dB sotto era "troppo alta", a 20/30 dB "non si sente". Valori giusti:
  13 dB sotto la voce nelle pause e circa 17 dB sotto mentre la voce parla (misurati; APPROVATI da Michael sulla
  prova v7 il 22/11/2026, "Sì, va bene": sono fissi, non si cambiano a tentativi), con un abbassamento morbido
  (entra in 80 ms, risale in 0,9 s, senza buchi) che non dipende dal volume del girato. Deve sentirsi sempre che
  c'è la musica, con la voce chiara davanti. Cambiata solo la musica? `vsl_monta.py <nome> --solo-audio`.
- Licenza Mixkit (letta il 22/11/2026, "Stock Music Free License" e User Terms): i brani si possono usare nei video
  commerciali online (VSL, pubblicità, YouTube, social) senza citare l'autore; non in TV/radio, CD/DVD, videogiochi,
  né remixati in un brano solo musica. NON si possono distribuire dentro lo studio: le User Terms vietano di rendere
  i brani disponibili a terzi, anche raccolti in una libreria. Quindi ogni cliente scarica la sua base da Mixkit
  (lo studio gli dà il link della pagina del brano, lui clicca "Download" e la trascina nella cartella dei
  materiali o in DATI/musica/vsl): così la licenza è sua.
  Cambio di brano solo a un cambio di argomento, all'inizio di una frase:
  `"musica": [{"da": 0, "file": "base-a.mp3"}, {"da": 35.35, "file": "base-b.mp3"}]` (file di DATI/musica/vsl)
  (un brano solo: `"musica": "file.mp3"`; niente musica: `false`; `"musica_sotto"` per cambiare i 13 dB).
- Suoni pochi, solo sulle grafiche: i numeri che compaiono, il contatore, il pulsante finale. Niente whoosh
  sulle clip e sui lampi. `"suono": false` in una grafica lo toglie, `"suono": "file.wav"` lo cambia.

Pochi token: niente render di prova del video intero. Si controlla sui fotogrammi, si crea una volta.

## Cosa manca (prossime sessioni)

- momenti in bianco e nero e lampi caldi a metà video
- nuvoletta col dubbio del cliente sotto la sua foto tonda
- icone semplici che si costruiscono (folla che cresce, freccia "da ... a ...", piramide)
- materiali del cliente (testimonianze, chat, foto, numeri) a schermo
