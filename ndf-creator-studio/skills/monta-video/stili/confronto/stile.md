# Stile Confronto

Il format "contro" (Michael, 2026-11-30): due lati fissi per tutto il video e le righe che li mettono a confronto con la
✓ e la ✗. Il prima e dopo è un caso di questo. Non è il formato a verdetto ("la banana fa bene o fa male?").
Metodo preso dal Confronto di Editing AI e rispettato, grafica e codice nostri. Motore: strumenti/grafica.py con
`"layout": "confronto"`, pezzi in `strumenti/effetti_confronto.py`. Prova approvata: reel-5270 (Michael, PRIMA / CON CLAUDE).

## Quando si usa
- Solo se nel video ci sono **due lati veri**: prima e dopo, sbagliato e giusto, da solo e con un metodo, un modo e
  l'altro. Se non ci sono, **non montarlo**: di' al cliente in una riga che per questo video va meglio Talking head e
  chiedi se lo monti lì.
- **Prima di montare di' quanto ci vuole:** la persona si scontorna su tutto il video, circa mezzo minuto per ogni
  secondo su un Mac M1 (costruisci.py stampa CONFRONTO con i minuti). Su un computer lento chiedi se va bene aspettare.

## Aspetto (lo fa da solo, non va scritto nel piano)
- Lo schermo diviso in due metà verticali per tutto il video, una linea chiara in mezzo. Il lato che vince (quello
  con più ✓) è nel colore del brand, l'altro è blu (#197797), o la tinta opposta se il brand è già un blu.
- La persona scontornata al centro, a cavallo della linea, un po' più piccola, con i lati sfumati e l'ombra.
- I sottotitoli scelti nella pagina, sempre **sopra la testa**; la parola chiave su un'etichetta chiara.
- Niente musica di serie, niente transizioni. Un "pop" quando entra una cella.

## Il piano
- `"stile": "confronto"`.
- Un elemento `{"tipo": "confronto", "da": 0.05, "colonne": ["PRIMA", "DOPO"]}`: i nomi dei due lati, dal secondo 0
  (sono il gancio). Due o tre parole ciascuno, in maiuscolo, presi da quello che dice la persona ("PRIMA" / "CON
  CLAUDE", "DA SOLO" / "CON IL METODO", "SBAGLIATO" / "GIUSTO"). Il primo è il lato sinistro.
- Fino a 4 righe `{"tipo": "riga", "da": <secondo>, "voce": "TEMPO", "sx": {"testo": "Un sacco di tempo", "segno": "no",
  "t": 7.0}, "dx": {"testo": "10 minuti", "segno": "si", "t": 38.68}}`:
  - `voce`: di cosa parla la riga, una parola (TEMPO, SOLDI, RISULTATI);
  - `sx` e `dx`: la frase di ogni lato, **accorciata ma detta dalla persona** (2-5 parole), con `t` = il secondo in
    cui la dice (dalle parole di parole.json). Un lato può mancare se la persona ne dice solo uno;
  - `segno`: "si" (✓) o "no" (✗); `da`: il primo dei due `t`, meno un decimo.
  - Mai numeri, prezzi o risultati che la persona non dice. Una frase non detta solo se la chiede il cliente.
- `parole_chiave` per i sottotitoli come sempre; zoom sui tagli come Talking head.
- Gli effetti scelti nella pagina valgono anche qui, ma pochi: lo spazio sopra la testa è delle righe.
