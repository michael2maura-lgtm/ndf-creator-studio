# Stile Lavagna

Il format per spiegare un metodo (Michael, 2026-11-30): la lavagna scura e calda nella metà alta, sotto la persona nel
suo video (niente scontorno, niente attese). Tutto si scrive a mano col gesso mentre la persona parla. Metodo visto
nella Lavagna di Editing AI, colori e codice nostri. Motore: strumenti/grafica.py con `"layout": "lavagna"`, pezzi in
`strumenti/effetti_lavagna.py`. Regola di fondo: **una lavagna spiega una cosa sola**.

## Quando si usa
Come si fa, un metodo, passi, errori, causa ed effetto. Se nel video non c'è niente da disegnare (un racconto, uno
sfogo), di' al cliente in una riga che va meglio Talking head.

## Aspetto (lo fa da solo)
- Lavagna in alto, la cima della testa appena sotto. Niente sottotitoli: le parole le porta la lavagna.
- Gesso crema; l'accento del brand come gesso pastello; ✗ rosa, ✓ verde chiaro.
- Le scritte si scrivono da sinistra a destra quando la persona le dice; i tratti si disegnano; alla fine di ogni
  lavagna passa il cancellino.

## Il piano
- `"stile": "lavagna"`. Lavagne una dopo l'altra, attaccate, che coprono tutto il video (niente buchi oltre 5 s).
- La prima è sempre `"schema": "gancio"` (dal secondo 0): `"titolo"` 2-3 parole dette, `"sotto"` facoltativo.
- Poi uno schema per lavagna, scelto da **come sono legate le cose dette**:
  - `elenco`: 2-4 cose dello stesso tipo (errori, vantaggi), con ✗ o ✓;
  - `causa`: una cosa che porta a 1-3 conseguenze (`"causa"` più `"voci"`);
  - `passi`: 2-4 passaggi in ordine che salgono a scala ("prima… poi… alla fine");
  - `processo`: 2-3 cose in fila con le frecce (da → a → risultato).
  Non lo stesso schema due volte di fila, se si può.
- Ogni voce: il testo **detto, accorciato** (1-4 parole), con il suo `"t"` da parole.json. `"chiusa"` facoltativa: la
  frase che chiude la lavagna ("la svolta!").
- Mai numeri, risultati o parole che la persona non dice.
