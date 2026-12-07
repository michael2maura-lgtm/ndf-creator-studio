# Primo avvio, cartelle, icona e problemi del computer

Si legge quando il controllo stampa `LEGGI: regole/primo-avvio.md` (primo avvio da fare, disco pieno, iCloud) o
quando il cliente dice "cambia le cartelle", "rifai il primo avvio", "non trovo le cartelle", "non vedo l'icona".
PY, STUDIO, DATI e CASA sono quelli di SKILL.md.

## Primo avvio (una volta sola)
Si fa UNA volta, quando il controllo dice `STATO primo avvio: DA FARE`. Poi non torna più da solo: solo se il cliente
dice "rifai il primo avvio" o "cambia le cartelle".
Ordine deciso da Michael (2026-12-03): **il brand è la prima cosa**, appena installato lo studio.
1. Se non è già partito, lancia `PY "STUDIO/strumenti/scarica.py"` in sottofondo, con la frase dei GB di SKILL.md
   (Passo 0): intanto si fa il brand.
2. Di': "Benvenuto in NDF Creator Studio. Per prima cosa facciamo il tuo brand, così ogni video esce con i tuoi
   colori. Succede solo questa volta."
3. Il brand in chat, tutto: `regole/brand.md`. Se `DATI/profilo.json` ha già il colore (brand fatto e primo avvio
   lasciato a metà), salta questo passo.
4. Poi le cartelle, **senza domande** (Michael 2026-12-03: cartelle di serie, si
   cambiano solo se il cliente lo chiede): `PY "STUDIO/strumenti/primo_avvio.py"`. Crea le cartelle di serie, le
   scrive in `CASA/config.json`, mette sulla Scrivania il collegamento alle cartelle ("NDF Creator Studio - Video") e
   apre la cartella delle clip. Se il cliente aveva già detto dove vuole le cartelle, usa
   `--clip "<cartella>" --finiti "<cartella>"`.
5. Poi, in UN messaggio, le cartelle e il primo video: "Ti ho aperto la cartella **1 - Clip da montare**: metti lì
   il video (o trascinalo qui in chat) e dimmi: monta il video. I video finiti li trovi in **2 - Video finiti**.
   Tutte e due le trovi anche sulla Scrivania, in NDF Creator Studio - Video. Dentro le clip c'è anche la cartella
   **VSL**: quando vorrai il video di vendita lungo, il girato e i materiali vanno lì."

Rifare il primo avvio ("cambia le cartelle"): mostra in due righe le cartelle di adesso e cambia solo quello che
chiede, con `primo_avvio.py --clip/--finiti`. Mai cancellare stili, scelte o cartelle.

## Cartelle e icona sulla Scrivania
- "Non trovo le cartelle" o "rimettimi le cartelle sulla Scrivania": `PY STUDIO/strumenti/collegamento.py --rifai` e
  di' dove l'ha messo (la riga COLLEGAMENTO). Le cartelle vere restano in `CASA/config.json` (clip, finiti): non
  spostarle.
- Icona sulla scrivania "NDF Creator Studio" (doppio clic, si apre la pagina dall'ultima versione): la crea
  l'installazione e il controllo la rimette da solo se manca. "Non vedo l'icona sul desktop" o "rifai l'icona":
  `PY STUDIO/strumenti/icona.py` e di' dove l'ha messa (la riga ICONA); se ancora non la vede, la pagina si apre
  comunque con "apri la pagina". Se chiede solo l'icona, lancia `icona.py` in silenzio.

## Disco pieno e iCloud (Mac)
Chi ha ancora i file in Documenti (prima del passaggio alla casa nuova) può vedere queste righe:
- `ICLOUD OK` → niente da dire.
- `ICLOUD BLOCCATO` → di' di aprire il Finder, Documenti, clic destro su NDFCreatorStudio, "Mantieni scaricato", e di
  controllare internet.
- `DISCO PIENO` (meno di 8 GB liberi: il video può non riuscire a uscire) → `PY STUDIO/strumenti/pulisci.py controlla`;
  se dice SI POSSONO LIBERARE, chiedi UNA volta: "Il disco è quasi pieno: posso liberare <GB> GB togliendo i file di
  lavoro dei video già finiti? I video finiti, le copertine e le didascalie restano." Con un sì `pulisci.py libera` e
  di' quanto hai liberato; con un no vai avanti. Se lo spazio resta sotto 8 GB (o NIENTE DA LIBERARE), di' in parole
  semplici di liberarne: svuotare il Cestino, togliere video vecchi da Download; su Mac  › Impostazioni di Sistema ›
  Generali › Spazio. Mai cancellare niente senza il sì.
