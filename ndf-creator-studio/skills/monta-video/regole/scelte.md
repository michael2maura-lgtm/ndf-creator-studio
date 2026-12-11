# Le scelte del cliente nel piano di ogni reel

Si legge a ogni montaggio, prima di scrivere `piano.json` (`prepara.py` stampa `LEGGI: regole/scelte.md`).
La pagina salva in `DATI/scelte.json` queste scelte, che applichi TU nel piano di ogni reel (valgono finché non le
cambia). L'utente non sceglie niente reel per reel.

## Stile
Le scelte le usa `costruisci.py` da solo: tu nel piano scrivi lo stile scelto (scelte.json "stile"; se è vuoto,
"pulito") e basta. Un altro stile solo se il cliente l'ha chiesto in chat, con "stile_chiesto": true nel piano: se no
costruisci.py si ferma (STILE DIVERSO). Uno stile tolto non esiste più e non ha un sostituto: se il cliente l'aveva scelto, chiedigli quale usare.

## Le chiavi di scelte.json
- `reparto`: pronti, crea («Crea il tuo», da vuoto) o formati (un formato scelto nel reparto Formati; `regole/pagina.md`). Con **formati** e **pronti** lo
  stile si usa com'è: niente effetti scelti nella pagina e niente "quanta grafica" (comune.py li toglie già).
- `modello`: pulito, ads, animato. **ads** = gancio forte nei primi 2 s, ritmo veloce, finale "CLICCA QUI SOTTO"
  (mai "commenta").
- `accento`: il colore del brand. Nel piano del motore grafica `"colori": {"accento": "<accento>"}`; negli altri sulle
  parole chiave e sui titoli.
- `chiusura` (commenta / segui / clicca / niente), `parola` (la parola da commentare) e `ricevi` (cosa riceve chi
  commenta): il finale del reel. **commenta**: "COMMENTA" + la parola sul bottone, e se c'è `ricevi` la riga
  "PER RICEVERE <ricevi>" (motore grafica: `finale_testo`, `finale_bottone`, `finale_sopra`; altri: `finale_testo`
  "COMMENTA <PAROLA>", `finale_sotto` "per ricevere <ricevi>"). **segui**: il tasto Segui del profilo. **clicca**:
  "CLICCA QUI SOTTO" con la freccia (scopri di più). **niente** (o nessuna scelta): nessun finale, il reel chiude
  sull'ultima frase. Se l'utente lo dice in chat per un video, vale quello. La parola da commentare cambia a ogni
  video: se nel video la dice ("commentate GUIDA"), usa quella; se no quella della pagina; se manca anche lì e il
  finale è "commenta", chiedila una volta in chat. Mai una parola fissa per tutti i video.
- `gancio`: il gancio dei primi 3 secondi scelto nel passo «Il gancio» (solo con «Crea il tuo»): una chiave di
  `effetti.GANCI`, "studio" (lo scegli tu dalla prima frase) o "niente". Come usarlo: `regole/gancio.md`.
- `durata`: secondi massimi. Se il tagliato è più lungo, proponi all'utente le frasi da togliere prima di tagliarle.
- `punti`: [{"quando": parole dette, "effetto": chiave, "testo": scritta}] = in quel punto esattamente quell'effetto
  (trova le parole in `parole.json`); se il testo è vuoto usa le parole dette. È un obbligo, non spostarlo.
- `testo_fisso`: una targhetta in alto per tutto il reel (elemento `targhetta`).
- `note`: richieste libere dell'utente per i suoi reel: valgono più delle altre scelte.

## Effetti
Effetti (motion graphics del motore grafica): catalogo in `strumenti/effetti.py`. Ogni
stile ha i suoi pochi effetti accesi (stile.json "effetti"); nella pagina l'utente accende quelli che gli piacciono
(scelte.json "effetti"), ma valgono solo con il reparto «Crea il tuo» (o senza reparto). Nel piano usa SOLO gli effetti accesi, e solo dove c'entrano con la frase detta (lo stile.md
dice quando): grafica.py salta gli altri con una NOTA. Gli effetti che l'utente ha acceso nella pagina vincono sempre
sullo stile: anche se lo stile.md dice "niente grafiche" (Talking head), se scelte.json "effetti" ne ha di accesi li
metti nel reel, pochi (uno ogni 6-10 secondi) e sulle frasi giuste. Se nessuno c'entra con quello che dice, nel
riepilogo finale di' in una riga quali hai saltato e perché: l'utente deve sapere che li hai visti.
Dove stanno e come si scrivono gli effetti: `regole/effetti.md`.

## Tasto Segui, velocità, transizioni
Tasto Segui ("segui"): solo su una frase che invita a seguire, e solo se c'è `DATI/profilo.json` ({"nome": nome
Instagram, "sotto": riga sotto, "foto": "profilo.jpg"} con la foto in DATI); se manca, chiedi una volta il link del
profilo Instagram, prendi foto e nome dalla pagina pubblica e salvali lì.
Velocità: ogni reel finito va il 5% più veloce (comune.VELOCITA); nella pagina l'utente sceglie Normale, Svelta o
Veloce, e `rendi.py` la usa da solo. Per un reel diverso: "velocita" nel piano (1 = com'è girato).
Transizioni (stili del motore grafica): nel piano scrivi "transizioni": [secondi], SOLO sui cambi di argomento (2-3 in
un minuto, nella pausa prima della parte nuova). Il tipo (sfumatura di luce, bande, taglio netto) è quello dello stile
o quello scelto nella pagina: tu scrivi solo i secondi.
