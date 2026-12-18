"""Motore "grafica": reel con motion graphics sopra la persona (stili con "motore": "grafica" nello stile.json).
Scritte che si decodificano, targhette che entrano in lista, parola gigante su targa inclinata, bande di transizione,
la persona dentro una cornice luminosa o un telefono, contatore, messaggio scritto lettera per lettera, barra di
passi con spunte, mirino REC in apertura, finale scuro con bottone. Colori, font e suoni vengono dallo stile.

piano.json (lo scrive Claude, tempi in secondi del video TAGLIATO):
{"stile": "pulito",
 "correzioni": {...}, "aggiungi": [...],                  come nel motore normale (costruisci.py)
 "parole_chiave": ["domande", "15", "info"],              nei sottotitoli finiscono su una targhetta col colore d'accento
 "musica": true,                     oppure un brano diverso da quello dello stile: "rilassante-natura.mp3" (DATI/musica)
 "musica_sotto": 30,                 musica più bassa: dB sotto la voce (di serie 20)
 "transizione_vol": 0.05,           suono della sfumatura leggerissimo (0 = nessun suono)
 "colori": {"accento": "#C9A13B", "accento_luce": "#E8C766"},   colori solo per questo video (qui: oro)
 "apertura": {"sopra": "PUBBLICHI", "targa": "A CASO?", "a": 2.0},     titolo d'apertura sul petto + mirino REC
 "elementi": [
   {"tipo": "titolo", "da": 45.3, "a": 50.1, "sopra": "LE STESSE", "targa": "DOMANDE", "sotto": "PRIMA DI DECIDERE", "sotto_da": 48.6},
   {"tipo": "gigante", "da": 6.6, "a": 9.6, "testo": "PIÙ SEMPLICE.", "sotto": "C'È UN MODO MIGLIORE"},
   {"tipo": "targhette", "a": 29.25, "voci": [["①", "STORIE INSTAGRAM", 23.0], ["?", "ADESIVO DOMANDE", 28.1]]},
   {"tipo": "contatore", "da": 17.3, "a": 20.8, "numero": 15, "conta": 17.66, "prima": ["TI DARÀ", "DOMANDE"],
    "dopo": ["I TUOI PROSSIMI", "CONTENUTI"], "dopo_da": 19.8},
   {"tipo": "cornice", "da": 9.65, "a": 17.1, "titoli": [["APRI", "CHATGPT", 9.75]],
    "chat": {"etichetta": "CHATGPT", "testo": "Quali sono...", "da": 11.76, "a": 15.2},
    "passi": [["DOMANDE", 57.24], ["CONTENUTI", 61.84]]},           chat e passi: facoltativi, uno dei due
   {"tipo": "telefono", "da": 29.3, "a": 37.9, "titoli": [["SECONDA COSA", "UN REEL", 29.4], ["ALMENO", "60 SECONDI", 33.0]]},
   con il ritaglio della persona (lento: mezzo minuto per secondo, solo sul pezzo che serve):
   {"tipo": "dietro", "da": 8.08, "parola": "SEMPLICE", "a": 9.6},     parola dietro la testa (da 0 = gancio)
   {"tipo": "adesivo", "quando": 19.85, "a": 23.0, "note": [["15 contenuti", 20.3], ["*in 5 minuti*", 21.0]]},
   {"tipo": "schermo", "da": 9.75, "a": 15.3, "file": "ragazza-computer.mp4", "lato": "destra"},
   {"tipo": "luce", "da": 15.5, "a": 19.6, "parole": [["Il tuo settore", 16.16], ["15 domande", 17.66]]},
   senza ritaglio:
   {"tipo": "commento", "da": 64.6, "parola": "INFO", "scrivi": 65.24, "risposta": "Te lo invio in direct",
    "risposta_da": 66.5, "chip": "Il metodo"},                                      il commento che si scrive
   {"tipo": "numero", "da": 17.66, "a": 20.8, "numero": "15", "righe": [["DOMANDE", 18.1], ["CONTENUTI", 19.8]], "sopra": "ogni giorno"},
   {"tipo": "etichette", "quando": 43.5, "a": 45.3, "voci": [["solo contenuti?", 43.78], ["solo post?", 44.72]]},
   {"tipo": "neon", "da": 7.0, "quando": 8.08, "a": 9.6, "testo": "più semplice"},  insegna sul muro (con ritaglio)
   {"tipo": "percorso", "da": 55.9, "a": 64.6, "etichetta": "IL MIO METODO", "titolo": "dalle domande ai contatti",
    "passi": [["domande", 57.24], ["contenuti", 61.84], ["+ contatti", 62.58, "stessa riga"]]},
   {"tipo": "checklist", "da": 22.6, "a": 37.9, "titolo": "Tutto quello che serve",
    "voci": [["Domande nelle storie", 23.5], ["Un reel per domanda", 30.9], ["Risposta semplice", 35.3]]},
   {"tipo": "contachilometri", "da": 17.4, "a": 21.8, "numeri": [{"valore": "15", "etichetta": "DOMANDE", "da": 17.66},
    {"valore": "15", "etichetta": "CONTENUTI", "sotto": "pronti", "da": 19.8}]},
   {"tipo": "pillole", "a": 47.2, "voci": [["contenuti", 43.78], ["post", 44.72]]},
   {"tipo": "prompt", "da": 58.0, "a": 63.6, "testo": "trasforma i contenuti in contatti", "scrivi_da": 61.0, "scrivi_a": 63.0},
   {"tipo": "telefono3d", "da": 9.6, "a": 17.1, "app": "ChatGPT", "messaggi": [["Quali sono le domande...", 11.76, "io"]],
    "scheda": {"etichetta": "Risposta", "titolo": "15 domande pronte", "bottone": "Copia", "da": 14.5}, "tocco": 16.2, "fatto": "Copiato"},
   {"tipo": "bianconero", "da": 28.9, "a": 30.9},
   {"tipo": "popup", "da": 9.8, "a": 12.4, "app": "ChatGPT", "testo": "Quali sono le domande più comuni?", "icona": "chat"},
   "versione": "semplice" nel piano o nello stile (Talking head): sfumatura come passaggio, niente mirino, poche grafiche.                    in bianco e nero, i colori tornano con un lampo
   {"tipo": "targhetta", "da": 2.0, "riga1": "Il metodo NDF", "riga2": "spiegato semplice"},   fissa in alto fino alla fine
   {"tipo": "barrate", "da": 6.8, "barra": 9.2, "a": 11.5, "icone": ["forbici", "pellicola", "timeline"]},  "senza..."
   {"tipo": "orbita", "da": 50.0, "a": 55.8},                     con ritaglio: copertine dei reel già montati
   {"tipo": "zoom", "mosse": [[0.3, 2.4, 1.18, "lento"], [3.6, 3.9, 1.45, "scatto"], [4.9, 5.2, 1.0, "fuori"]]}],
 "finale_da": 64.75, "finale_sopra": "TE LO INVIO IN DIRECT", "finale_testo": "COMMENTA", "finale_bottone": "INFO"}

 "transizioni": [14.6, 40.7],     cambi di argomento: la transizione dello stile (sfumatura, bande o niente)
 "apertura": {"box": "Il format che fa crescere i profili", "a": 4.0},   in alternativa al titolo NDF: riquadro bianco
stile.json può avere "mirino": false, "finale": false, "transizione": "sfumatura" | "bande" | "taglio".

Regole: un "gigante" porta da solo le bande all'entrata e all'uscita; cornice e telefono entrano con un vortice.
I sottotitoli (1-3 parole) spariscono da soli sotto titoli, targhette, contatore, scene scure e finale.
Testi dei titoli: 1-3 parole, quelle dette. "titoli" di cornice e telefono: [sopra, targa, da], ognuno fino al successivo.
"""
import hashlib
import html
import json
import math
import os
import re
import shutil
import subprocess

import effetti
import effetti_nuovi
import effetti_scena
import effetti_carte
import effetti_parole
import effetti_liste
import effetti_sfondi
import effetti_confronto
import effetti_domanda
import effetti_lavagna
import effetti_colonne
FORMATI = {"confronto": effetti_confronto, "domanda": effetti_domanda, "lavagna": effetti_lavagna,
           "colonne": effetti_colonne}   # i format con un layout tutto loro
import effetti_sopra
import effetti_chiaro
import effetti_piu
import effetti_testimonianza
import scena_libera   # la scena creata sul momento dal testo (05/12/2026)
import sottotitoli
import ritocchi
import suoni_reel
import comune  # noqa: E402
from comune import DATI, FFMPEG, STUDIO, durata, girato, leggi, trova

GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"
MIRINO_FINO = 6.2  # il mirino REC solo in apertura: per tutto il reel stanca


# schermo diviso: colori delle schede e delle righe, icone a linea (disegnate qui, 64x64)
_L = 'fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"'
ICONE = {
    "ufficio": f'<rect x="12" y="20" width="40" height="32" rx="4" {_L}/><path d="M24 20v-6h16v6M12 34h40" {_L}/>',
    "fabbrica": f'<path d="M8 54V30l14 8v-8l14 8v-8l14 8V14h6v40z" {_L}/>',
    "persone": f'<circle cx="24" cy="22" r="8" {_L}/><circle cx="44" cy="24" r="6" {_L}/><path d="M10 52c0-9 6-15 14-15s14 6 14 15M38 50c0-7 3-12 8-12s8 5 8 12" {_L}/>',
    "telefono": f'<rect x="20" y="8" width="24" height="48" rx="5" {_L}/><path d="M29 49h6" {_L}/>',
    "tazza": f'<path d="M12 22h32v14a14 14 0 0 1-14 14h-4a14 14 0 0 1-14-14z M44 26h4a7 7 0 0 1 0 14h-5" {_L}/>',
    "spunta": f'<circle cx="32" cy="32" r="22" {_L}/><path d="M22 33l7 7 14-15" {_L}/>',
    "soldi": f'<rect x="8" y="18" width="48" height="28" rx="4" {_L}/><circle cx="32" cy="32" r="7" {_L}/>',
    "porta": f'<path d="M16 56V8h26v48M42 12l10 4v40l-10-4" {_L}/><circle cx="36" cy="33" r="1.5" fill="currentColor"/>',
    "crescita": f'<path d="M8 50l16-16 10 10 22-22M42 22h14v14" {_L}/>',
    "cervello": f'<path d="M24 12a9 9 0 0 0-9 9 9 9 0 0 0-5 15 9 9 0 0 0 9 14h5V12zM40 12a9 9 0 0 1 9 9 9 9 0 0 1 5 15 9 9 0 0 1-9 14h-5V12z" {_L}/>',
    "stella": f'<path d="M32 8l7 16 17 2-13 11 4 17-15-9-15 9 4-17L8 26l17-2z" {_L}/>',
    # programmi da barrare (disegni nostri, mai i loghi veri)
    "forbici": f'<circle cx="18" cy="46" r="8" {_L}/><circle cx="46" cy="46" r="8" {_L}/><path d="M23 40L48 10M41 40L16 10" {_L}/>',
    "pellicola": f'<rect x="10" y="12" width="44" height="40" rx="4" {_L}/><path d="M20 12v40M44 12v40M10 24h10M10 40h10M44 24h10M44 40h10" {_L}/>',
    "timeline": f'<path d="M10 18h28M18 32h36M10 46h22" stroke-width="7" stroke-linecap="round" stroke="currentColor"/>',
    "play": f'<rect x="8" y="12" width="48" height="40" rx="8" {_L}/><path d="M27 23v18l15-9z" fill="currentColor"/>',
    # stellina di Claude: raggi di lunghezza diversa attorno al centro (per i video di chi usa Claude, non nel prodotto)
    "claude": "".join(f'<path d="M{32 + 2 * math.cos(math.radians(g)):.1f} {32 + 2 * math.sin(math.radians(g)):.1f}'
                      f'L{32 + r * math.cos(math.radians(g)):.1f} {32 + r * math.sin(math.radians(g)):.1f}" stroke="currentColor" '
                      f'stroke-width="7.5" stroke-linecap="round"/>' for g, r in zip(range(-90, 270, 30), [31, 25, 30, 26, 31, 24, 30, 27, 31, 25, 29, 26])),
}
LOGHI = {"claude": ("#D97757", "#FFFFFF")}
# loghi delle app nei pop-up (disegnati qui, nel loro colore), scelti dal nome dell'app: solo per i video dell'utente
LOGHI_APP = {
    "chatgpt": ("#0F0F0F", '<rect x="21" y="9" width="22" height="34" rx="11" transform="rotate(0 32 32)" fill="none" stroke="#fff" stroke-width="4.2"/><rect x="21" y="9" width="22" height="34" rx="11" transform="rotate(60 32 32)" fill="none" stroke="#fff" stroke-width="4.2"/><rect x="21" y="9" width="22" height="34" rx="11" transform="rotate(120 32 32)" fill="none" stroke="#fff" stroke-width="4.2"/><rect x="21" y="9" width="22" height="34" rx="11" transform="rotate(180 32 32)" fill="none" stroke="#fff" stroke-width="4.2"/><rect x="21" y="9" width="22" height="34" rx="11" transform="rotate(240 32 32)" fill="none" stroke="#fff" stroke-width="4.2"/><rect x="21" y="9" width="22" height="34" rx="11" transform="rotate(300 32 32)" fill="none" stroke="#fff" stroke-width="4.2"/>'),
    "instagram": ("radial-gradient(circle at 30% 107%,#fdf497 0%,#fd5949 45%,#d6249f 60%,#285AEB 90%)",
                  '<rect x="12" y="12" width="40" height="40" rx="12" fill="none" stroke="#fff" stroke-width="4.5"/>'
                  '<circle cx="32" cy="32" r="9.5" fill="none" stroke="#fff" stroke-width="4.5"/><circle cx="44" cy="20" r="3" fill="#fff"/>'),
    "claude": ("#D97757", "".join(f'<path d="M{32 + 2 * math.cos(math.radians(g)):.1f} {32 + 2 * math.sin(math.radians(g)):.1f}'
                                   f'L{32 + r * math.cos(math.radians(g)):.1f} {32 + r * math.sin(math.radians(g)):.1f}" stroke="#fff" '
                                   f'stroke-width="6" stroke-linecap="round"/>' for g, r in zip(range(-90, 270, 30), [24, 19, 23, 20, 24, 18, 23, 21, 24, 19, 22, 20]))),
    "whatsapp": ("#25D366", '<path d="M32 12a20 20 0 0 0-17 30l-3 10 10-3a20 20 0 1 0 10-37z" fill="none" stroke="#fff" stroke-width="4"/>'),
}   # riquadro e segno coi colori dell'app, invece di quelli a giro

PANNELLO = {  # colori dello schermo diviso; uno stile li cambia con "pannello" in stile.json
    "acc": "#FF3DB4", "acc_rgb": "255,61,180", "viola_rgb": "122,92,255", "blu_rgb": "63,123,255",
    "fondo_alto": "#0E0C22", "fondo": "#0A0918", "vetro_rgb": "24,22,48", "fondo_pieno": "#191536",
    "verde": "#34E89E", "verde_rgb": "52,232,158", "cta_rgb": "14,22,24", "x": "#FF3D5E",
    "chiaro1": "#F7F5FC", "chiaro2": "#EEEAF8", "chiaro3": "#F3E3F2", "griglia_rgb": "214,120,200", "testo_chiaro": "#16142C",
    "schede": ["linear-gradient(160deg,#B44BFF,#FF3DB4 70%,#FF8A5C)", "linear-gradient(160deg,#3FB8FF,#7A5CFF 60%,#C44BFF)",
               "linear-gradient(160deg,#2FE0C6,#3F7BFF 75%)", "linear-gradient(160deg,#FFB547,#FF3DB4)"],
    "righe": ["#7A5CFF", "#FF3DB4", "#FF8A3D", "#3F7BFF", "#2FE0C6"],
}




# effetti che non ondeggiano: a tutto schermo, legati al muro o alla persona, o che si muovono già da soli
SENZA_RESPIRO = {"foglietto", "schermo_diviso", "esci_riquadro", "luce_spenta", "vetro_rotto", "vertigine", "parola_vetro", "scena", "pannello", "zoom", "bianconero", "luce", "dietro", "numero_dietro", "schermo", "prima_dopo", "percorso", "gigante",
                 "cornice", "telefono", "telefono3d", "orbita", "muro", "grafico", "app", "pallini", "cartellini", "rivista",
                 "scorri", "immagini", "fondale", "mosaico", "carosello", "dentro", "sfocato", "raggi", "collage", "reel",
                 "fondo", "numeri", "nastro", "adesivo",
                 "barra", "scontrino", "carrello", "sondaggio", "voto", "top", "citazione",   # queste ondeggiano già da sole
                 "libera",   # la scena libera fa respirare i suoi pezzi da sola
                 "cartello_alto",   # il titolo del gancio sta fermo, come un titolo di giornale
                 "broll"}    # a tutto schermo: dentro il contenitore prendeva l'altezza del lampo e copriva sottotitoli e scritte
JS_RESPIRO = """document.querySelectorAll('.resp').forEach(w => {
  const da = +w.dataset.da, a = +w.dataset.a, R = w.getBoundingClientRect(), k = R.width / 1080 || 1;
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9, z = 0, pieno = false;
  // tutti i pezzi dentro, non solo i primi: spesso il primo è un contenitore vuoto e i pezzi veri stanno sotto
  for (const c of w.querySelectorAll('*')) {
    const st = getComputedStyle(c), q = c.getBoundingClientRect(), zz = parseInt(st.zIndex) || 0;
    z = Math.max(z, zz);
    if (c.closest('svg') && c.tagName.toLowerCase() !== 'svg') continue;
    const L = (q.left - R.left) / k, T = (q.top - R.top) / k, W = q.width / k, H = q.height / k;
    if (W >= 1000 && H >= 1700) { pieno = true; continue; }
    if (W < 2 || H < 2) continue;
    x0 = Math.min(x0, L); y0 = Math.min(y0, T); x1 = Math.max(x1, L + W); y1 = Math.max(y1, T + H);
  }
  w.style.zIndex = Math.max(z, 1);   // il contenitore sta alto quanto il pezzo più alto: niente finisce dietro la persona
  const T = a - 0.3 - (da + 0.45);   // il tempo in cui resta fermo sullo schermo: lo riempie tutto, con giri interi
  if (pieno || x1 < x0 || T < 0.8) return;
  const volte = Math.max(1, Math.round(T / 2.6)), giro = T / (2 * volte);
  tl.set(w, {transformOrigin: ((x0 + x1) / 2) + "px " + ((y0 + y1) / 2) + "px"}, 0);
  tl.fromTo(w, {x: 0, y: 0, rotation: 0}, {keyframes: [
    {x: 12, y: -8, rotation: 1.4, duration: giro / 2, ease: "sine.inOut"},
    {x: -12, y: 6, rotation: -1.4, duration: giro, ease: "sine.inOut"},
    {x: 0, y: 0, rotation: 0, duration: giro / 2, ease: "sine.inOut"}], repeat: volte - 1, immediateRender: false}, da + 0.45);
});"""

TEMPI_LUNGHI = {"zoom", "targhetta", "bianconero", "luce", "schermo", "fondo", "dentro", "sfocato", "pannello", "scena",
                "telefono", "percorso", "colore", "libera"}   # stati d'animo, sfondi e scene: durano quanto il pezzo, non sono schede


def accorcia(e):
    """Un effetto non resta mai fermo a lungo sullo schermo: dura al massimo 4 s, oppure fino all'ultima cosa che
    succede dentro (l'ultima voce, il tocco, il totale) più 0,9 s; mai meno di 1,6 s. Più a lungo sembra una foto."""
    if e.get("tipo") in TEMPI_LUNGHI or not isinstance(e.get("da"), (int, float)) or not isinstance(e.get("a"), (int, float)):
        return
    if any(e.get("tipo") in m.TIPI for m in FORMATI.values()):   # i pezzi di un format durano quanto dice il piano
        return
    da, tempi = e["da"], []

    def cerca(x):
        if isinstance(x, (int, float)) and not isinstance(x, bool):
            tempi.append(float(x))
        elif isinstance(x, (list, tuple)):
            for y in x:
                cerca(y)
        elif isinstance(x, dict):
            for y in x.values():
                cerca(y)
    for k, v in e.items():
        if k in ("quando", "tocco") or isinstance(v, (list, dict)):
            cerca(v)
    dentro = [t for t in tempi if da < t < e["a"]]
    tetto = max(da + 4.0, (max(dentro) + 0.9) if dentro else 0, da + 1.6)
    if e["a"] > tetto:
        e["a"] = round(tetto, 3)


def _primo_tempo(voci):
    """Il primo secondo dentro le voci di un effetto senza "da" (pillole, tessere, pila, etichette)."""
    tempi = []
    def cerca(x):
        if isinstance(x, (int, float)) and not isinstance(x, bool):
            tempi.append(float(x))
        elif isinstance(x, (list, tuple)):
            for y in x:
                cerca(y)
        elif isinstance(x, dict):
            for k in ("quando", "da", "t"):
                if k in x:
                    cerca(x[k])
    cerca(voci or [])
    return min(tempi) if tempi else None


def _rgb(hexa):
    h = hexa.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _luce(rgb):   # luminanza relativa (WCAG)
    v = [c / 255 for c in rgb]
    v = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def _tinta(rgb):   # (tinta in gradi, saturazione 0-1)
    r, g, b = [c / 255 for c in rgb]
    mx, mn = max(r, g, b), min(r, g, b)
    if mx == mn:
        return 0.0, 0.0
    d = mx - mn
    t = ((g - b) / d) % 6 if mx == r else (b - r) / d + 2 if mx == g else (r - g) / d + 4
    return t * 60, d / mx


GIALLO = "#FFD84D"   # il secondo colore quando quello del brand non si legge sul video (08/12/2026)


def si_legge(colore, fondo):
    """True se un testo grande nel colore si stacca dal fondo (rgb): abbastanza contrasto e, se tutti e due sono
    colorati, tinte lontane (l'arancione sulla felpa rossa no)."""
    c, f = _rgb(colore), fondo
    l1, l2 = sorted((_luce(c), _luce(f)), reverse=True)
    if (l1 + 0.05) / (l2 + 0.05) < 2.4:
        return False
    (tc, sc), (tf, sf) = _tinta(c), _tinta(f)
    vicine = min(abs(tc - tf), 360 - abs(tc - tf)) < 45
    return not (vicine and sc > 0.35 and sf > 0.35)


def pannello_dal_colore(acc):
    """I colori dello schermo diviso ricavati da UN colore (quello del brand): schede, righe, griglia e bagliori nel
    colore, il fondo quasi nero appena tinto, le parti chiare color carta appena tinte."""
    r, g, b = (int(acc[i:i + 2], 16) for i in (1, 3, 5))

    def mix(c2, t):   # t = quanto c2 (0 = il colore, 1 = c2)
        return tuple(round(x + (y - x) * t) for x, y in zip((r, g, b), c2))

    hx = lambda c: "#%02X%02X%02X" % c
    rgb = lambda c: "%d,%d,%d" % c
    nero, bianco = (11, 10, 12), (255, 255, 255)
    chiaro, scuro, piu_scuro = mix(bianco, .35), mix(nero, .3), mix(nero, .55)
    return {"acc": acc, "acc_rgb": rgb((r, g, b)), "viola_rgb": rgb(chiaro), "blu_rgb": rgb(scuro),
            "fondo_alto": hx(mix(nero, .86)), "fondo": hx(mix(nero, .93)), "vetro_rgb": rgb(mix(nero, .84)),
            "fondo_pieno": hx(mix(nero, .8)), "verde": acc, "verde_rgb": rgb((r, g, b)), "cta_rgb": rgb(mix(nero, .9)),
            "chiaro1": "#F4F2EE", "chiaro2": "#ECE8E2", "chiaro3": hx(mix(bianco, .86)), "griglia_rgb": rgb((r, g, b)),
            "testo_chiaro": hx(mix(nero, .9)),
            "schede": [f"linear-gradient(160deg,{hx(chiaro)},{acc} 65%,{hx(scuro)})",
                       f"linear-gradient(160deg,{hx(piu_scuro)},{hx(scuro)} 60%,{acc})",
                       f"linear-gradient(160deg,{hx(mix(bianco, .65))},{hx(chiaro)} 70%,{acc})"],
            "righe": [acc, hx(mix(nero, .15)), hx(scuro), hx(mix(bianco, .15)), hx(piu_scuro)]}


CSS_APP = """
@font-face{font-family:'Instrument Serif R';src:url('assets/InstrumentSerif-Regular.ttf')}
@font-face{font-family:'Inter Tight';src:url('assets/InterTight.ttf');font-weight:100 900}
.ap{position:absolute;left:0;right:0;z-index:2;background:linear-gradient(#F8F5EF,#F2EEE6);overflow:hidden;
 box-shadow:0 18px 50px rgba(0,0,0,.35);font-family:'Inter Tight';color:#1C1A17;will-change:transform}
.ap-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top}
.ap-testa{position:absolute;top:236px;left:0;right:0;text-align:center;font-family:'Instrument Serif R';font-size:50px;color:#2A2622}
.ap-segno{font-style:normal;color:var(--acc);margin-right:14px}
.ap-ciao{position:absolute;top:318px;left:0;right:0;text-align:center;font-family:'Instrument Serif R';font-size:64px;color:#2A2622}
.ap-box{position:absolute;top:418px;left:70px;right:70px;min-height:170px;background:#fff;border-radius:34px;
 border:3px solid rgba(0,0,0,.08);box-shadow:0 10px 30px rgba(0,0,0,.08);padding:30px 36px 86px}
.ap-files{display:flex;gap:14px;margin-bottom:18px}
.ap-file{display:flex;align-items:center;gap:10px;padding:12px 18px;border-radius:16px;background:#F2EEE6;font-size:28px;font-weight:600;opacity:0}
.ap-file i{width:26px;height:32px;border-radius:5px;background:var(--acc);opacity:.85}
.ap-riga{font-size:38px;line-height:1.3;min-height:50px}
.ap-vuoto{color:#A39C92}
.ap-car{display:inline-block;width:3px;height:42px;background:var(--acc);vertical-align:-6px;margin-left:2px;opacity:0}
.ap-piede{position:absolute;left:36px;right:28px;bottom:22px;display:flex;justify-content:space-between;align-items:center}
.ap-piede i{font-style:normal;font-size:44px;color:#8C857B}
.ap-invia{width:62px;height:62px;border-radius:18px;background:#E7E1D7;color:#fff;font-size:36px;display:flex;align-items:center;justify-content:center}
.ap-mio{position:absolute;top:318px;right:70px;max-width:760px;padding:22px 32px;border-radius:30px;background:#E9E3D8;font-size:38px;opacity:0}
.ap-risp{position:absolute;top:410px;left:70px;right:70px;font-family:'Instrument Serif R';font-size:50px;opacity:0}
.ap-scheda{position:absolute;top:486px;left:70px;right:70px;background:#fff;border-radius:28px;padding:26px 34px 18px;
 box-shadow:0 10px 30px rgba(0,0,0,.1);opacity:0}
.ap-bar{height:10px;border-radius:5px;background:#ECE6DC;margin-bottom:16px;overflow:hidden}
.ap-bar i{display:block;height:100%;width:0;background:var(--acc)}
.ap-p{display:flex;align-items:center;gap:20px;font-size:34px;font-weight:600;padding:8px 0;opacity:0}
.ap-ico{position:relative;width:40px;height:40px;flex:none}
.ap-giro{position:absolute;left:2px;top:2px;width:36px;height:36px;border-radius:50%;border:4px solid #E3DCD1;border-top-color:var(--acc);box-sizing:border-box}
.ap-ok{width:40px;height:40px;border-radius:50%;background:#2FA36B;display:flex;align-items:center;justify-content:center;opacity:0;position:absolute;inset:0}
.ap-ok svg{width:26px;fill:none;stroke:#fff;stroke-width:3.5;stroke-linecap:round;stroke-linejoin:round}
.ap-tag{position:absolute;top:392px;right:56px;padding:8px 18px;background:#F4E06D;color:#1C1A17;font-weight:800;font-size:30px;
 transform:rotate(-3deg);opacity:0}
.ap-ris{position:absolute;z-index:28;width:232px;padding:14px;background:#fff;border-radius:22px;box-shadow:0 16px 40px rgba(0,0,0,.35);
 font-family:'Inter Tight';opacity:0}
.ap-ris-t{font-size:24px;font-weight:700;color:#1C1A17;margin:0 4px 10px}
.ap-ris-v{position:relative;border-radius:14px;overflow:hidden}
.ap-ris-v img{display:block;width:100%}
.ap-pronto{position:absolute;left:10px;top:10px;padding:6px 14px;border-radius:12px;background:#2FA36B;color:#fff;font-size:22px;font-weight:700}
"""


def css_riquadro(P):
    """Lo schermo diviso pulito (stile.json "riquadro": true): fondo chiaro uguale, scritte scure, cartoncini bianchi,
    il colore del marchio (P["acc"]) solo sui dettagli."""
    fondo, scuro, acc = P.get("chiaro1", "#F2F1EE"), P.get("testo_chiaro", "#141414"), P["acc"]
    return (f"html,body,#root{{background:{fondo}}}"
            f".pan{{z-index:1;height:1920px;background:{fondo};box-shadow:none}}.pan:after,.pan-luce{{display:none}}"
            f"#riq{{position:absolute;bottom:-60px;border-radius:46px;overflow:hidden;z-index:5;box-shadow:0 26px 60px rgba(0,0,0,.16)}}"
            f".pt-r,.pt-r.forte,.pt-r.corsivo,.pi,.pi svg,.pn,.pn-sopra,.ps-nome{{color:{scuro};text-shadow:none}}"
            f".pt-r.accento{{color:{acc};text-shadow:none}}.pn-lab{{color:{acc};padding-top:60px}}.pn-barre{{display:none}}"
            f".pl2{{background:#fff;border:none;box-shadow:0 16px 40px rgba(0,0,0,.09)}}.pl2-t{{color:rgba(0,0,0,.5)}}"
            f".pf{{background:#fff;border:2px solid rgba(0,0,0,.07);color:rgba(0,0,0,.45);box-shadow:0 12px 30px rgba(0,0,0,.07)}}"
            f".ps{{box-shadow:0 16px 36px rgba(0,0,0,.14)}}"
            f".pno-e{{position:absolute;left:0;right:0;text-align:center;font-weight:700;font-size:50px;color:{scuro};opacity:0}}"
            f".pno-e i{{display:block;font-style:normal;font-size:44px;line-height:1.3}}"
            f".pno-c{{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;display:flex;align-items:center;gap:22px;white-space:nowrap;"
            f"background:#fff;color:{scuro};font-weight:700;font-size:60px;padding:30px 46px;border-radius:30px;"
            f"box-shadow:0 16px 40px rgba(0,0,0,.10);opacity:0}}"
            f".pno-c svg{{width:64px;height:64px;color:{scuro}}}")

def css_forte(P, fam="Anton"):
    """Lo schermo diviso "forte" (stile.json "forte": true, con "riquadro": true): fondo scuro con raggi del colore
    d'accento, titoli stretti e grossi in maiuscolo con la parola importante su una fascia, la persona in una cornice
    arrotondata col bordo d'accento, una riga di sottotitoli tra la grafica e la cornice."""
    acc, rgb, sc = P["acc"], P["acc_rgb"], P.get("fondo", "#140E0A")
    raggi = (f"repeating-conic-gradient(from 0deg at 50% 34%,rgba({rgb},.13) 0deg 5deg,rgba(0,0,0,0) 5deg 14deg)")
    return (f"html,body,#root{{background:{sc}}}"
            f".pan{{z-index:1;height:1920px;box-shadow:none;background:radial-gradient(ellipse 75% 45% at 50% 34%,rgba(0,0,0,0),{sc} 92%),"
            f"{raggi},radial-gradient(ellipse 90% 60% at 50% 30%,rgba({rgb},.22),{sc} 80%)}}.pan:after,.pan-luce{{display:none}}"
            f"#riq{{bottom:34px;border:5px solid {acc};border-radius:40px;box-shadow:0 0 50px rgba({rgb},.35),0 20px 50px rgba(0,0,0,.6)}}"
            f".pt-r,.pt-r.forte,.pt-r.corsivo,.pt-r.accento{{font-family:'{fam}';font-weight:400;font-style:normal;font-size:112px;"
            f"letter-spacing:0;text-transform:uppercase;line-height:1.05;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.55)}}"
            f".pt-r.accento{{left:0;right:0;margin:0 auto;width:fit-content;background:{acc};padding:0 26px 6px;transform:rotate(-2deg);"
            f"box-shadow:0 10px 30px rgba(0,0,0,.45);text-shadow:none}}"
            f".pt-r.piccolo{{font-size:84px}}.pt-r.testa{{font-size:100px}}"
            f".pi,.pi svg,.pn,.pn-sopra,.ps-nome,.pno-e{{color:#fff}}.pn-lab{{color:{acc};padding-top:60px}}"
            f".pl2{{height:auto!important}}.pl2-t{{font-size:38px}}.pl2-r{{height:86px;font-size:44px}}.pf span{{font-size:20px;text-align:center;line-height:1.1}}"
            f".pl2{{background:rgba(20,14,10,.9);border:3px solid {acc};box-shadow:0 0 40px rgba({rgb},.25)}}.pl2-t{{color:rgba(255,255,255,.6)}}"
            f".pf{{background:rgba(20,14,10,.92);border:3px solid rgba(255,255,255,.18);color:rgba(255,255,255,.6);box-shadow:none}}"
            # telefoni con le anteprime
            f".ptel{{position:absolute;width:280px;height:500px;border-radius:34px;border:6px solid #1b1b1b;background:#000;overflow:hidden;opacity:0;"
            f"box-shadow:0 0 0 3px {acc},0 24px 50px rgba(0,0,0,.6)}}.ptel img{{width:100%;height:100%;object-fit:cover;display:block}}"
            f".ptel-n{{position:absolute;left:-30px;right:-30px;text-align:center;font-family:'{fam}';font-size:42px;color:#fff;text-transform:uppercase}}"
            # casella in cui si scrive
            f".psc{{position:absolute;left:80px;right:80px;height:136px;border-radius:70px;background:#fff;display:flex;align-items:center;"
            f"padding:0 20px 0 44px;opacity:0;box-shadow:0 0 0 4px {acc},0 20px 50px rgba(0,0,0,.5)}}"
            f".psc-t{{flex:1;font-family:'Poppins Bold';font-size:50px;color:#1a1a1a;white-space:nowrap;overflow:hidden}}"
            f".psc-t i{{display:inline-block;width:4px;height:52px;background:{acc};vertical-align:middle;margin-left:4px}}"
            f".psc-v{{color:#9a9a9a}}"
            f".psc-b{{width:96px;height:96px;border-radius:50%;background:#d8d8d8;color:#fff;display:flex;align-items:center;justify-content:center;"
            f"font-size:54px;font-weight:900}}"
            f".psc-ok{{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;background:#2FBF71;color:#fff;font-family:'{fam}';"
            f"font-size:52px;padding:8px 32px;border-radius:14px;transform:rotate(-2deg);opacity:0;text-transform:uppercase;box-shadow:0 10px 30px rgba(0,0,0,.4)}}"
            f".pfo{{position:absolute;border-radius:30px;overflow:hidden;opacity:0;border:5px solid {acc};"
            f"box-shadow:0 0 40px rgba({rgb},.35),0 24px 50px rgba(0,0,0,.6)}}.pfo img{{width:100%;height:100%;object-fit:cover;display:block}}"
            # prima / adesso
            f".pcf{{position:absolute;width:420px;height:400px;border-radius:34px;text-align:center;opacity:0;padding-top:46px;box-sizing:border-box}}"
            f".pcf-e{{font-family:'{fam}';font-size:52px;text-transform:uppercase}}"
            f".pcf-v{{font-family:'{fam}';font-size:150px;line-height:1.1;text-transform:uppercase}}"
            f".pcf.prima{{background:rgba(255,255,255,.07);border:3px solid rgba(255,255,255,.2);color:rgba(255,255,255,.75)}}"
            f".pcf.dopo{{background:{acc};color:#fff;box-shadow:0 0 60px rgba({rgb},.55)}}"
            f".pcf-x{{position:absolute;left:30px;right:30px;top:205px;height:14px;border-radius:7px;background:{P.get('x', '#D9342B')};"
            f"transform:rotate(-12deg) scaleX(0);transform-origin:0 50%}}")



def css_scene(stile):
    """Lo stile delle scene a tutto schermo (Reel.scena): serve qui e a costruisci.py, che le usa nello stile Scene."""
    c, ft, fm = stile["colori"], stile["font"]["titoli"], stile["font"]["mono"]
    acc, luce, scuro, banda = c["accento"], c["accento_luce"], c["scuro"], c["banda"]
    W = f"font-family:'{ft['famiglia']}';font-weight:{ft.get('peso', 900)};font-stretch:{ft.get('larghezza', 100)}%"
    M = f"font-family:'{fm['famiglia']}';font-weight:700"
    return f""".scn{{position:absolute;inset:0;z-index:37;opacity:0;overflow:hidden;
 background:radial-gradient(ellipse 90% 70% at 50% 40%,{banda} 0%,{scuro} 75%);color:#fff}}
.scn.carta{{background:#F2EEE6;color:{scuro};
 background-image:radial-gradient(rgba(0,0,0,.035) 1px,transparent 1.2px),radial-gradient(rgba(0,0,0,.025) 1px,transparent 1.2px);
 background-size:7px 7px,11px 11px;background-position:0 0,3px 5px}}
.sc-lab{{position:absolute;left:0;right:0;top:200px;text-align:center;{M};font-size:22px;letter-spacing:4px;color:{acc}}}
.sc-lab.sx{{left:90px;text-align:left}}
.sc-tit{{position:absolute;left:60px;right:60px;top:240px;text-align:center}}
.sc-r{{{W};font-size:84px;line-height:1.02;opacity:0}}
.sc-r.targa-sc{{display:inline-block;background:{acc};color:#fff;padding:2px 18px 6px;border-radius:8px;margin-top:6px}}
.bar{{position:absolute;border-radius:18px;background:linear-gradient(90deg,#C94A12 0%,{acc} 35%,{luce} 60%,{acc} 100%);
 box-shadow:0 4px 10px rgba(0,0,0,.25)}}
.bar.spenta{{background:rgba(255,255,255,.08);box-shadow:none}}
.bar-on{{position:absolute;inset:0;border-radius:inherit;opacity:0;background:linear-gradient(90deg,#C94A12 0%,{acc} 35%,{luce} 60%,{acc} 100%);
 box-shadow:0 4px 10px rgba(0,0,0,.25)}}
.carta .bar.spenta{{background:rgba(0,0,0,.08)}}
.sc-tel{{position:absolute;left:300px;top:480px;width:480px;height:900px;border:4px solid rgba(255,255,255,.45);border-radius:56px}}
.carta .sc-tel{{border-color:rgba(0,0,0,.35)}}
.sc-conta{{position:absolute;left:0;right:0;text-align:center;display:flex;align-items:baseline;justify-content:center;gap:14px}}
.sc-conta b{{{W};font-size:70px;color:{acc}}}
.sc-conta span{{{M};font-size:24px;letter-spacing:3px}}
.sc-timbro{{position:absolute;left:0;right:0;margin:0 auto;top:880px;transform-origin:50% 50%;width:max-content;padding:0 40px 10px;text-align:center;{W};font-size:120px;
 color:{scuro};background:{acc};border:8px solid {scuro};border-radius:22px;padding:0 0 10px;opacity:0;box-shadow:0 14px 40px rgba(0,0,0,.35)}}
.sc-timbro.sx{{left:90px;right:auto;margin:0;padding:0 34px 10px}}
.sc-num{{position:absolute;left:0;right:0;top:980px;text-align:center;opacity:0}}
.sc-num b{{display:block;{W};font-size:300px;line-height:1;color:{acc}}}
.sc-num span{{{W};font-size:70px}}
.sc-riga{{position:absolute;left:90px;right:60px;{W};font-size:118px;line-height:1;opacity:0;white-space:nowrap}}
.sc-barra{{position:absolute;left:-10px;top:52%;height:14px;width:calc(100% - 50px);max-width:520px;background:{acc};transform:scaleX(0);transform-origin:0 50%}}
.sc-play{{position:absolute;left:330px;top:560px;width:420px;height:780px;border-radius:50px;background:#fff;border:4px solid rgba(0,0,0,.12);
 box-shadow:0 20px 50px rgba(0,0,0,.18);overflow:hidden}}
.sc-pl{{position:absolute;left:34px;top:40px;{M};font-size:18px;letter-spacing:2px;color:rgba(0,0,0,.4)}}
.sc-tasto{{position:absolute;left:50%;top:50%;width:110px;height:110px;margin:-55px 0 0 -55px;border-radius:50%;background:{acc}}}
.sc-tasto:after{{content:"";position:absolute;left:44px;top:32px;border-left:34px solid #fff;border-top:23px solid transparent;border-bottom:23px solid transparent}}
.sc-pronto{{position:absolute;inset:0;background:{scuro};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;
 {W};font-size:56px;opacity:0}}
.sc-pronto b{{width:120px;height:120px;border-radius:50%;background:{acc};color:#fff;font-size:70px;display:flex;align-items:center;justify-content:center}}
.sc-pell{{position:absolute;left:0;right:0;top:820px;height:400px;background:#0b0b0b;overflow:hidden;
 border-top:28px dashed #0b0b0b;border-bottom:28px dashed #0b0b0b;
 background-image:repeating-linear-gradient(90deg,transparent 0 24px,rgba(255,255,255,.25) 24px 40px);background-size:100% 18px;background-repeat:repeat-x}}
.sc-film{{position:absolute;left:0;top:44px;display:flex;gap:30px}}
.sc-film img{{width:170px;height:302px;object-fit:cover;border-radius:8px}}
.sc-adesso-l{{position:absolute;left:538px;top:790px;width:5px;height:460px;background:{acc}}}
.sc-adesso{{position:absolute;left:50%;top:1280px;transform:translateX(-50%);background:{acc};color:#fff;{M};font-size:28px;letter-spacing:3px;
 padding:10px 26px;border-radius:30px;opacity:0}}
"""


# il numero che conta (scene "riempi"): serve qui e a costruisci.py
JS_CONTA = """function contaCon(sel, segno, da_n, a_n, da, dur) {
  const el = document.querySelector(sel); const o = {v: da_n};
  tl.to(o, {v: a_n, duration: dur, ease: "power1.out", onUpdate: () => { el.textContent = segno + Math.round(o.v); }}, da);
}"""

class Reel:
    def __init__(self, stile, cart_stile, reel, D):
        self.stile, self.cart_stile, self.reel, self.D = stile, cart_stile, reel, D
        self.P = dict(PANNELLO, **stile.get("pannello", {}))
        if stile.get("pannello_dal_brand") and stile.get("accento_brand"):   # il pannello nel colore del brand scelto
            self.P = dict(self.P, **pannello_dal_colore(stile["accento_brand"]))
        self.assets = os.path.join(reel, "assets")
        self.corpo, self.tl, self.audio, self.nascondi, self.transizioni = [], [], [], [], []
        self.camera = []  # cose dentro l'inquadratura (#cam), sopra il video: si muovono con zoom e cornici

    # ---------- suoni ----------
    def suono(self, nome, da, vol=0.45, dur=None, se_manca=None):
        """Un suono dello stile al secondo `da`, a -16 LUFS come tutti gli altri (i suoni scelti nella pagina sono già
        dentro lo stile: comune.con_le_scelte). Se lo stile non ha `nome`, suona `se_manca` (o niente)."""
        if nome == "transizione" and self.stile["suoni"].get("sfumatura"):   # stile con il suono "sfumatura": niente whoosh, anche per telefono e orbita
            nome, vol = "sfumatura", min(vol, 0.12)   # leggero come nell'esempio 02
        if nome in ("transizione", "sfumatura") and getattr(self, "vol_transizione", None) is not None:
            vol = self.vol_transizione   # "transizione_vol" nel piano: 0 = nessun suono, 0.05 = leggerissimo
            if not vol:
                return
        cart, rel = self.cart_stile, self.stile["suoni"].get(nome)
        if rel == "":  # "nessun suono" scelto nella pagina: niente, nemmeno il ripiego
            return
        if not rel:
            if se_manca:
                self.suono(se_manca, da, vol, dur)
            return
        if nome in ("transizione", "sfumatura"):  # un solo suono per cambio di scena, mai due attaccati
            if any(abs(da - t) < 0.4 for t in self.transizioni):
                return
            self.transizioni.append(da)
        src = os.path.join(cart, rel)  # rel può essere un percorso intero (suono scelto nella pagina)
        dest = os.path.join(self.assets, f"sfx-{hashlib.md5(src.encode()).hexdigest()[:6]}-{os.path.splitext(os.path.basename(rel))[0]}.m4a")
        if not os.path.exists(dest):
            subprocess.run([FFMPEG, "-v", "error", "-y", "-i", src, "-af",
                            "loudnorm=I=-16:TP=-1.5,aresample=48000", "-c:a", "aac", dest], check=True)
        n = len(self.audio)
        self.audio.append(f'<audio id="s{n}" src="assets/{os.path.basename(dest)}" data-start="{da:.3f}" data-media-start="0" '
                          f'data-duration="{min(dur or 99, durata(dest), self.D - da):.3f}" data-volume="{vol}"></audio>')

    def musica(self, vol=0.2, brano=None, sotto=None):
        """brano: una musica diversa da quella dello stile ("musica": "rilassante-natura.mp3" nel piano, in DATI/musica)."""
        rel = self.stile["suoni"].get("musica")
        src = os.path.join(self.cart_stile, rel) if rel else None
        if brano:
            src = next((q for q in (brano, os.path.join(DATI, "musica", brano)) if os.path.isfile(q)), src)
        if not src:
            print('NOTA MUSICA: il piano chiede la musica ma lo stile non ne ha una: scegline una con musiche.py scegli <tono>')
            return
        dest = os.path.join(self.assets, "musica.m4a")
        subprocess.run([FFMPEG, "-v", "error", "-y", "-stream_loop", "-1", "-i", src,
                        "-t", f"{self.D:.2f}", "-af", f"afade=t=out:st={self.D - 1.5:.2f}:d=1.5", "-c:a", "aac", dest], check=True)
        stop = f' data-stop="{self.stop}"' if getattr(self, "stop", "") else ""
        if sotto:  # quanti dB sotto la voce (di serie 20, rendi.SOTTO_VOCE): "musica_sotto" nel piano
            stop += f' data-sotto="{sotto}"'
        self.audio.append(f'<audio id="musica" src="assets/musica.m4a" data-start="0" data-media-start="0" '
                          f'data-duration="{self.D:.3f}" data-volume="{vol}"{stop}></audio>')

    def frasi_chiave(self, piano):
        """Frasi chiave: risalita, silenzio, frase senza musica, la musica riparte con un colpo (suoni_reel.frasi_chiave)."""
        frasi, self.stop = suoni_reel.frasi_chiave(piano, self.D)
        if not frasi:
            return
        src, dur = suoni_reel.risalita(self.assets)
        for da, a, netto in frasi:
            n = len(self.audio)
            if not netto:
                self.audio.append(f'<audio id="ri{n}" src="{src}" data-start="{da - suoni_reel.SILENZIO - dur:.3f}" '
                                  f'data-media-start="0" data-duration="{dur:.3f}" data-volume="{suoni_reel.VOL_RISALITA}"></audio>')
            self.suono("impatto", a, 0.5, se_manca="colpo")

    # ---------- pezzi grafici ----------
    def decodifica(self, sel, testo, da, dur=0.45):
        """Lettere a caso che diventano la parola (sempre le stesse lettere: il video si rifà uguale)."""
        self.tl.append(f'decodifica("{sel}",{json.dumps(testo)},{da:.3f},{dur});')

    def bande(self, da):
        """Transizione: bande colorate che attraversano lo schermo; sotto avviene il cambio di scena."""
        c = self.stile["colori"]
        n = len(self.corpo)
        righe = []
        for k, (y, h, col, dx) in enumerate([(140, 60, c["banda"], 1), (330, 26, c["accento"], -1), (520, 90, c["accento_luce"], 1),
                                             (760, 40, c["accento"], -1), (930, 120, c["banda"], 1), (1180, 30, c["accento_luce"], -1),
                                             (1330, 80, c["accento"], 1), (1560, 50, c["banda"], -1), (1720, 110, c["accento_luce"], 1)]):
            righe.append(f'<div class="banda" id="b{n}_{k}" style="top:{y}px;height:{h}px;background:{col}"></div>')
            self.tl.append(f'tl.fromTo("#b{n}_{k}",{{x:{dx * 1300}}},{{x:{-dx * 1300},duration:0.55,ease:"power2.inOut"}},'
                           f'{da - 0.25 + k * 0.012:.3f});')
        self.corpo.append(f'<div class="bande">{"".join(righe)}</div>')
        self.suono("transizione", da - 0.2)

    def scuro(self, da, a):
        """Sfondo scuro con la griglia in prospettiva: copre la persona da `da` ad `a`."""
        n = len(self.corpo)
        self.corpo.append(f'<div class="scuro" id="sc{n}"><div class="griglia"></div><div class="alone"></div></div>')
        self.tl.append(f'tl.set("#sc{n}",{{opacity:1}},{da:.3f});tl.set("#sc{n}",{{opacity:0}},{a:.3f});')
        self.nascondi.append((da, a))

    def gigante(self, e):
        """La parola gigante su una targa inclinata, con scintille, su fondo scuro (bande all'entrata e all'uscita)."""
        da, a, testo = e["da"], e["a"], e["testo"]
        self.bande(da - 0.1)
        self.scuro(da - 0.1, a)
        n = len(self.corpo)
        size = min(112, int(860 / (0.86 * len(testo))))  # la parola entra sempre nella targa
        scintille = "".join(f'<i class="sc" id="g{n}s{k}"></i>' for k in range(14))
        self.corpo.append(f'<div class="gigante" id="g{n}"><div class="targa-g" id="g{n}t" style="font-size:{size}px">'
                          f'{html.escape(testo)}</div>{scintille}'
                          + (f'<div class="mono-sotto" id="g{n}m"></div>' if e.get("sotto") else "") + '</div>')
        self.tl.append(f'tl.set("#g{n}",{{opacity:1}},{da:.3f});'
                       f'tl.fromTo("#g{n}t",{{scale:2.6,rotate:-14,opacity:0}},{{scale:1,rotate:-7,opacity:1,duration:0.35,ease:"back.out(1.6)"}},{da:.3f});'
                       f'tl.to("#g{n}t",{{scale:1.06,duration:{max(a - da - 0.6, 0.1):.2f},ease:"none"}},{da + 0.4:.3f});'
                       f'tl.set("#g{n}",{{opacity:0}},{a:.3f});')
        for k in range(14):  # scintille in fuori, sempre negli stessi punti
            ang, dist = k * 2.4, 260 + (k * 53) % 220
            self.tl.append(f'tl.fromTo("#g{n}s{k}",{{x:0,y:0,opacity:1,scale:1}},{{x:{dist * math.cos(ang):.0f},'
                           f'y:{dist * math.sin(ang) * 0.7:.0f},opacity:0,scale:0.3,duration:0.9,ease:"power2.out"}},{da + 0.12:.3f});')
        if e.get("sotto"):
            self.decodifica(f"#g{n}m", e["sotto"], da + 0.6)
        self.suono("attesa", max(da - 1.7, 0), 0.3)
        self.suono("impatto", da, 0.5)

    def titolo(self, sopra, targa, da, a, y):
        """Riga bianca + riga su targa d'accento, che si decodificano."""
        n = len(self.corpo)
        self.corpo.append(f'<div class="titolo" id="t{n}" style="top:{y}px"><div class="riga-b" id="t{n}a"></div>'
                          f'<div class="targa" id="t{n}b"></div></div>')
        self.tl.append(f'tl.set("#t{n}",{{opacity:1}},{da:.3f});'
                       f'tl.fromTo("#t{n}b",{{scaleX:0}},{{scaleX:1,duration:0.25,ease:"power3.out"}},{da + 0.15:.3f});'
                       f'tl.to("#t{n}",{{opacity:0,duration:0.2}},{a - 0.2:.3f});')
        self.decodifica(f"#t{n}a", sopra, da)
        self.decodifica(f"#t{n}b", targa, da + 0.15)
        self.suono("glitch", da, 0.3)

    def sotto_mono(self, testo, da, a, y):
        n = len(self.corpo)
        self.corpo.append(f'<div class="mono-sotto fisso" id="m{n}" style="top:{y}px"></div>')
        self.tl.append(f'tl.set("#m{n}",{{opacity:1}},{da:.3f});tl.to("#m{n}",{{opacity:0,duration:0.2}},{a - 0.2:.3f});')
        self.decodifica(f"#m{n}", testo, da)

    def targhette(self, voci, a, y0):
        """Targhette con icona che entrano da sinistra una sotto l'altra. voci: [[icona, testo, quando]]."""
        for k, (icona, testo, da) in enumerate(voci):
            n = len(self.corpo)
            self.corpo.append(f'<div class="chip" id="c{n}" style="top:{y0 + k * 104}px"><span class="ico">{html.escape(icona)}</span>'
                              f'<span id="c{n}t"></span></div>')
            self.tl.append(f'tl.fromTo("#c{n}",{{x:-1100,opacity:1}},{{x:0,duration:0.35,ease:"power3.out"}},{da:.3f});'
                           f'tl.to("#c{n}",{{x:-1100,duration:0.3,ease:"power3.in"}},{a - 0.3 + k * 0.04:.3f});'
                           f'tl.set("#c{n}",{{opacity:0}},{a + 0.1:.3f});')
            self.decodifica(f"#c{n}t", testo, da + 0.1, 0.4)
            self.suono("pop", da, 0.4)
        self.nascondi.append((voci[0][2], a))

    def contatore(self, e, y):
        """Targhetta con un numero grande che conta (0 -> numero); le scritte ai lati possono cambiare."""
        n = len(self.corpo)
        prima = e.get("prima", ["", ""])
        self.corpo.append(f'<div class="prezzo" id="pz{n}" style="top:{y}px"><span class="pz-lab" id="pzl{n}">{html.escape(prima[0])}</span>'
                          f'<span class="pz-num" id="pzn{n}">0</span><span class="pz-sotto" id="pzs{n}">{html.escape(prima[1])}</span></div>')
        conta = e.get("conta", e["da"] + 0.3)
        self.tl.append(f'tl.fromTo("#pz{n}",{{scaleX:0,opacity:1}},{{scaleX:1,duration:0.3,ease:"power3.out"}},{e["da"]:.3f});'
                       f'conta("#pzn{n}",0,{e["numero"]},{conta:.3f},0.6);'
                       f'tl.fromTo("#pzn{n}",{{scale:1.4}},{{scale:1,duration:0.25,ease:"back.out(2)"}},{conta + 0.6:.3f});'
                       f'tl.to("#pz{n}",{{opacity:0,duration:0.2}},{e["a"]:.3f});')
        self.suono("livello", conta + 0.6, 0.45)
        if e.get("dopo"):
            t = e.get("dopo_da", conta + 1.5)
            self.decodifica(f"#pzl{n}", e["dopo"][0], t - 0.5, 0.35)
            self.decodifica(f"#pzs{n}", e["dopo"][1], t, 0.35)
            self.suono("ding", t, 0.35)
        self.nascondi.append((e["da"], e["a"] + 0.2))

    def cornice(self, e, telefono=False):
        """La persona rimpicciolita dentro una cornice luminosa (o un telefono) su sfondo scuro, titoli sopra."""
        da, a = e["da"], e["a"]
        n = len(self.corpo)
        s, y, raggio = (0.5, 70, 70) if telefono else (0.56, 110, 36)
        self.scuro(da, a)
        classe = "cam tel" if telefono else "cam cor"
        self.tl.append(f'tl.fromTo("#cam",{{scale:1,y:0,borderRadius:0}},{{scale:{s},y:{y},borderRadius:{raggio / s:.0f},duration:0.45,ease:"power3.inOut"}},{da:.3f});'
                       f'tl.set("#cam",{{attr:{{class:"{classe}"}},zIndex:7}},{da:.3f});'
                       f'tl.to("#cam",{{scale:1,y:0,borderRadius:0,duration:0.4,ease:"power3.inOut"}},{a - 0.4:.3f});'
                       f'tl.set("#cam",{{attr:{{class:"cam"}},zIndex:5}},{a:.3f});')
        if telefono:
            self.corpo.append(f'<div class="rec-tel" id="r{n}"><b></b></div><div class="rec-lab" id="rl{n}">● REC <span id="rt{n}">00:00:00</span></div>')
            self.tl.append(f'tl.fromTo("#r{n},#rl{n}",{{opacity:0}},{{opacity:1,duration:0.2}},{da + 0.4:.3f});'
                           f'tl.to("#r{n},#rl{n}",{{opacity:0,duration:0.15}},{a - 0.45:.3f});'
                           f'cronometro("#rt{n}",{da:.3f},{a:.3f});')
        self.suono("zoom", max(0.0, da - 0.05), 0.4, se_manca="transizione")
        self.suono("zoom", a - 0.45, 0.4)
        titoli = e.get("titoli", [])
        for k, (sopra, targa, t) in enumerate(titoli):
            fine = titoli[k + 1][2] if k + 1 < len(titoli) else a
            self.titolo(sopra, targa, t, fine, 240)
        if e.get("chat"):
            ch = e["chat"]
            self.corpo.append(f'<div class="prompt" id="pr{n}"><div class="pr-lab">● {html.escape(ch.get("etichetta", ""))}</div>'
                              f'<div id="prt{n}"></div><div class="invia" id="inv{n}">↑</div></div>')
            self.tl.append(f'tl.fromTo("#pr{n}",{{y:60,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{ch["da"] - 0.26:.3f});'
                           f'scrivi("#prt{n}",{json.dumps(ch["testo"])},{ch["da"]:.3f},{ch["a"]:.3f});'
                           f'tl.fromTo("#inv{n}",{{scale:1}},{{scale:1.35,duration:0.12,yoyo:true,repeat:1}},{ch["a"] + 0.4:.3f});'
                           f'tl.to("#pr{n}",{{opacity:0,duration:0.2}},{a - 0.2:.3f});')
            self.suono("tastiera", ch["da"], 0.35, dur=ch["a"] - ch["da"])  # solo mentre scrive
            self.suono("click", ch["a"] + 0.4, 0.4)
        if e.get("passi"):
            barra = "".join(f'<div class="passo"><div class="riemp" id="pb{n}_{k}"><span id="pk{n}_{k}">✓</span></div>'
                            f'<div class="pl">{html.escape(p)}</div></div>' for k, (p, _) in enumerate(e["passi"]))
            self.corpo.append(f'<div class="barra" id="bar{n}">{barra}</div>')
            self.tl.append(f'tl.fromTo("#bar{n}",{{y:80,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"power3.out"}},{da + 0.4:.3f});'
                           f'tl.to("#bar{n}",{{opacity:0,duration:0.2}},{a - 0.2:.3f});')
            for k, (_, t) in enumerate(e["passi"]):
                self.tl.append(f'tl.fromTo("#pb{n}_{k}",{{scaleX:0}},{{scaleX:1,duration:0.4,ease:"power2.out"}},{t:.3f});'
                               f'tl.fromTo("#pk{n}_{k}",{{scale:0}},{{scale:1,duration:0.25,ease:"back.out(3)"}},{t + 0.35:.3f});')
                self.suono("click", t + 0.35, 0.4)

    # ---------- effetti con il ritaglio della persona ----------
    def ritaglio(self, da, a):
        """La persona ritagliata dai secondi da-a (strumenti/ritaglio.py), come video trasparente nella pagina
        (alla stessa altezza del video: nello schermo diviso è spostato in basso)."""
        import ritaglio as rit
        p = rit.ritaglia(os.path.dirname(self.reel), da, a, f"rit-{da:.2f}-{a:.2f}")
        dest = os.path.join(self.assets, os.path.basename(p))
        if not os.path.exists(dest):
            shutil.copy2(p, dest)
        self.ultimo_ritaglio = dest
        n = len(self.camera)
        alto = f' style="top:{self.sposta}px"' if getattr(self, "sposta", 0) else ""
        self.camera.append(f'<video id="r{n}" class="rit"{alto} src="assets/{os.path.basename(p)}" muted playsinline '
                           f'data-start="{da:.3f}" data-media-start="0" data-duration="{a - da:.3f}"></video>')
        return f"#r{n}"

    def si_confonde(self, colore, t, y, alto=160):
        """True se il colore (#RRGGBB) si confonde con il video in quella fascia (y, alto) al secondo t: per esempio
        una scritta rossa sopra una felpa rossa. Allora l'effetto usa il bianco al posto del colore."""
        try:
            r = subprocess.run([FFMPEG, "-v", "error", "-ss", f"{max(t, 0):.2f}", "-i", os.path.join(self.assets, "tagliato.mp4"),
                                "-frames:v", "1", "-vf", f"crop=760:{alto}:160:{max(0, min(int(y), 1920 - alto))},scale=1:1",
                                "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
            v = list(r.stdout[:3])
            c = [int(colore.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
        except Exception:
            return False
        if len(v) < 3:
            return False
        lum = lambda p: 0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2]
        tinta = sum(abs(p - q) for p, q in zip(v, c))
        return tinta < 170 and abs(lum(v) - lum(c)) < 70

    def cima_testa(self, video, t):
        """La cima vera della testa (y in pixel) dal ritaglio trasparente al secondo t: più precisa di occhi e mento,
        che con capelli alti o barba lunga sbagliano anche di 150 px. None se non si legge."""
        import numpy as np
        r = subprocess.run([FFMPEG, "-v", "error", "-c:v", "libvpx-vp9", "-ss", f"{max(t, 0):.2f}", "-i", video,
                            "-frames:v", "1", "-vf", "alphaextract,scale=270:480", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                           capture_output=True)
        if len(r.stdout) != 270 * 480:
            return None
        righe = np.where((np.frombuffer(r.stdout, np.uint8).reshape(480, 270) > 128).sum(1) > 8)[0]
        return int(righe[0]) * 4 if len(righe) else None

    def colore_dietro(self, t, x0, y0, x1, y1):
        """Il colore medio (r, g, b) del video montato in quel riquadro al secondo t, o None se non si legge."""
        x0, y0 = max(0, int(x0)), max(0, int(y0))
        w, h = max(2, min(1080, int(x1)) - x0), max(2, min(1920, int(y1)) - y0)
        r = subprocess.run([FFMPEG, "-v", "error", "-ss", f"{max(t, 0):.3f}", "-i", os.path.join(self.assets, "tagliato.mp4"),
                            "-frames:v", "1", "-vf", f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
                            f"crop={w}:{h}:{x0}:{y0},scale=1:1:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           capture_output=True)
        return tuple(r.stdout[:3]) if len(r.stdout) >= 3 else None

    def colore_leggibile(self, t, riquadro, *candidati):
        """Il primo dei colori che si legge sul video dietro al riquadro; se nessuno, bianco (o quasi nero sul chiaro)."""
        fondo = self.colore_dietro(t, *riquadro)
        if fondo is None:
            return candidati[0]
        for col in candidati + (GIALLO, "#FFFFFF"):   # il colore del brand; se non si legge, un giallo caldo; poi bianco
            if si_legge(col, fondo):
                return col
        return "#141414" if _luce(fondo) > 0.45 else "#FFFFFF"

    def font_extra(self, nome):
        dest = os.path.join(self.assets, nome)
        if not os.path.exists(dest):
            shutil.copy2(os.path.join(STUDIO, "font", nome), dest)

    def suono_libreria(self, rel, da, vol=0.45):
        """Un suono della libreria (DATI/suoni/<rel>), per i momenti che lo stile non ha."""
        self.stile["suoni"].setdefault("_" + rel, trova(rel))
        self.suono("_" + rel, da, vol)

    def adesivo(self, e, faccia):
        """Adesivo: sulla parola l'immagine si ferma e diventi un adesivo fustellato (bordo bianco, ombra, un po'
        storto) attaccato su una pagina colorata, con le note scritte a mano attorno. La voce continua sotto.
        e = {"quando": secondo del fermo, "a": quando torna il video (facoltativo: senza, resta fino alla fine),
        "note": [["testo", secondo], ...] (al massimo 2, parole dette o scelte dall'utente), "pagina": "#colore"}."""
        import numpy as np
        from PIL import Image, ImageFilter
        from scipy import ndimage
        import ritaglio as rit
        c = self.stile["colori"]
        t, fine = e["quando"], e.get("a", self.D)
        meglio = comune.senza_mani(faccia, t, 0.6)
        if any(comune.mani_sulla_faccia(c) for c in faccia.get("campioni", []) if abs(c["t"] - t) <= 0.25) and meglio != t:
            print(f"NOTA MANI: a {t:.2f} s una mano copre la faccia; l'adesivo viene meglio a {meglio:.2f} s (\"quando\")")
        im = rit.fotogramma(os.path.dirname(self.reel), t)
        taglio = int(min(faccia["mento"] + 380, 1919))   # taglio dritto sotto il petto: niente scrivania o mani in basso
        a_px = np.array(im.getchannel("A"))
        a_px[taglio:] = 0
        im.putalpha(Image.fromarray(a_px))
        al = a_px > 127
        bordo = ndimage.binary_dilation(al, iterations=22)          # il bordo bianco della fustella
        x0, y0, x1, y1 = Image.fromarray(bordo.astype(np.uint8) * 255).getbbox()
        bianco = Image.new("RGBA", im.size, (255, 255, 255, 0))
        bianco.putalpha(Image.fromarray((bordo * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)))
        bianco.alpha_composite(im)
        adesivo = bianco.crop((x0, y0, x1, y1))
        shutil.copy2(os.path.join(STUDIO, "font", "Caveat.ttf"), os.path.join(self.assets, "Caveat.ttf"))
        n = len(self.corpo)
        nome = f"adesivo-{n}.png"
        adesivo.save(os.path.join(self.assets, nome))
        w, h = adesivo.size
        k = min(1.0, 900 / h, 760 / w)                               # al centro, con il fondo attorno e posto per le note
        w, h = w * k, h * k
        sx, sy = 540 - w / 2, 960 - h / 2 + 90
        pagina = e.get("pagina", "#2346B8")
        timbro = e.get("timbro", "")
        tx, ty = sx + (faccia["sinistra"] - x0) * k, sy + (faccia["occhi"] - 230 - y0) * k  # vicino alla testa
        segni = (f'<div class="segni" id="a{len(self.corpo)}g" style="left:{tx - 90:.0f}px;top:{ty:.0f}px">'
                 '<i style="transform:rotate(-30deg)"></i><i style="transform:rotate(0deg);top:40px"></i>'
                 '<i style="transform:rotate(30deg);top:80px"></i></div>')
        # freccia disegnata a mano: dalla prima nota scende e indica il fianco dell'adesivo
        fx0, fy0 = min(sx + w + 40, 990), 400
        fx1, fy1 = sx + w * 0.86, sy + h * 0.32
        freccia = (f'<svg class="frc" id="a{len(self.corpo)}f" width="1080" height="1920"><path d="M{fx0:.0f} {fy0:.0f} C{fx0 + 50:.0f} {(fy0 + fy1) / 2:.0f} '
                   f'{fx1 + 90:.0f} {fy1 - 40:.0f} {fx1:.0f} {fy1:.0f}" pathLength="1"/><path d="M{fx1 + 46:.0f} {fy1 - 10:.0f} L{fx1:.0f} {fy1:.0f} '
                   f'L{fx1 + 30:.0f} {fy1 - 48:.0f}" pathLength="1"/></svg>') if e.get("note") else ""
        note = []
        for j, (testo, quando) in enumerate((e.get("note") or [])[:2]):
            ny = 300 if j == 0 else 1520
            testo = re.sub(r"\*(.+?)\*", lambda m: f'<span style="color:{c["accento_luce"]};text-decoration:underline">{m[1]}</span>',
                           html.escape(testo))  # *parola* = colore d'accento
            note.append(f'<div class="nota" id="a{n}n{j}" style="top:{ny}px;transform:rotate({-5 if j == 0 else 3}deg)">'
                        f'{testo}</div>')
            self.tl.append(f'tl.fromTo("#a{n}n{j}",{{opacity:1,clipPath:"inset(0 100% 0 0)"}},{{opacity:1,clipPath:"inset(0 0% 0 0)",'
                           f'duration:0.5,ease:"none",immediateRender:false}},{max(quando, t + 0.35):.3f});')
        self.corpo.append(f'<div class="pagina" id="a{n}" style="background-color:{pagina}"><div class="raggi"></div>'
                          f'<img class="adesivo" id="a{n}s" src="assets/{nome}" style="left:{sx:.0f}px;top:{sy:.0f}px;'
                          f'width:{w:.0f}px;height:{h:.0f}px">{segni}{freccia}'
                          + (f'<div class="timbro" id="a{n}t" style="color:{c["accento_luce"]};border-color:{c["accento_luce"]}">'
                             f'{html.escape(timbro.upper())}</div>' if timbro else "")
                          + f'{"".join(note)}</div>')
        if freccia:
            fa = max(e["note"][0][1], t + 0.35) + 0.45
            self.tl.append(f'tl.fromTo("#a{n}f path",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:0.4,stagger:0.35,ease:"power1.inOut",immediateRender:false}},{fa:.3f});')
        self.tl.append(f'tl.fromTo("#a{n}g i",{{scaleX:0}},{{scaleX:1,duration:0.15,stagger:0.06,ease:"power2.out",immediateRender:false}},{t + 0.3:.3f});')
        if timbro:
            self.tl.append(f'tl.fromTo("#a{n}t",{{opacity:0,scale:2.2,rotation:-14}},{{opacity:1,scale:1,rotation:-8,duration:0.18,'
                           f'ease:"power4.in",immediateRender:false}},{t + 0.25:.3f});')
        self.tl.append(f'tl.set("#a{n}",{{opacity:1}},{t:.3f});'
                       f'tl.fromTo("#a{n}s",{{scale:1.25,rotation:-12}},{{scale:1,rotation:-4,duration:0.28,ease:"back.out(2)",immediateRender:false}},{t:.3f});')
        self.flash(t, 0.6, "#FFFFFF")   # silenzioso (Michael, 08/12/2026)
        if fine < self.D - 0.1:
            self.tl.append(f'tl.to("#a{n}s",{{y:-1500,rotation:-25,duration:0.35,ease:"power3.in"}},{fine - 0.35:.3f});'
                           f'tl.set("#a{n}",{{opacity:0}},{fine:.3f});')
        self.nascondi.append((t, fine))

    def viso(self, faccia, t):
        """Il centro degli occhi al secondo t (dai campioni di faccia.json), per mirare zoom e luce."""
        cs = faccia.get("campioni") or []
        if not cs:
            return 540, faccia["occhi"]
        c = min(cs, key=lambda x: abs(x["t"] - t))
        return c["x"] + c["l"] / 2, c["y"] + c["h"] * 0.42

    def zoom(self, e, faccia):
        """Zoom sul viso (rifatto il 10/12/2026): gli occhi vanno verso il centro dello schermo, un po' in alto, quanto
        l'inquadratura lo permette senza bordi vuoti. "lento" entra piano; "scatto" entra di colpo con la scia a raggi
        che parte dalla faccia; "fuori" torna indietro veloce (di solito a 1). Dopo ogni arrivo continua a entrare
        pianissimo, non sta mai fermo. Silenzioso.
        e = {"mosse": [[da, arrivo, scala, "lento" | "scatto" | "fuori"], ...]}. Scale: lento 1.15-1.25, scatto
        1.35-1.5 (oltre 1.5 il video si sgrana: si ferma lì)."""
        MIRA = (540, 700)          # dove vanno gli occhi quando l'inquadratura è stretta
        MASSIMO = 1.5
        mosse = sorted(e["mosse"], key=lambda m: m[0])

        def posto(s, t):
            """x, y del #cam (origine in alto a sinistra) perché gli occhi vadano verso MIRA a scala s, senza bordi vuoti."""
            fx, fy = self.viso(faccia, t)
            x = min(0.0, max(1080 * (1 - s), MIRA[0] - fx * s))
            y = min(0.0, max(1920 * (1 - s), MIRA[1] - fy * s))
            return x, y

        T = self.tl.append
        T(f'tl.set("#cam",{{transformOrigin:"0px 0px",x:0,y:0}},{max(mosse[0][0] - 0.02, 0):.3f});')
        for k, (da, arrivo, scala, tipo) in enumerate(mosse):
            if scala > MASSIMO:
                print(f"NOTA ZOOM {da:.1f} s: scala {scala} troppo forte, il video si sgranerebbe: la fermo a {MASSIMO}")
                scala = MASSIMO
            x, y = posto(scala, arrivo)
            if tipo == "lento":
                T(f'tl.to("#cam",{{scale:{scala},x:{x:.0f},y:{y:.0f},duration:{max(arrivo - da, 0.2):.3f},ease:"sine.inOut"}},{da:.3f});')
                inizio = da
            else:
                dur = 0.13 if tipo == "scatto" else 0.3
                inizio = arrivo - dur
                T(f'tl.to("#cam",{{scale:{scala},x:{x:.0f},y:{y:.0f},duration:{dur},ease:"{"power4.out" if tipo == "scatto" else "expo.inOut"}"}},{inizio:.3f});')
                if tipo == "scatto":
                    self.scia_zoom(faccia, inizio, dur + 0.06)
                else:
                    T(f'tl.fromTo("#bg",{{filter:"blur(5px)"}},{{filter:"blur(0px)",duration:{dur + 0.06:.2f},ease:"power2.out",immediateRender:false}},{inizio:.3f});')
            # dopo l'arrivo continua a entrare pianissimo fino alla mossa dopo (al massimo 3 s); a 1 resta fermo
            dopo = mosse[k + 1][0] if k + 1 < len(mosse) else arrivo + 3.0
            if scala > 1.001 and dopo - arrivo > 0.3:
                s2 = min(MASSIMO, scala * (1 + 0.025 * min(dopo - arrivo, 3.0)))
                x2, y2 = posto(s2, dopo)
                T(f'tl.to("#cam",{{scale:{s2:.3f},x:{x2:.0f},y:{y2:.0f},duration:{dopo - arrivo:.3f},ease:"none"}},{arrivo:.3f});')
        ultima = mosse[-1]
        if ultima[2] <= 1.001:      # tornato largo: il #cam torna come prima, per gli zoom sui tagli che vengono dopo
            T(f'tl.set("#cam",{{transformOrigin:"540px 960px",x:0,y:0,scale:1}},{ultima[1] + 0.01:.3f});')

    def scia_zoom(self, faccia, t, dur):
        """La scia a raggi di uno scatto: per un attimo sopra il video passano copie un po' più grandi, centrate sulla
        faccia e trasparenti, che si richiudono; si vedono come strisce che partono dal viso."""
        fx, fy = self.viso(faccia, t + dur)
        sposta = getattr(self, "sposta", 0)
        n = len(self.camera)
        for j, s in enumerate((1.03, 1.06, 1.1, 1.15)):
            i = f"sz{n}x{j}"
            self.camera.append(f'<video id="{i}" class="scia" src="assets/tagliato.mp4" muted playsinline style="top:{sposta}px;'
                               f'transform-origin:{fx:.0f}px {fy - sposta:.0f}px" data-start="{t:.3f}" data-media-start="{t:.3f}" '
                               f'data-duration="{dur:.3f}"></video>')
            self.tl.append(f'tl.fromTo("#{i}",{{opacity:{0.32 - j * 0.05:.2f},scale:{s}}},{{opacity:0,scale:1,duration:{dur:.3f},ease:"power2.out",immediateRender:false}},{t:.3f});')
        self.tl.append(f'tl.fromTo("#bg",{{filter:"blur(3px)"}},{{filter:"blur(0px)",duration:{dur:.3f},ease:"power2.out",immediateRender:false}},{t:.3f});')
        if not getattr(self, "css_scia", False):
            self.css_scia = True
            self.corpo.append("<style>.scia{position:absolute;left:0;width:1080px;height:1920px;object-fit:cover;opacity:0;pointer-events:none}</style>")

    def schermo(self, e, faccia):
        """Schermo dietro di te: diventi piccolo in basso e dietro di te, a tutto schermo, c'è la cosa di cui parli
        (un video o una foto). e = {"da", "a", "file": video o foto (in DATI/clip, DATI/immagini o del lavoro),
        "lato": "centro" (di serie) | "sinistra" | "destra"}. Il fondo è sfumato nei colori del brand, la cosa sta
        in una finestra in alto e tu davanti, grande e ritagliato.
        Più sfondi che cambiano seguendo le parole (ogni 1-2 s, come si fa nei reel di racconto):
        "file": [["sfilata.mp4", 9.75], ["foto.jpg", 11.2], ...] (il secondo è quando entra; il primo entra a "da").
        Commenti della gente che compaiono sopra: "commenti": [["Testo del commento", secondo, y facoltativa], ...]
        (y = altezza in px, di serie 330: spostali dove lo sfondo non ha scritte importanti; uno alla volta,
        resta fino al commento dopo, al massimo 3,5 s; testi scritti dall'utente o presi dai suoi commenti veri)."""
        da, a = e["da"], e["a"]
        cart = os.path.dirname(self.reel)
        voci = e["file"] if isinstance(e["file"], list) else [[e["file"], da]]
        trovati = []
        for nome, t in voci:
            p = next((q for q in (nome, os.path.join(cart, nome), os.path.join(DATI, "clip", nome),
                                  os.path.join(DATI, "immagini", nome)) if os.path.isfile(q)), None)
            if p:
                trovati.append((p, max(float(t), da)))
            else:
                print(f'NOTA: non trovo {nome} per lo schermo, lo salto')
        if not trovati:
            return
        trovati.sort(key=lambda v: v[1])
        trovati[0] = (trovati[0][0], da)
        # Rifatto il 19/12/2026 con le stesse regole del riferimento che piace a Michael (codice nostro):
        # tu diventi piccolo in basso (la testa larga ~232 px, la testa a y ~1065), ritagliato, con un'ombra morbida;
        # dietro, la cosa di cui parli: a tutto schermo se è verticale, in una carta con gli angoli tondi su un fondo
        # scuro se è larga (schermate). Entrata in 8 fotogrammi (tu che rimpicciolisci, il fondo da sfocato a nitido),
        # spinta lenta sulla cosa, cambio di colpo con un piccolo sobbalzo, uscita al contrario. Le parole che dici
        # vanno sulla riga sopra la tua testa. Silenzioso.
        W, H, T8 = 1080, 1920, 8 / 30
        n0 = len(self.camera)
        # la posa: quanto rimpicciolire e dove mettere la persona
        top = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
        chin, base = faccia["mento"], 1920
        head_w = max(faccia["destra"] - faccia["sinistra"], 200) * 0.78   # la faccia misurata è più larga della testa
        head_cx = (faccia["destra"] + faccia["sinistra"]) / 2
        s_look = 232 / head_w
        s_need = (H + 8 - 1450) / max(1.0, base - chin)    # il bordo tagliato del corpo resta sotto lo schermo
        sc = max(s_look, s_need)
        y = min(max(1065 - sc * top, H + 8 - sc * base), 1450 - sc * chin)
        if y + sc * top < 780:   # inquadratura stretta: la testa non sale oltre 780, si accetta il mento un po' più giù
            sc = (H + 8 - 780) / max(base - top, 1)
            y = 780 - sc * top
        head_line = y + sc * top
        cx = {"sinistra": 345, "destra": 735}.get(e.get("lato"), 540)
        x = cx - sc * head_cx
        cap_top = round(head_line - 118)
        # le cose dietro
        strati = []
        ids = []
        for j, (p, t) in enumerate(trovati):
            fine = trovati[j + 1][1] if j + 1 < len(trovati) else a
            i = f"sc{n0}x{j}"
            dest = f"schermo-{n0}-{j}{os.path.splitext(p)[1]}"
            shutil.copy2(p, os.path.join(self.assets, dest))
            video = p.lower().endswith((".mp4", ".mov", ".webm", ".m4v"))
            try:
                if video:
                    m = re.search(r"(\d{2,5})x(\d{2,5})", subprocess.run([FFMPEG, "-hide_banner", "-i", p], capture_output=True, text=True).stderr)
                    sw, sh = (int(m.group(1)), int(m.group(2))) if m else (9, 16)
                else:
                    from PIL import Image
                    sw, sh = Image.open(p).size
            except Exception:
                sw, sh = 9, 16
            carta = e.get("modo", "auto") == "carta" or (e.get("modo", "auto") == "auto" and sw / sh > 0.8)
            media_stile = "display:block;width:100%;height:100%;object-fit:cover"
            media = (f'<video src="assets/{dest}" muted playsinline style="{media_stile}" data-start="{t:.3f}" data-media-start="0" '
                     f'data-duration="{fine - t:.3f}"></video>' if video else f'<img src="assets/{dest}" style="{media_stile}">')
            if carta:
                ctop, zw = 240, W - 120
                zh = cap_top - 34 - ctop
                cw = min(zw, zh * sw / sh)
                ch = cw * sh / sw
                l, tt = (W - cw) / 2, ctop + (zh - ch) / 2
                dentro = (f'<div style="position:absolute;inset:0;background:linear-gradient(160deg,#262a31 0%,#16181d 55%,#0d0e11 100%)"></div>'
                          f'<div id="{i}p" style="position:absolute;inset:0;transform-origin:50% 40%">'
                          f'<div id="{i}c" style="position:absolute;left:{l:.0f}px;top:{tt:.0f}px;width:{cw:.0f}px;height:{ch:.0f}px;border-radius:30px;'
                          f'overflow:hidden;background:#15171b;transform-origin:50% 40%;box-shadow:0 40px 90px rgba(0,0,0,.55),0 6px 22px rgba(0,0,0,.35)">'
                          f'{media}</div></div>')
                spinta = 1 + 0.07 * 0.45
            else:
                dentro = f'<div id="{i}p" style="position:absolute;inset:0;transform-origin:50% 40%">{media}</div>'
                spinta = 1.07
            strati.append(f'<div id="{i}" style="position:absolute;inset:0;overflow:hidden;background:#000;opacity:{1 if j == 0 else 0}">{dentro}</div>')
            ids.append((i, t, fine, carta, spinta))
        self.camera.insert(0, f'<div id="sc{n0}g" style="position:absolute;inset:0;z-index:2;opacity:0;transform-origin:50% 45%;background:#000">{"".join(strati)}</div>')
        sel = self.ritaglio(da - 0.1, a + 0.1)
        T = self.tl.append
        posa = f"x:{x:.1f},y:{y:.1f},scale:{sc:.4f}"
        T(f'tl.set("{sel}",{{opacity:1,transformOrigin:"0 0",filter:"drop-shadow(0 10px 34px rgba(0,0,0,.35))"}},{da:.3f});'
          f'tl.fromTo("{sel}",{{x:0,y:0,scale:1}},{{{posa},duration:{T8:.4f},ease:"power3.out",immediateRender:false}},{da:.3f});'
          f'tl.set("#sc{n0}g",{{opacity:1}},{da:.3f});'
          f'tl.fromTo("#sc{n0}g",{{scale:1.12,filter:"blur(14px)"}},{{scale:1,filter:"blur(0px)",duration:{T8:.4f},ease:"power2.out",immediateRender:false}},{da:.3f});'
          f'tl.set("#sc{n0}g",{{filter:"none"}},{da + T8 + 0.01:.3f});'
          f'tl.fromTo("{sel}",{{{posa}}},{{x:0,y:0,scale:1,duration:{T8:.4f},ease:"power3.in",immediateRender:false}},{a - T8:.3f});'
          f'tl.fromTo("#sc{n0}g",{{scale:1,filter:"blur(0px)"}},{{scale:1.12,filter:"blur(14px)",duration:{T8:.4f},ease:"power2.in",immediateRender:false}},{a - T8:.3f});'
          f'tl.set("#sc{n0}g",{{opacity:0}},{a:.3f});tl.set("{sel}",{{opacity:0,filter:"none"}},{a:.3f});')
        for j, (i, t, fine, carta, spinta) in enumerate(ids):
            if j:   # cambio di colpo, con un piccolo sobbalzo di tutto
                T(f'tl.set("#{i}",{{opacity:1}},{t:.3f});'
                  f'tl.fromTo("#sc{n0}g",{{scale:1.045}},{{scale:1,duration:.3,ease:"power2.out",immediateRender:false}},{t:.3f});')
            if carta:
                T(f'tl.fromTo("#{i}c",{{y:46,scale:.95}},{{y:0,scale:1,duration:.36,ease:"power3.out",immediateRender:false}},{t:.3f});')
            T(f'tl.fromTo("#{i}p",{{scale:1}},{{scale:{spinta:.4f},duration:{fine - t:.3f},ease:"none",immediateRender:false}},{t:.3f});')
        # le parole che dici, sulla riga sopra la testa (i sottotitoli normali qui si tolgono: andrebbero sulla faccia)
        try:
            parole = [w for w in json.load(open(os.path.join(cart, "parole.json")))
                      if da + T8 <= float(w["da"]) < a - T8 - 0.1]
        except Exception:
            parole = []
        if parole:
            self.font_extra("InterTight.ttf")
            righe, cur = [], []
            for w in parole:
                if cur and (len(cur) >= 3 or cur[-1]["testo"].rstrip()[-1:] in ".,!?" or float(w["da"]) - float(cur[-1]["da"]) > 0.66):
                    righe.append(cur)
                    cur = []
                cur.append(w)
            if cur:
                righe.append(cur)
            m = len(self.corpo)
            for g, riga in enumerate(righe):
                testo = [html.escape(w["testo"].lower().strip(' .,!?;:"()')) for w in riga]
                dim = min(76, int((W - 70) / (len(" ".join(testo)) * 0.47 + 1)))
                t0 = float(riga[0]["da"]) - 0.03
                fine = min(float(riga[-1]["da"]) + 1.0, a - T8 + 0.07,
                           float(righe[g + 1][0]["da"]) - 0.03 if g + 1 < len(righe) else a)
                # sopra una cosa a tutto schermo (spesso chiara) le parole vanno su una targhetta scura, sennò non si leggono
                su_pieno = not next((c for (_, ti, fi, c, _) in ids if ti <= t0 + 0.03 < fi), True)
                targa = "background:#0d0d10;padding:10px 16px 16px;margin:0 -10px;border-radius:20px;" if su_pieno else ""
                spans = " ".join(f'<span id="scw{m}_{g}_{k}" style="display:inline-block;opacity:0;transform-origin:50% 60%;{targa}">{t}</span>'
                                 for k, t in enumerate(testo))
                self.corpo.append(f'<div id="scr{m}_{g}" style="position:absolute;left:35px;right:35px;top:{cap_top}px;z-index:30;text-align:center;'
                                  f"font-family:'Inter Tight';font-weight:800;letter-spacing:-.04em;line-height:1;font-size:{dim}px;color:#fff;"
                                  f'white-space:nowrap;text-shadow:0 4px 22px rgba(0,0,0,.8),0 1px 4px rgba(0,0,0,.7);opacity:0">{spans}</div>')
                T(f'tl.set("#scr{m}_{g}",{{opacity:1}},{t0:.3f});tl.set("#scr{m}_{g}",{{opacity:0}},{fine:.3f});')
                ultimo = t0
                for k, w in enumerate(riga):
                    ultimo = max(float(w["da"]) - 0.03, ultimo + (0.04 if k else 0))
                    T(f'tl.fromTo("#scw{m}_{g}_{k}",{{opacity:0,scale:1.22,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",'
                      f'duration:.17,ease:"power3.out",immediateRender:false}},{ultimo:.3f});')
        com = sorted(([str(c[0]), float(c[1]), int(c[2]) if len(c) > 2 else 330] for c in e.get("commenti", [])
                      if da <= float(c[1]) < a - 0.5), key=lambda c: c[1])
        if com:
            self.font_extra("InterTight.ttf")
            m = len(self.corpo)
            for j, (testo, t, y) in enumerate(com):
                fine = min(com[j + 1][1] if j + 1 < len(com) else a - 0.4, t + 3.5, a - 0.4)
                g = (-1.5, 1.2, -0.8, 1.6)[j % 4]
                self.corpo.append(f'<div class="sc-com" id="sco{m}x{j}" style="top:{min(max(y, 250), 1300)}px;transform:rotate({g}deg)">{html.escape(testo)}</div>')
                self.tl.append(f'tl.fromTo("#sco{m}x{j}",{{opacity:0,scale:0.85,y:30}},{{opacity:1,scale:1,y:0,duration:0.3,ease:"back.out(1.7)",immediateRender:false}},{t:.3f});'
                               f'tl.to("#sco{m}x{j}",{{opacity:0,y:-20,duration:0.2,ease:"power2.in"}},{fine - 0.2:.3f});')
        self.nascondi.append((da, a))   # silenzioso (18/12/2026)

    def luce(self, e, faccia):
        """Luce: la stanza va quasi al buio e fuori fuoco, resti tu in un cerchio di luce, e fino a tre parole
        compaiono quando le dici. e = {"da", "a", "parole": [["TESTO", secondo], ...]}."""
        c = self.stile["colori"]
        da, a = e["da"], e["a"]
        sel = self.ritaglio(da - 0.1, a + 0.1)
        x, y = self.viso(faccia, da)
        n = len(self.camera)
        self.camera.insert(0, f'<div class="pozza" id="lz{n}" style="background:radial-gradient(520px 620px at {x:.0f}px {y + 120:.0f}px,'
                              f'rgba(160,190,255,.30),rgba(120,150,230,.10) 55%,rgba(120,150,230,0) 78%)"></div>')
        m = len(self.corpo)
        self.font_extra("InterTight.ttf")
        cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
        # parole grosse e spesse (Inter Tight 900): la prima sopra la testa, la seconda sul petto nel colore dello stile
        dims = [min(250, int(1000 / (max(len(t), 3) * 0.56))) for t, _ in e.get("parole", [])[:3]]
        posti = [max(cima - (dims[0] if dims else 200) - 30, 200), faccia["mento"] + 110, faccia["mento"] + 110 + (dims[1] if len(dims) > 1 else 200) + 20]
        parole = "".join(f'<div class="lparola" id="l{m}p{j}" style="top:{posti[j]:.0f}px;'
                         f'{"color:" + c["accento"] if j % 2 else ""};font-size:{dims[j]}px">'
                         f'{html.escape(t.lower())}</div>' for j, (t, _) in enumerate(e.get("parole", [])[:3]))
        self.corpo.append(f'<div class="lbuio" id="l{m}"></div>{parole}')
        self.tl.append(f'tl.set("{sel}",{{opacity:1}},{da:.3f});'
                       f'tl.fromTo("#bg",{{filter:"brightness(1) blur(0px) saturate(1) hue-rotate(0deg)"}},{{filter:"brightness(0.16) blur(10px) saturate(0.5) hue-rotate(-12deg)",duration:0.6,ease:"power2.inOut",immediateRender:false}},{da:.3f});'
                       f'tl.to(["#lz{n}","#l{m}"],{{opacity:1,duration:0.6}},{da:.3f});'
                       f'tl.to("#bg",{{filter:"brightness(1) blur(0px) saturate(1)",duration:0.5,ease:"power2.inOut"}},{a - 0.5:.3f});'
                       f'tl.to(["#lz{n}","#l{m}","#l{m}p0","#l{m}p1","#l{m}p2"],{{opacity:0,duration:0.5}},{a - 0.5:.3f});'
                       f'tl.set("{sel}",{{opacity:0}},{a:.3f});tl.set("#bg",{{filter:"none"}},{a:.3f});')
        for j, (t, quando) in enumerate(e.get("parole", [])[:3]):
            self.tl.append(f'tl.fromTo("#l{m}p{j}",{{opacity:0,y:30,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.3,ease:"power3.out",immediateRender:false}},{quando:.3f});')
            self.suono("pop", quando, 0.3)
        self.suono("attesa", da, 0.25)
        self.nascondi.append((da, a))

    def flash(self, da, forza, colore="#FFF4E8"):
        n = len(self.corpo)
        self.corpo.append(f'<div class="lampo" id="f{n}" style="background:{colore}"></div>')
        self.tl.append(f'tl.fromTo("#f{n}",{{opacity:{forza}}},{{opacity:0,duration:0.28,ease:"power2.out",immediateRender:false}},{da:.3f});')

    def bianconero(self, e, faccia):
        """Bianco e nero: il video perde i colori in un attimo e resta in bianco e nero; ad "a" i colori tornano di
        colpo con un lampo bianco. e = {"da": secondo, "a": secondo}."""
        da, a = e["da"], e["a"]
        self.tl.append(f'tl.fromTo("#bg",{{filter:"grayscale(0) contrast(1)"}},{{filter:"grayscale(1) contrast(1.12)",duration:0.3,ease:"power2.out",immediateRender:false}},{da:.3f});'
                       f'tl.fromTo("#bg",{{filter:"grayscale(1) contrast(1.12)"}},{{filter:"grayscale(0) contrast(1)",duration:0.12,ease:"none",immediateRender:false}},{a:.3f});'
                       f'tl.set("#bg",{{filter:"none"}},{a + 0.13:.3f});')
        self.flash(a, 0.55, "#FFFFFF")
        self.suono("transizione", da, 0.3)
        self.suono("transizione", a, 0.35)

    def dietro(self, e, faccia):
        """Parola dietro di te (rifatta il 10/12/2026): una parola in maiuscolo, lettere strette e grossissime (Anton),
        sopra la testa e dietro di te: la testa ne copre solo il fondo, la parola si legge tutta. Bianca sul
        buio, quasi nera sul chiaro. La stanza resta com'è, i sottotitoli restano, silenziosa.
        e = {"da": quando compare, "parola": "VIDEO", "a": quando sparisce} ("quando" vecchio = "da" se c'è).
        Come gancio: "da": 0 e c'è già dal primo fotogramma (circa 2,5 s); in mezzo al video sale di poco e va a fuoco
        sulla parola detta (circa 1,5-2 s)."""
        from PIL import ImageFont
        da = e.get("quando", e["da"])
        a = e.get("a", da + 2.0)
        sel = self.ritaglio(max(da - 0.1, 0), a + 0.1)
        self.font_extra("Anton-Regular.ttf")
        parola = e["parola"].upper()
        f = ImageFont.truetype(os.path.join(STUDIO, "font", "Anton-Regular.ttf"), 1000)
        largo = lambda caps: f.getlength(parola) * (caps / 0.86) / 1000 * 0.99   # Anton: maiuscole alte 0,86 em
        cs = [c for c in (faccia.get("campioni") or []) if da - 0.3 <= c["t"] <= a + 0.3 and c.get("h")]
        if cs:
            cs.sort(key=lambda c: c["t"])
            m = cs[len(cs) // 2]
            cx, fronte, alt = m["x"] + m["l"] / 2, min(c["y"] for c in cs), m["h"]
        else:
            cx, alt = 540, faccia["mento"] - faccia["occhi"] + 120
            fronte = faccia["occhi"] - alt * 0.32
        sposta = getattr(self, "sposta", 0)
        testa = fronte - 0.36 * alt          # la cima dei capelli
        caps = 360
        while largo(caps) > 960 and caps > 160:
            caps -= 8
        # la parola si deve leggere (Michael 10/12): sta sopra la testa e la testa ne copre solo il fondo (15%);
        # se sopra non c'è posto le lettere diventano più piccole, mai sotto la zona sicura in alto
        while caps > 160 and testa + 0.15 * caps - caps < 220:
            caps -= 8
        base = testa + 0.15 * caps
        cima = base - caps
        if cima < 220:
            cima, base = 220, 220 + caps
        larg = largo(caps)
        x = min(max(cx, 60 + larg / 2), 1020 - larg / 2)
        fondo = self.colore_dietro(da + 0.1, x - larg / 2, cima + sposta, x + larg / 2, base + sposta)
        colore = "rgba(20,20,20,.9)" if fondo is not None and _luce(fondo) > 0.45 else "rgba(255,255,255,.93)"
        n = len(self.camera)
        if not getattr(self, "css_dietro", False):
            self.css_dietro = True
            self.corpo.append("<style>@font-face{font-family:'AntonD';src:url('assets/Anton-Regular.ttf')}"
                              ".pdt{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;z-index:2;pointer-events:none;overflow:visible}</style>")
        self.camera.insert(0, f'<svg class="pdt" id="p{n}" viewBox="0 0 1080 1920" style="top:{sposta}px">'
                              f'<g id="p{n}g"><text x="{x:.0f}" y="{base:.0f}" text-anchor="middle" font-family="AntonD" '
                              f'font-size="{caps / 0.86:.0f}" letter-spacing="-2" fill="{colore}">{html.escape(parola)}</text></g></svg>')
        T = self.tl.append
        T(f'tl.set(["{sel}","#p{n}"],{{opacity:1}},{da:.3f});')
        if da > 0.05:   # in mezzo al video: sale di 40 px e va a fuoco
            T(f'tl.fromTo("#p{n}g",{{y:40,opacity:0,filter:"blur(10px)"}},{{y:0,opacity:1,filter:"blur(0px)",duration:.32,ease:"expo.out",immediateRender:false}},{da:.3f});')
        T(f'tl.to("#p{n}",{{opacity:0,duration:.25,ease:"power2.in"}},{a - 0.25:.3f});tl.set("{sel}",{{opacity:0}},{a:.3f});')
        # silenziosa, la stanza resta com'è e i sottotitoli restano


    def numero_dietro(self, e, faccia):
        """Numero dietro la testa (12/12/2026): mentre dici i punti di un elenco, di fianco alla testa compare un numero
        gigante (1, 2, 3...) nel colore del brand, un po' nascosto dietro di te: la testa ne copre un pezzetto, come se
        fosse sul muro. A ogni punto il numero cambia. I sottotitoli restano, silenzioso, niente foto.
        e = {"da", "a", "voci": [["L'obiettivo sporco", t], ...]} (o solo i secondi), da 2 a 9 punti."""
        from PIL import ImageFont
        da, a = e["da"], e["a"]
        voci = [v[1] if isinstance(v, (list, tuple)) else v for v in e.get("voci", [])][:9]
        q = len(voci)
        voci = [t if t is not None else da + k * (a - da) / max(q, 1) for k, t in enumerate(voci)]
        sel = self.ritaglio(max(da - 0.1, 0), a + 0.1)
        self.font_extra("Anton-Regular.ttf")
        f = ImageFont.truetype(os.path.join(STUDIO, "font", "Anton-Regular.ttf"), 1000)
        cs = [c for c in (faccia.get("campioni") or []) if da - 0.3 <= c["t"] <= a + 0.3 and c.get("h")]
        if cs:
            cs.sort(key=lambda c: c["t"])
            m = cs[len(cs) // 2]
            sx, dx, fronte, alt = m["x"], m["x"] + m["l"], min(c["y"] for c in cs), m["h"]
        else:
            sx, dx, alt = faccia["sinistra"], faccia["destra"], faccia["mento"] - faccia["occhi"] + 120
            fronte = faccia["occhi"] - alt * 0.32
        testa = fronte - 0.36 * alt
        caps = 520                                     # cifra alta 520 px: dalla cima della testa fin quasi agli occhi
        cima = max(220, testa - 60)
        base = cima + caps
        larg = max(f.getlength(str(k + 1)) for k in range(q)) * (caps / 0.86) / 1000
        destra = (1080 - dx) >= sx                     # dalla parte dove c'è più muro
        x = min(dx - larg * 0.22 + larg / 2, 1040 - larg / 2) if destra else max(sx + larg * 0.22 - larg / 2, 40 + larg / 2)
        sposta = getattr(self, "sposta", 0)
        fondo = self.colore_dietro(da + 0.1, x - larg / 2, cima + sposta, x + larg / 2, base + sposta)
        c = self.stile["colori"]
        colore = next((col for col in (c.get("accento_luce"), c.get("accento")) if col and fondo is not None and si_legge(col, fondo)), None)
        if colore is None:
            colore = "#141414" if fondo is not None and _luce(fondo) > 0.45 else "#FFFFFF"
        n = len(self.camera)
        if not getattr(self, "css_dietro", False):
            self.css_dietro = True
            self.corpo.append("<style>@font-face{font-family:'AntonD';src:url('assets/Anton-Regular.ttf')}"
                              ".pdt{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;z-index:2;pointer-events:none;overflow:visible}</style>")
        cifre = "".join(f'<g id="nd{n}c{k}" opacity="0"><text x="{x:.0f}" y="{base:.0f}" text-anchor="middle" font-family="AntonD" '
                        f'font-size="{caps / 0.86:.0f}" fill="{colore}">{k + 1}</text></g>' for k in range(q))
        self.camera.insert(0, f'<svg class="pdt" id="nd{n}" viewBox="0 0 1080 1920" style="top:{sposta}px">{cifre}</svg>')
        T = self.tl.append
        T(f'tl.set(["{sel}","#nd{n}"],{{opacity:1}},{da:.3f});')
        for k, t in enumerate(voci):
            t = max(t, da)
            T(f'tl.fromTo("#nd{n}c{k}",{{opacity:0,y:70,filter:"blur(12px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.38,ease:"expo.out",immediateRender:false}},{t:.3f});')
            fine = voci[k + 1] if k + 1 < q else a - 0.25
            T(f'tl.to("#nd{n}c{k}",{{opacity:0,y:-50,duration:.2,ease:"power2.in"}},{max(fine - 0.05, t + 0.3):.3f});')
        T(f'tl.set(["{sel}","#nd{n}"],{{opacity:0}},{a:.3f});')

    def commento(self, e, faccia):
        """Commento (rifatto il 19/12/2026 con le regole del riferimento che piace a Michael, codice nostro): sotto il
        mento sale il campo dei commenti, sulla parola detta la parola si scrive una lettera alla volta, si preme invia,
        il commento sale e diventa una bolla chiara con il cuore, poi i tre puntini, la tua risposta e il bottone nel
        colore del brand che pulsa. Il tutto sta in basso fino alla zona sicura; se sei inquadrato da vicino l'immagine
        sale un po' (come quando si apre la tastiera). Silenzioso.
        e = {"da": quando sale il campo, "parola": "INFO", "scrivi": quando dici la parola, "invia": (facoltativo),
        "risposta": "Te l'ho mandato in direct", "risposta_da": secondo (facoltativo), "chip": "Apri il link"
        (facoltativo), "a": quando sparisce}."""
        from PIL import ImageFont
        da, a, parola = e["da"], e.get("a", self.D), e["parola"].upper()
        scrivi = max(e.get("scrivi", da + 0.45), da + 0.3)
        gap = max(0.05, min(0.11, 0.09))
        fine_scrivi = scrivi + gap * (len(parola) - 1)
        invia = e.get("invia", fine_scrivi + 0.2)
        puntini = invia + 0.31
        risp = max(e.get("risposta_da", invia + 0.5), puntini + 0.15)
        link = risp + 0.34
        risposta, chip_t = e["risposta"], e.get("chip", "")
        c = self.stile.get("colori", {})
        acc = c.get("accento") or "#FAE67A"
        crema, inchiostro = "#FFF8EF", "#14161C"
        self.font_extra("InterTight.ttf")
        fpath = os.path.join(STUDIO, "font", "InterTight.ttf")
        def larg(t, px, peso=800):
            try:
                f = ImageFont.truetype(fpath, int(px))
                try:
                    f.set_variation_by_axes([peso])
                except Exception:
                    pass
                return f.getlength(t)
            except Exception:
                return len(t) * px * 0.58
        # misure di base (scala 1) e larghezze
        kw = larg(parola, 70) + 0.7 * len(parola)
        bub = 34 + larg("tu", 33, 600) + 18 + kw + 46
        row1 = 86 + 16 + bub + 24
        chip_w = (22 + 36 + 10 + larg(chip_t, 37) + 30) if chip_t else 0
        rb = 38 + larg(risposta, 42, 600) + (24 + chip_w if chip_t else 0) + 20
        row2 = 94 + 94 + rb
        tasti = [larg(ch, 62) + 5 for ch in parola]
        field_min = 120 + sum(tasti) + 46 + 84 + 16
        mento, cx = faccia["mento"], (faccia["sinistra"] + faccia["destra"]) / 2
        # la scala più grande (fino a 1,3) che entra fra il mento e la zona sicura, alzando l'immagine al massimo di 1,12
        sc, push = 1.3, 1.0
        while sc > 0.6:
            th = (114 + 12 + 120) * sc
            top = 1456 - th
            need = top - 20
            push = 1.0 if mento <= need else (1920 - need) / (1920 - mento)
            destra = 980 if top + th > 1155 else 1045
            if push <= 1.12 and max(row1, row2) * sc <= destra - 48 and field_min * sc <= destra - 48:
                break
            sc = round(sc - 0.02, 2)
        P = lambda v: round(v * sc, 1)
        tw = max(row1, row2) * sc
        x0 = min(max(cx - tw / 2, 48), destra - tw)
        fw = min(max(tw, field_min * sc, 640 * sc), destra - 48)
        fx = min(max(x0 + tw / 2 - fw / 2, 48), destra - fw)
        fy = top + th - P(116)
        y2 = top + P(114 + 12)
        n = len(self.corpo)
        volto = f"volto-{n}.jpg"   # la tua faccia nel tondo della risposta, dal fotogramma del video
        lato = faccia["destra"] - faccia["sinistra"]
        subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{da:.2f}", "-i", os.path.join(self.assets, "tagliato.mp4"),
                        "-frames:v", "1", "-vf", f"crop={lato}:{lato}:{faccia['sinistra']}:{max(faccia['occhi'] - lato // 2, 0)},scale=160:160",
                        os.path.join(self.assets, volto)], check=True)
        omino = lambda d, sfondo: (f'<svg width="{d}" height="{d}" viewBox="0 0 40 40" style="display:block;border-radius:50%;background:{sfondo}">'
                                   f'<circle cx="20" cy="15" r="7" fill="rgba(255,255,255,.85)"/><path d="M6 36c2-8 8-11 14-11s12 3 14 11" fill="rgba(255,255,255,.85)"/></svg>')
        freccia = lambda col, d: (f'<svg width="{d}" height="{d}" viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7" fill="none" stroke="{col}" '
                                  f'stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
        F = "font-family:'Inter Tight';"
        lettere = "".join(f'<span id="cm{n}k{i}" style="display:inline-block;width:{P(w)}px;opacity:0">{html.escape(ch)}</span>'
                          for i, (ch, w) in enumerate(zip(parola, tasti)))
        av1x, mid2 = x0 + P(43), y2 + P(60)
        ya, rad = top + P(57 + 43 + 10), P(28)
        filo = f"M{av1x:.1f} {ya:.1f} V{mid2 - rad:.1f} Q{av1x:.1f} {mid2:.1f} {av1x + rad:.1f} {mid2:.1f} H{x0 + P(86):.1f}"
        filo_l = round((mid2 - rad - ya) + rad * 1.6 + (P(86) - P(43) - rad) + 12)
        chip = (f'<div id="cm{n}ch" style="position:relative;display:inline-flex;align-items:center;gap:{P(10)}px;height:{P(80)}px;'
                f'padding:0 {P(30)}px 0 {P(22)}px;border-radius:{P(40)}px;background:{acc};color:{inchiostro};{F}font-weight:800;'
                f'font-size:{P(37)}px;letter-spacing:-.2px;margin-left:{P(24)}px;opacity:0;overflow:hidden">'
                f'<svg width="{P(36)}" height="{P(36)}" viewBox="0 0 24 24"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1" '
                f'fill="none" stroke="{inchiostro}" stroke-width="2.4" stroke-linecap="round"/></svg>{html.escape(chip_t)}'
                f'<i id="cm{n}sh" style="position:absolute;inset:0;background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.7) 50%,transparent 70%);transform:translateX(-110%)"></i></div>'
                ) if chip_t else ""
        self.corpo.append(
            f'<div id="cm{n}" style="position:absolute;inset:0;z-index:31;opacity:0;pointer-events:none">'
            f'<div id="cm{n}seat" style="position:absolute;inset:0;opacity:0;background:linear-gradient(180deg,rgba(8,9,12,0) {max(0, top - 230):.0f}px,'
            f'rgba(8,9,12,.30) {top + 60:.0f}px,rgba(8,9,12,.44) {min(1900, top + th + 60):.0f}px,rgba(8,9,12,.5) 1920px)"></div>'
            # il campo
            f'<div id="cm{n}f" style="position:absolute;left:{fx:.1f}px;top:{fy:.1f}px;width:{fw:.1f}px;height:{P(116)}px;border-radius:{P(58)}px;'
            f'background:rgba(20,22,28,.86);box-shadow:0 {P(14)}px {P(40)}px rgba(0,0,0,.4);opacity:0">'
            f'<div id="cm{n}ring" style="position:absolute;inset:-{P(3)}px;border-radius:{P(61)}px;border:{P(3)}px solid {acc};opacity:0"></div>'
            f'<div id="cm{n}av" style="position:absolute;left:{P(20)}px;top:{P(20)}px">{omino(P(76), "#3a3d46")}</div>'
            f'<div id="cm{n}ph" style="position:absolute;left:{P(134)}px;top:0;line-height:{P(116)}px;{F}font-weight:600;font-size:{P(40)}px;color:rgba(255,248,239,.5);opacity:0">Aggiungi un commento...</div>'
            f'<div style="position:absolute;left:{P(120)}px;top:0;line-height:{P(116)}px;{F}font-weight:800;font-size:{P(62)}px;color:{crema};white-space:nowrap">{lettere}</div>'
            f'<div id="cm{n}car" style="position:absolute;left:{P(119)}px;top:{P(30)}px;width:{P(4)}px;height:{P(56)}px;background:{acc};opacity:0"></div>'
            f'<div id="cm{n}in" style="position:absolute;right:{P(16)}px;top:{P(16)}px;width:{P(84)}px;height:{P(84)}px;border-radius:50%;background:rgba(255,255,255,.14);'
            f'display:flex;align-items:center;justify-content:center;opacity:0">'
            f'<div id="cm{n}on" style="position:absolute;inset:0;border-radius:50%;background:{acc};opacity:0"></div>'
            f'<div style="position:relative">{freccia(crema, P(42))}</div></div></div>'
            # il filo
            f'<svg style="position:absolute;left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920"><path id="cm{n}filo" d="{filo}" fill="none" '
            f'stroke="rgba(255,248,239,.62)" stroke-width="{P(4)}" stroke-linecap="round" stroke-dasharray="{filo_l}" stroke-dashoffset="{filo_l}"/></svg>'
            # il commento pubblicato
            f'<div id="cm{n}p" style="position:absolute;left:{x0:.1f}px;top:{top:.1f}px;height:{P(114)}px;display:flex;align-items:center;gap:{P(16)}px;opacity:0;transform-origin:12% 50%">'
            f'{omino(P(86), "#3a3d46")}'
            f'<div style="position:relative;display:flex;align-items:baseline;gap:{P(18)}px;padding:{P(14)}px {P(46)}px {P(16)}px {P(34)}px;border-radius:{P(40)}px;background:{crema};color:{inchiostro}">'
            f'<span style="{F}font-weight:600;font-size:{P(33)}px;opacity:.55">tu</span>'
            f'<span style="{F}font-weight:800;font-size:{P(70)}px;letter-spacing:.01em;line-height:1">{html.escape(parola)}</span>'
            f'<div id="cm{n}u" style="position:absolute;right:-{P(24)}px;top:-{P(14)}px;width:{P(52)}px;height:{P(52)}px;border-radius:50%;background:#fff;'
            f'box-shadow:0 {P(4)}px {P(12)}px rgba(0,0,0,.25);display:flex;align-items:center;justify-content:center">'
            f'<svg width="{P(34)}" height="{P(34)}" viewBox="0 0 24 24"><path d="M12 21s-8-5.2-8-11a4.6 4.6 0 0 1 8-3 4.6 4.6 0 0 1 8 3c0 5.8-8 11-8 11z" fill="#FF3B5C"/></svg></div></div></div>'
            # la risposta
            f'<div id="cm{n}r" style="position:absolute;left:{x0 + P(94):.1f}px;top:{y2:.1f}px;height:{P(120)}px;display:flex;align-items:center;gap:{P(16)}px">'
            f'<img id="cm{n}rav" src="assets/{volto}" style="width:{P(78)}px;height:{P(78)}px;border-radius:50%;object-fit:cover;border:{P(3)}px solid {crema}">'
            f'<div style="position:relative">'
            f'<div id="cm{n}d" style="position:absolute;left:0;top:{P(24)}px;display:flex;gap:{P(8)}px;padding:{P(20)}px {P(22)}px;border-radius:{P(30)}px;background:rgba(20,22,28,.86);opacity:0">'
            + "".join(f'<i id="cm{n}d{j}" style="display:block;width:{P(14)}px;height:{P(14)}px;border-radius:50%;background:rgba(255,248,239,.8)"></i>' for j in range(3)) +
            f'</div><div id="cm{n}rb" style="display:flex;align-items:center;padding:{P(20)}px {P(20)}px {P(20)}px {P(38)}px;border-radius:{P(60)}px;'
            f'background:rgba(20,22,28,.9);opacity:0;transform-origin:0% 62%">'
            f'<span id="cm{n}rt" style="{F}font-weight:600;font-size:{P(42)}px;letter-spacing:-.7px;color:{crema};white-space:nowrap;opacity:0">{html.escape(risposta)}</span>'
            f'{chip}</div></div></div></div>')
        T = self.tl.append
        sale = (fy - top) * 0.72
        T(f'tl.set("#cm{n}",{{opacity:1}},{da:.3f});'
          f'tl.set("#cm{n}p",{{y:{sale:.1f},scale:.84}},{da:.3f});'
          f'tl.to("#cm{n}seat",{{opacity:1,duration:.6,ease:"power1.out"}},{da:.3f});'
          f'tl.fromTo("#cm{n}f",{{opacity:0,y:{P(84)},scale:.94,filter:"blur(10px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:.56,ease:"expo.out",immediateRender:false}},{da:.3f});'
          f'tl.fromTo(["#cm{n}av","#cm{n}in"],{{scale:.5,opacity:0}},{{scale:1,opacity:1,duration:.34,ease:"back.out(2)",stagger:.07,immediateRender:false}},{da + 0.1:.3f});'
          f'tl.to("#cm{n}ph",{{opacity:1,duration:.2}},{da + 0.14:.3f});')
        fuoco = max(scrivi - 0.33, da + 0.3)
        T(f'tl.to("#cm{n}ring",{{opacity:1,duration:.2,ease:"power2.out"}},{fuoco:.3f});tl.to("#cm{n}ph",{{opacity:.55,duration:.2}},{fuoco:.3f});'
          f'tl.set("#cm{n}car",{{opacity:1}},{fuoco:.3f});')
        cum = 0
        for i, w in enumerate(tasti):
            t = scrivi + i * gap
            cum += w
            if i == 0:
                T(f'tl.set("#cm{n}ph",{{opacity:0}},{t:.3f});tl.to("#cm{n}on",{{opacity:1,duration:.12}},{t:.3f});')
            T(f'tl.fromTo("#cm{n}k{i}",{{opacity:0,scale:.4,y:{P(14)}}},{{opacity:1,scale:1,y:0,duration:.16,ease:"back.out(2.6)",immediateRender:false}},{t:.3f});'
              f'tl.set("#cm{n}car",{{x:{P(cum + 4)}}},{t:.3f});')
        # invia premuto, il commento parte
        T(f'tl.to("#cm{n}in",{{scale:.82,duration:.044,ease:"power2.in"}},{invia:.3f});tl.to("#cm{n}in",{{scale:1,duration:.16,ease:"back.out(3)"}},{invia + 0.05:.3f});'
          f'tl.set("#cm{n}car",{{opacity:0}},{invia:.3f});')
        tp = invia + 0.07
        T(f'tl.to("#cm{n}f",{{y:{P(16)},scale:.96,opacity:0,filter:"blur(8px)",duration:.12,ease:"power2.in"}},{tp:.3f});'
          f'tl.to("#cm{n}p",{{opacity:1,duration:.07,ease:"none"}},{tp + 0.07:.3f});tl.to("#cm{n}p",{{y:0,scale:1,duration:.46,ease:"back.out(1.6)"}},{tp + 0.07:.3f});'
          f'tl.fromTo("#cm{n}u",{{scale:0}},{{scale:1,duration:.34,ease:"back.out(3.2)",immediateRender:false}},{tp + 0.19:.3f});')
        # i puntini, poi la risposta e il bottone
        T(f'tl.to("#cm{n}filo",{{strokeDashoffset:0,duration:.22,ease:"power2.out"}},{max(puntini - 0.08, tp + 0.24):.3f});'
          f'tl.fromTo("#cm{n}rav",{{scale:0}},{{scale:1,duration:.32,ease:"back.out(2.2)",immediateRender:false}},{puntini:.3f});'
          f'tl.fromTo("#cm{n}d",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:{max(.04, min(.2, risp - puntini - .05)):.3f},ease:"back.out(2)",immediateRender:false}},{puntini + 0.03:.3f});')
        for j in range(3):
            for rip in range(max(1, int((risp - puntini - .1) / .42) + 1)):
                T(f'tl.to("#cm{n}d{j}",{{y:{P(-10)},duration:.09,ease:"power2.out",yoyo:true,repeat:1}},{puntini + .07 + j * .05 + rip * .42:.3f});')
        T(f'tl.set("#cm{n}d",{{opacity:0}},{risp:.3f});'
          f'tl.fromTo("#cm{n}rb",{{opacity:0,scale:.45}},{{opacity:1,scale:1,duration:.4,ease:"back.out(1.7)",immediateRender:false}},{risp:.3f});'
          f'tl.fromTo("#cm{n}rt",{{opacity:0,x:{P(-16)}}},{{opacity:1,x:0,duration:.3,ease:"power3.out",immediateRender:false}},{risp + 0.03:.3f});')
        if chip_t:
            T(f'tl.fromTo("#cm{n}ch",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2.4)",immediateRender:false}},{link:.3f});')
            if a - (link + 0.14) > 0.3:
                T(f'tl.to("#cm{n}sh",{{x:"220%",duration:{min(.55, a - link - .3):.3f},ease:"power2.inOut"}},{link + 0.14:.3f});')
            tpulse, k = link + 0.5, 0
            while tpulse + 0.62 < a - 0.25 and k < 3:   # "toccami": il bottone pulsa piano
                T(f'tl.to("#cm{n}ch",{{scale:1.05,duration:.14,ease:"power2.out"}},{tpulse:.3f});tl.to("#cm{n}ch",{{scale:1,duration:.36,ease:"back.out(2)"}},{tpulse + 0.145:.3f});')
                tpulse, k = tpulse + 1.1, k + 1
        # uscita
        T(f'tl.to(["#cm{n}p","#cm{n}r","#cm{n}filo"],{{opacity:0,y:{P(18)},filter:"blur(6px)",duration:.22,ease:"power2.in"}},{a - 0.25:.3f});'
          f'tl.to("#cm{n}seat",{{opacity:0,duration:.25}},{a - 0.25:.3f});tl.set("#cm{n}",{{opacity:0}},{a:.3f});')
        if push > 1.001:   # inquadratura stretta: l'immagine sale come quando si apre la tastiera, e torna giù alla fine
            T(f'tl.set("#cam",{{transformOrigin:"540px 1920px"}},{max(da - 0.09, 0):.3f});'
              f'tl.to("#cam",{{scale:{push:.4f},duration:.9,ease:"power3.inOut"}},{max(da - 0.08, 0):.3f});'
              f'tl.to("#cam",{{scale:1,duration:.4,ease:"power3.inOut"}},{a - 0.42:.3f});'
              f'tl.set("#cam",{{transformOrigin:"540px 960px"}},{a:.3f});')
        self.nascondi.append((da, a))

    def numero(self, e, faccia):
        """Numero gigante: il numero che dici compare enorme sul petto nel colore d'accento (bianco se sul video dietro non si legge), e sotto una riga
        in maiuscolo che cambia con le parole dopo. Entra in due colpi: il numero da sfocato a nitido, poi la riga.
        e = {"da": quando lo dici, "a": fine, "numero": "14,000", "righe": [["FOLLOWER", secondo], ["IN 7 GIORNI", secondo]],
        "sopra": "di cosa si parla"} (sopra: facoltativa, una riga piccola sopra il numero, al massimo 4 parole dette)."""
        da, a = e["da"], e["a"]
        self.font_extra("InterTight.ttf")
        n = len(self.corpo)
        c = self.stile["colori"]
        testo = str(e["numero"])
        dim = min(380, int(940 / max(len(testo) * 0.56 + 0.1, 1.2)))   # gigante davvero, ma sempre dentro i 940 px
        righe = e.get("righe", [])[:3]
        sopra = (e.get("sopra") or "").strip()
        y = min(faccia["mento"] + (150 if sopra else 110), 1180)   # la riga sopra non tocca il mento
        # tutto il blocco (riga sopra + numero + riga sotto) resta sopra la zona rossa di Instagram (1470 px):
        # prima il blocco sale (mai sopra il mento), poi se non basta il numero si fa un po' più piccolo (mai sotto 260 px):
        # così resta grande il più possibile (Michael, 11/12/2026)
        limite = 1470 - 15
        alto_sopra = 52 if sopra else 0
        alto_righe = 68 if righe else 0
        fondo = y + alto_sopra + dim * 0.9 + alto_righe
        if fondo > limite:
            y = max(int(y - (fondo - limite)), faccia["mento"] + 30)
        dim = max(min(dim, int((limite - y - alto_sopra - alto_righe) / 0.9)), min(dim, 260))
        # il colore del brand solo se si stacca da quello che c'è dietro (maglia, muro): sennò bianco (Michael, 08/12/2026)
        col = self.colore_leggibile(da + 0.3, (300, y + 50, 780, y + 50 + dim * 0.8), c["accento_luce"], c["accento"])
        if col not in (c["accento_luce"], c["accento"]):
            print(f"NUMERO {da:.1f} s: il tuo colore non si legge sul video dietro, il numero è "
                  f"{'giallo' if col == GIALLO else 'bianco' if col == '#FFFFFF' else 'scuro'}")
        self.corpo.append(f'<div class="nm" id="nm{n}" style="top:{y}px">'
                          + (f'<div class="nm-s" id="nm{n}s">{html.escape(sopra.upper())}</div>' if sopra else "")
                          + f'<div class="nm-n" id="nm{n}n" style="font-size:{dim}px;color:{col}">{html.escape(testo)}</div>'
                          + "".join(f'<div class="nm-r" id="nm{n}r{j}">{html.escape(r.upper())}</div>' for j, (r, _) in enumerate(righe))
                          + '</div>')
        self.tl.append(f'tl.set("#nm{n}",{{opacity:1}},{da:.3f});'
                       f'tl.fromTo("#nm{n}n",{{opacity:0,y:24,scale:1.08,filter:"blur(18px)"}},'
                       f'{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.34,ease:"power3.out",immediateRender:false}},{da:.3f});'
                       + (f'tl.fromTo("#nm{n}s",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.26,ease:"power2.out",immediateRender:false}},{da + 0.08:.3f});'
                          if sopra else "")
                       + f'tl.to("#nm{n}",{{opacity:0,y:-10,duration:0.2,ease:"power2.in"}},{a - 0.2:.3f});')
        if righe and righe[0][1] < da + 0.25:   # la prima riga arriva un attimo dopo il numero: due colpi, non uno
            righe = [[righe[0][0], da + 0.25]] + righe[1:]
        for j, (_, quando) in enumerate(righe):
            fine = righe[j + 1][1] if j + 1 < len(righe) else a
            self.tl.append(f'tl.set("#nm{n}r{j}",{{opacity:1}},{quando:.3f});tl.set("#nm{n}r{j}",{{opacity:0}},{fine:.3f});')
        # silenzioso: niente suono sul numero (Michael, 08/12/2026)
        self.nascondi.append((da, a))

    def etichette(self, e, faccia):
        """Fermo con etichette: con un lampo morbido l'immagine si ferma e si scurisce (la voce continua), e delle
        etichette crema numerate ti indicano con una linea sottile: le parole si scrivono una alla volta.
        e = {"quando": secondo del fermo, "a": quando riparte, "voci": [["testo", secondo], ...] (al massimo 3)}."""
        t, a = e["quando"], e["a"]
        self.font_extra("InterTight.ttf")
        n = len(self.corpo)
        nome = f"fermo-{n}.jpg"
        subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", os.path.join(self.assets, "tagliato.mp4"), "-frames:v", "1",
                        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", "-q:v", "3",
                        os.path.join(self.assets, nome)], check=True)
        self.camera.append(f'<img class="fermo" id="fe{n}c" src="assets/{nome}"><div class="fe-buio" id="fe{n}b"></div>')
        cx = (faccia["sinistra"] + faccia["destra"]) / 2
        cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
        # punto indicato -> etichetta: in cima alla testa (carta in alto a sinistra), sul petto (carta in basso a destra),
        # sulla spalla (carta in basso a sinistra). La linea parte dal bordo della carta più vicino al punto.
        posti = [((cx - 20, cima + 25), (50, max(cima - 330, 150)), "giu"),
                 ((cx + 90, faccia["mento"] + 160), (min(cx - 20, 1080 - 520), faccia["mento"] + 330), "su"),
                 ((faccia["sinistra"] + 30, faccia["mento"] + 110), (50, faccia["mento"] + 470), "su")]
        linee, carte = [], []
        for j, (testo, quando) in enumerate(e["voci"][:3]):
            (px, py), (lx, ly), lato = posti[j]
            ax = min(max(px, lx + 120), lx + 380)
            ay = ly + 96 if lato == "giu" else ly
            lung = math.hypot(px - ax, py - ay)
            linee.append(f'<line id="fe{n}l{j}" x1="{ax:.0f}" y1="{ay:.0f}" x2="{px:.0f}" y2="{py:.0f}" stroke-dasharray="{lung:.0f}" '
                         f'stroke-dashoffset="{lung:.0f}"/><g id="fe{n}o{j}" opacity="0"><circle cx="{px:.0f}" cy="{py:.0f}" r="17" class="anello"/>'
                         f'<circle cx="{px:.0f}" cy="{py:.0f}" r="9" class="punto"/></g>')
            parole = testo.split()
            carte.append(f'<div class="et" id="fe{n}k{j}" style="left:{lx}px;top:{ly}px"><span class="et-n">0{j + 1}</span>'
                         + "".join(f'<span class="et-p" id="fe{n}k{j}w{w}">{html.escape(p)}</span>' for w, p in enumerate(parole)) + '</div>')
            self.tl.append(f'tl.fromTo("#fe{n}k{j}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.18,ease:"power2.out",immediateRender:false}},{quando:.3f});'
                           f'tl.fromTo("#fe{n}l{j}",{{strokeDashoffset:{lung:.0f}}},{{strokeDashoffset:0,duration:0.3,ease:"power2.out",immediateRender:false}},{quando + 0.08:.3f});'
                           f'tl.fromTo("#fe{n}o{j}",{{opacity:0,scale:0.3,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.2,ease:"back.out(3)",immediateRender:false}},{quando + 0.32:.3f});')
            for w in range(len(parole)):   # le parole della carta arrivano una alla volta
                self.tl.append(f'tl.fromTo("#fe{n}k{j}w{w}",{{opacity:0}},{{opacity:1,duration:0.08,immediateRender:false}},{quando + 0.05 + w * 0.16:.3f});')
            self.suono("pop", quando, 0.35)
        self.corpo.append(f'<div class="fe" id="fe{n}"><svg width="1080" height="1920" class="fe-svg">{"".join(linee)}</svg>{"".join(carte)}</div>')
        self.tl.append(f'tl.set(["#fe{n}","#fe{n}c"],{{opacity:1}},{t:.3f});'
                       f'tl.fromTo("#fe{n}b",{{opacity:0}},{{opacity:1,duration:0.35,ease:"power2.out",immediateRender:false}},{t:.3f});'
                       f'tl.set(["#fe{n}","#fe{n}c","#fe{n}b"],{{opacity:0}},{a:.3f});')
        self.flash(t, 0.45, "#FFFFFF")
        self.suono("click", t, 0.5)
        self.nascondi.append((t, a))

    def neon(self, e, faccia):
        """Insegna al neon: la frase, scritta a mano come un tubo di vetro, è appesa al muro accanto alla tua testa.
        All'inizio è spenta, poi si accende sfarfallando, la stanza si abbassa e il muro attorno prende la sua luce.
        Tu resti davanti (ritaglio): se muovi le mani passano sopra la scritta.
        e = {"da": quando compare spenta, "quando": quando si accende (facoltativo), "a": quando si spegne,
        "testo": "più semplice" (2-3 parole: l'ultima va sulla seconda riga, sottolineata), "colore": "#FFD84A" (facoltativo:
        senza, il colore del brand; se lo stile non ne ha, giallo)}. Silenziosa (15/12/2026)."""
        da, a, testo = e["da"], e["a"], e["testo"].strip()
        quando = e.get("quando", da + 0.8)
        col = e.get("colore")   # deciso più sotto: il colore del brand se si legge sul muro, sennò giallo
        shutil.copy2(os.path.join(STUDIO, "font", "IndieFlower.ttf"), os.path.join(self.assets, "IndieFlower.ttf"))
        sel = self.ritaglio(da, a)
        parole = testo.split()
        righe = [" ".join(parole[:-1]), parole[-1]] if len(parole) > 1 else [testo]
        # dalla parte del muro con più spazio, accanto alla testa: grande quanto c'è posto (al massimo 60 px dietro la testa)
        sinistra = faccia["sinistra"] > 1080 - faccia["destra"]
        posto = (faccia["sinistra"] if sinistra else 1080 - faccia["destra"]) - 40 + 60
        lungo = max(max(len(r) for r in righe), 3)
        dim = max(min(118, int(posto / (lungo * 0.46 + 0.6))), 64)
        larg = lungo * dim * 0.46 + dim * 0.6
        x = max(faccia["sinistra"] + 60 - larg - 10, 30) if sinistra else min(faccia["destra"] - 60 + 10, 1080 - larg - 30)
        cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
        y = cima + 10
        if posto < 420:   # girato da vicino: di lato non c'è posto (usciva dal bordo), l'insegna va sopra la testa, su una riga
            vera = self.cima_testa(self.ultimo_ritaglio, (a - da) / 2) or cima   # la cima vera dei capelli
            righe = [testo]
            lungo = max(len(testo), 3)
            dim = max(min(130, int(940 / (lungo * 0.46 + 0.6))), 64)
            larg = lungo * dim * 0.46 + dim * 0.6
            x = (1080 - larg) / 2
            y = max(vera - dim * 1.25, 200)
        if not col:   # il neon si legge sempre grazie al bagliore: il colore del brand, sennò giallo
            c = self.stile.get("colori", {})
            col = c.get("accento_luce") or c.get("accento") or "#FFD84A"
        def insegna(classe, stile=""):
            r2 = (f'<br><span class="ne-r2">{html.escape(righe[1])}<i class="ne-sott"></i></span>' if len(righe) > 1 else "")
            return f'<div class="{classe}"{stile}>{html.escape(righe[0])}{r2}</div>'
        luce = f' style="color:#FFF6CF;text-shadow:0 0 3px #FFF8DC,0 0 9px {col},0 0 22px {col},0 0 46px {col}cc,0 0 90px {col}88"'
        n = len(self.camera)
        self.camera.insert(0,
            f'<div class="ne-alone" id="ne{n}a" style="left:{x + larg / 2 - 420:.0f}px;top:{y + dim - 380:.0f}px;'
            f'background:radial-gradient(closest-side,{col}99,{col}33 55%,{col}00)"></div>'
            f'<div class="neon" id="ne{n}" style="left:{x:.0f}px;top:{y:.0f}px;font-size:{dim}px">'
            + insegna("ne-spento") + f'<div class="ne-acceso" id="ne{n}o">' + insegna("", luce) + '</div></div>')
        stanza = "brightness(0.74) saturate(0.92)"
        T = self.tl.append
        T(f'tl.set("{sel}",{{opacity:1}},{da:.3f});tl.set("{sel}",{{opacity:0}},{a:.3f});'
          f'tl.fromTo("#ne{n}",{{opacity:0}},{{opacity:1,duration:0.2,immediateRender:false}},{da:.3f});'
          f'tl.fromTo("#ne{n}o",{{opacity:0}},{{keyframes:[{{opacity:0.85,duration:0.04}},{{opacity:0.2,duration:0.07}},{{opacity:0.95,duration:0.05}},'
          f'{{opacity:0.4,duration:0.1}},{{opacity:1,duration:0.06}},{{opacity:0.75,duration:0.06}},{{opacity:1,duration:0.1}}],immediateRender:false}},{quando:.3f});'
          f'tl.fromTo("#ne{n}a",{{opacity:0}},{{opacity:0.6,duration:0.5,immediateRender:false}},{quando + 0.1:.3f});'
          f'tl.fromTo(["#bg","{sel}"],{{filter:"brightness(1) saturate(1)"}},{{filter:"{stanza}",duration:0.55,ease:"power1.inOut",immediateRender:false}},{quando + 0.2:.3f});'
          f'tl.to(["#ne{n}","#ne{n}a"],{{opacity:0,duration:0.25}},{a - 0.25:.3f});'
          f'tl.to(["#bg","{sel}"],{{filter:"brightness(1) saturate(1)",duration:0.25}},{a - 0.25:.3f});')   # silenziosa

    def percorso(self, e):
        """Percorso su carta: taglio netto su un fondo verde scurissimo e il metodo si costruisce dall'alto in basso:
        un'etichetta piccola tra parentesi, un titolo in corsivo che entra lettera per lettera, poi i passi uniti da
        linee sottili (uno in grassetto, uno in corsivo, alternati). Un passo può crescere: "edits" -> "edits + posts".
        e = {"da", "a", "etichetta": "IL MIO METODO", "titolo": "dalle domande ai contatti",
        "passi": [["domande", secondo], ["+ contenuti", secondo, "stessa riga"], ["contatti", secondo]]}."""
        da, a = e["da"], e["a"]
        self.font_extra("InterTight.ttf")
        shutil.copy2(os.path.join(STUDIO, "font", "InstrumentSerif-Italic.ttf"), os.path.join(self.assets, "InstrumentSerif-Italic.ttf"))
        n = len(self.corpo)
        titolo = e.get("titolo", "")
        lettere = "".join(f'<span class="pc-l" id="pc{n}t{k}">{html.escape(c)}</span>' if c != " " else " " for k, c in enumerate(titolo))
        righe_tit = 1 if len(titolo) <= 16 else 2
        alto = 640 - (righe_tit - 1) * 50
        pezzi = [f'<div class="pc-lab" style="top:{alto}px">[{html.escape(e.get("etichetta", "IL METODO").upper())}]</div>',
                 f'<div class="pc-tit" style="top:{alto + 40}px">{lettere}</div>']
        k_lettera = 0
        import random
        caso = random.Random(len(titolo) * 7 + n)   # le lettere in corsivo affiorano in ordine sparso (sempre lo stesso)
        pos = [k for k, c in enumerate(titolo) if c != " "]
        ordine = pos[:]
        caso.shuffle(ordine)
        for i, k in enumerate(ordine):
            self.tl.append(f'tl.fromTo("#pc{n}t{k}",{{opacity:0}},{{opacity:1,duration:0.22,ease:"power1.out",immediateRender:false}},{da + 0.1 + i * 0.5 / max(len(ordine), 1):.3f});')
        y = alto + 40 + righe_tit * 100 + 20
        riga, j_riga = -1, 0
        for j, passo in enumerate(e.get("passi", [])[:5]):
            testo, quando = passo[0], passo[1]
            if len(passo) > 2 and riga >= 0:   # "stessa riga": si aggiunge al passo sopra
                pezzi.append(f'<span class="pc-agg" id="pc{n}p{j}"> {html.escape(testo)}</span>')
                pezzi[riga] = pezzi[riga].replace("</div>", pezzi.pop() + "</div>", 1)
            else:
                serif = j_riga % 2 == 1
                stile = "pc-passo serif" if serif else "pc-passo"
                pezzi.append(f'<div class="pc-filo" id="pc{n}f{j}" style="top:{y}px"></div>')
                if serif:   # parola in corsivo: le lettere affiorano in ordine sparso
                    lett = "".join(f'<span class="pc-l" id="pc{n}p{j}l{k}">{html.escape(c)}</span>' if c != " " else " " for k, c in enumerate(testo))
                    pezzi.append(f'<div class="{stile}" style="top:{y + 84}px"><span id="pc{n}p{j}">{lett}</span></div>')
                    pos = [k for k, c in enumerate(testo) if c != " "]
                    caso.shuffle(pos)
                    for i, k in enumerate(pos):
                        self.tl.append(f'tl.fromTo("#pc{n}p{j}l{k}",{{opacity:0}},{{opacity:1,duration:0.2,immediateRender:false}},{quando + i * 0.4 / max(len(pos), 1):.3f});')
                else:
                    pezzi.append(f'<div class="{stile}" style="top:{y + 84}px"><span id="pc{n}p{j}">{html.escape(testo)}</span></div>')
                riga = len(pezzi) - 1
                self.tl.append(f'tl.set("#pc{n}f{j}",{{scaleY:0}},{da:.3f});tl.fromTo("#pc{n}f{j}",{{scaleY:0}},{{scaleY:1,duration:0.3,ease:"power2.out",immediateRender:false}},{quando - 0.3:.3f});')
                y += 170
                j_riga += 1
            # le parole dritte compaiono di colpo sulla parola detta (taglio netto, niente dissolvenza)
            self.tl.append(f'tl.set("#pc{n}p{j}",{{opacity:0}},{da:.3f});tl.set("#pc{n}p{j}",{{opacity:1}},{quando:.3f});')
            self.suono("pop", quando, 0.3)
        self.corpo.append(f'<div class="pc" id="pc{n}">{"".join(pezzi)}</div>')
        self.tl.append(f'tl.set("#pc{n}",{{opacity:1}},{da:.3f});tl.set("#pc{n}",{{opacity:0}},{a:.3f});')
        self.suono("transizione", da - 0.1, 0.3)
        self.nascondi.append((da, a))

    def checklist(self, e, faccia):
        """Lista che si spunta: una scheda di vetro scuro con un titolo piccolo, il contatore "0 di 3" e una barra a
        segmenti; le righe sono vuote e ogni voce si scrive e si spunta quando la dici, la barra si riempie. Alla fine
        il bordo si accende e brillano due stelline. Sta sopra la testa se c'è posto (inquadrature larghe), se no
        sotto il mento, sempre dentro la zona sicura (si stringe un po' se serve). Colore del brand. Silenziosa
        (rifatta il 12/12/2026). e = {"da", "a", "titolo": "NIENTE PIÙ", "voci": [["Montatore", secondo], ...] (al massimo 4)}."""
        da, a = e["da"], e["a"]
        self.font_extra("InterTight.ttf")
        voci = [v if isinstance(v, (list, tuple)) else [v, None] for v in e["voci"]][:4]
        if not voci:
            return
        n = len(self.corpo)
        c = self.stile["colori"]
        acc = c.get("accento_luce") or c.get("accento") or "#F4E06D"
        voci = [[t, q if q is not None else da + 0.6 + j * 0.8] for j, (t, q) in enumerate(voci)]
        lunga = max(len(t) for t, _ in voci)
        dim = 52 if lunga <= 18 else max(36, int(52 * 18 / lunga))
        alt = 56 + 58 + 23 + len(voci) * 92 - 8            # bordi, testa, barra, righe: l'altezza vera della scheda
        cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
        if cima - 40 - 230 >= alt:                          # sopra la testa (zona sicura da 230 px)
            y, scala, sotto = int(cima - 40 - alt), 1.0, False
        else:                                               # sotto il mento, mai nella zona rossa in basso (1470)
            y = int(faccia["mento"] + 30)
            scala = min(1.0, (1455 - y) / alt)
            if scala < 0.8:
                y, scala = int(max(faccia["mento"] + 10, 1455 - alt * 0.8)), 0.8
            sotto = True
        segmenti = "".join(f'<i><b id="ck{n}s{j}" style="background:{acc}"></b></i>' for j in range(len(voci)))
        righe = "".join(f'<div class="ck-riga" id="ck{n}r{j}"><span class="ck-tondo" id="ck{n}o{j}"><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg></span>'
                        f'<span class="ck-vuoto" id="ck{n}v{j}"></span><span class="ck-tx" id="ck{n}t{j}" style="font-size:{dim}px">{html.escape(t)}</span></div>'
                        for j, (t, _) in enumerate(voci))
        self.corpo.append(f'<div class="ck-posto" style="top:{y}px;transform:scale({scala:.3f})"><div class="ck" id="ck{n}">'
                          f'<div class="ck-testa"><span class="ck-lab"><i style="background:{acc}"></i>'
                          f'{html.escape((e.get("titolo") or "TUTTO QUELLO CHE SERVE").upper())}</span><span class="ck-conta" id="ck{n}c">0 di {len(voci)}</span></div>'
                          f'<div class="ck-barra">{segmenti}</div>{righe}'
                          f'<em class="ck-stella" id="ck{n}x" style="color:{acc};text-shadow:0 0 14px {acc}">✦</em>'
                          f'<em class="ck-stella b" id="ck{n}y" style="color:{acc};text-shadow:0 0 14px {acc}">✦</em></div></div>')
        T = self.tl.append
        T(f'tl.fromTo("#ck{n}",{{opacity:0,y:16,scale:0.96,filter:"blur(12px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.45,ease:"power3.out",immediateRender:false}},{da:.3f});'
          f'tl.to("#ck{n}",{{opacity:0,y:-10,duration:0.25,ease:"power2.in"}},{a - 0.25:.3f});')
        for j, (_, quando) in enumerate(voci):
            quando = max(quando, da + 0.35)
            spunta = quando + 0.35
            dopo = voci[j + 1][1] if j + 1 < len(voci) else None
            T(f'tl.set("#ck{n}v{j}",{{display:"none"}},{quando:.3f});'
              f'tl.fromTo("#ck{n}t{j}",{{opacity:0,filter:"blur(8px)",x:-10}},{{opacity:1,filter:"blur(0px)",x:0,duration:0.3,ease:"power2.out",immediateRender:false}},{quando:.3f});'
              f'tl.set("#ck{n}r{j}",{{backgroundColor:"rgba(255,255,255,0.08)"}},{quando:.3f});'
              f'tl.set("#ck{n}t{j}",{{color:"{acc}"}},{spunta:.3f});'
              f'tl.set("#ck{n}o{j}",{{backgroundColor:"{acc}",borderColor:"{acc}"}},{spunta:.3f});tl.set("#ck{n}o{j} svg",{{opacity:1}},{spunta:.3f});'
              f'tl.fromTo("#ck{n}o{j}",{{scale:0.6}},{{scale:1,duration:0.3,ease:"back.out(3)",immediateRender:false}},{spunta:.3f});'
              f'tl.fromTo("#ck{n}s{j}",{{scaleX:0}},{{scaleX:1,duration:0.35,ease:"power2.out",immediateRender:false}},{spunta:.3f});'
              f'tl.set("#ck{n}c",{{textContent:"{j + 1} di {len(voci)}"}},{spunta:.3f});')
            if dopo is not None:   # la voce fatta torna bianca quando arriva la prossima; l'ultima resta nel colore
                T(f'tl.set("#ck{n}t{j}",{{color:"#FFFFFF"}},{max(dopo, spunta + 0.3):.3f});tl.set("#ck{n}r{j}",{{backgroundColor:"rgba(255,255,255,0)"}},{max(dopo, spunta + 0.3):.3f});')
        fine = min(max(voci[-1][1], da + 0.35) + 0.6, a - 0.4)
        T(f'tl.set("#ck{n}",{{borderColor:"{acc}",boxShadow:"0 0 0 3px {acc}40,0 20px 60px rgba(0,0,0,0.45)"}},{fine:.3f});'
          f'tl.set("#ck{n}c",{{backgroundColor:"{acc}",color:"#141414"}},{fine:.3f});'
          f'tl.fromTo(["#ck{n}x","#ck{n}y"],{{opacity:0,scale:0.2,rotate:0}},{{opacity:1,scale:1,rotate:90,duration:0.5,ease:"back.out(2)",immediateRender:false}},{fine:.3f});')
        # silenziosa, come tutti gli effetti rifatti (Michael, 08/12/2026)
        if sotto:
            self.nascondi.append((da, a))

    def contachilometri(self, e, faccia):
        """Contachilometri: in alto un pannello scuro con le cifre in caselle che girano come un contachilometri fino al
        numero detto (una lettera dopo, tipo la "s" di 100s, resta gialla), sotto una riga gialla e l'etichetta.
        Il numero dopo arriva grande e quello prima si fa piccolo a sinistra.
        e = {"da", "a", "numeri": [{"valore": "15", "etichetta": "DOMANDE", "sotto": "ogni mese", "da": secondo}, ...]}.
        Con "versione": "tabellone" (10/12/2026): niente pannello, in alto a sinistra il numero grande con un filo
        sottile accanto e l'etichetta piccola spaziata sopra; uno alla volta, circa 2,5 s ciascuno. Silenzioso."""
        if e.get("versione") == "tabellone":
            return self.tabellone(e, faccia)
        da, a = e["da"], e["a"]
        self.font_extra("InterTight.ttf")
        n = len(self.corpo)
        numeri = e["numeri"][:2]
        pezzi = []
        for k, nu in enumerate(numeri):
            celle = []
            for c, ch in enumerate(str(nu["valore"])):
                if ch.isdigit():
                    striscia = "".join(f"<b>{d % 10}</b>" for d in range(20 + int(ch) + 1))
                    celle.append(f'<span class="od-cella"><span class="od-str" id="od{n}k{k}c{c}">{striscia}</span></span>')
                else:
                    celle.append(f'<span class="od-segno">{html.escape(ch)}</span>')
            sotto = f'<div class="od-sotto" id="od{n}k{k}u">{html.escape(nu.get("sotto", "").upper())}</div>' if nu.get("sotto") else ""
            pezzi.append(f'<div class="od" id="od{n}k{k}"><div class="od-pann">{"".join(celle)}</div>'
                         f'<div class="od-lab"><span>{html.escape(nu.get("etichetta", "").upper())}</span></div>{sotto}</div>')
        self.corpo.append(f'<div class="ods" id="od{n}">{"".join(pezzi)}</div>')
        T = self.tl.append
        T(f'tl.set("#od{n}",{{opacity:1}},{da:.3f});tl.to("#od{n}",{{opacity:0,duration:0.25}},{a - 0.25:.3f});')
        for k, nu in enumerate(numeri):
            t = nu.get("da", da)
            T(f'tl.fromTo("#od{n}k{k}",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:0.3,ease:"power3.out",immediateRender:false}},{t - 0.3:.3f});')
            for c, ch in enumerate(str(nu["valore"])):
                if ch.isdigit():
                    passi = 20 + int(ch)
                    T(f'tl.fromTo("#od{n}k{k}c{c}",{{y:0,filter:"blur(5px)"}},{{y:{-passi * 200},filter:"blur(0px)",duration:{0.6 + c * 0.1:.2f},ease:"power3.out",immediateRender:false}},{t:.3f});')
            if nu.get("sotto"):
                T(f'tl.fromTo("#od{n}k{k}u",{{opacity:0}},{{opacity:1,duration:0.25,immediateRender:false}},{nu.get("sotto_da", t + 1.2):.3f});')
            if k > 0:   # quello prima si fa piccolo e va a sinistra
                T(f'tl.to("#od{n}k{k - 1}",{{scale:0.48,x:-420,y:-40,duration:0.4,ease:"power3.inOut"}},{t - 0.35:.3f});')
        # silenzioso (Michael, 10/12/2026)

    def tabellone(self, e, faccia):
        """Numero che conta, versione tabellone: vedi contachilometri()."""
        from grafica import GIALLO as _G
        self.font_extra("InterTight-ExtraBold.ttf")
        if not getattr(self, "css_tabellone", False):
            self.css_tabellone = True
            self.corpo.append("<style>@font-face{font-family:'InterTb';src:url('assets/InterTight-ExtraBold.ttf')}"
                              ".tbl{position:absolute;left:96px;top:250px;opacity:0;z-index:31;padding-left:26px;font-family:InterTb}"
                              ".tbl i{position:absolute;left:0;top:6px;bottom:6px;width:4px;border-radius:2px}"
                              ".tbl-e{font-size:32px;letter-spacing:.12em;line-height:1.2;margin-bottom:4px}"
                              ".tbl-n{font-size:170px;line-height:.92;letter-spacing:-.02em;font-variant-numeric:tabular-nums}</style>")
        n = len(self.corpo)
        col = self.stile.get("colori", {})
        filo = col.get("accento") or _G
        numeri = e["numeri"]
        for k, nu in enumerate(numeri):
            t0 = max(0.0, nu.get("da", e["da"]) - 2 / 30)
            t1 = t0 + 2.6
            if k + 1 < len(numeri):
                t1 = min(t1, max(t0 + 0.8, numeri[k + 1].get("da", t0 + 2.6) - 2 / 30 - 0.05))
            t1 = min(t1, e.get("a", t1))
            fondo = self.colore_dietro(t0 + 0.1, 96, 250, 520, 480)
            ink = "#141414" if fondo is not None and _luce(fondo) > 0.45 else "#FFFFFF"
            ombra = "none" if ink == "#141414" else "0 2px 12px rgba(0,0,0,.45)"
            eti = f'<div class="tbl-e">{html.escape(nu.get("etichetta", "").upper())}</div>' if nu.get("etichetta") else ""
            self.corpo.append(f'<div class="tbl" id="tbl{n}k{k}" style="color:{ink};text-shadow:{ombra}"><i style="background:{filo}"></i>'
                              f'{eti}<div class="tbl-n">{html.escape(str(nu["valore"]))}</div></div>')
            self.tl.append(f'tl.fromTo("#tbl{n}k{k}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,ease:"expo.out",immediateRender:false}},{t0:.3f});'
                           f'tl.to("#tbl{n}k{k}",{{opacity:0,duration:.2,ease:"power2.in"}},{t1:.3f});')

    def pillole(self, e, faccia):
        """Pillole in fila: mentre fai un elenco, sotto i sottotitoli compare una pillola con il bordo bianco per ogni
        cosa che nomini, una accanto all'altra. I sottotitoli restano. e = {"a": fine, "voci": [["brand", secondo], ...]}."""
        self.font_extra("InterTight.ttf")
        n = len(self.corpo)
        voci = e["voci"][:5]
        y = min(faccia["mento"] + 300, 1400)
        self.corpo.append(f'<div class="pl" id="pl{n}" style="top:{y}px">'
                          + "".join(f'<span class="pl-p" id="pl{n}p{j}">{html.escape(t)}</span>' for j, (t, _) in enumerate(voci)) + '</div>')
        self.tl.append(f'tl.set("#pl{n}",{{opacity:1}},{voci[0][1]:.3f});tl.to("#pl{n}",{{opacity:0,duration:0.25}},{e["a"] - 0.25:.3f});')
        for j, (_, quando) in enumerate(voci):
            self.tl.append(f'tl.fromTo("#pl{n}p{j}",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.28,ease:"back.out(2.4)",immediateRender:false}},{quando:.3f});')
            self.suono("pop", quando, 0.3)

    def caduta(self, e, faccia):
        """Post che cadono: dei post finti (come su Instagram) cadono dall'alto ai lati della testa, girando, e si
        fermano storti come buttati lì; poi spariscono. Per "a caso", "in disordine", "pubblichi senza un piano".
        e = {"da": quando cade il primo, "a": fine, "quanti": 4}."""
        da, a = e["da"], e["a"]
        n = len(self.corpo)
        quanti = max(2, min(e.get("quanti", 4), 6))
        cx = (faccia["sinistra"] + faccia["destra"]) / 2
        posti = [(-1, 0.0, -14), (1, 0.15, 11), (-1, 0.55, 8), (1, 0.7, -9), (-1, 1.1, -5), (1, 1.25, 13)][:quanti]
        pezzi = []
        for j, (lato, quota, gira) in enumerate(posti):
            x = max(30, min(cx - 470, 260)) if lato < 0 else min(1050 - 290, max(cx + 240, 600))
            x += (j // 2) * 30 * lato
            y = faccia["occhi"] - 120 + quota * 420
            # la foto del post è un fotogramma vero del video (momenti diversi), come i tuoi reel nella griglia
            foto = f"caduta-{n}-{j}.jpg"
            if not os.path.exists(os.path.join(self.assets, foto)):
                tot = durata(os.path.join(self.assets, "tagliato.mp4"))
                t_f = tot * (0.12 + 0.76 * j / max(quanti - 1, 1))
                subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{t_f:.2f}", "-i", os.path.join(self.assets, "tagliato.mp4"),
                                "-frames:v", "1", "-vf", "crop=1080:1350:0:200,scale=300:375", "-q:v", "4",
                                os.path.join(self.assets, foto)], capture_output=True)
            fondo = (f"url(assets/{foto}) center/cover" if os.path.exists(os.path.join(self.assets, foto))
                     else self.P["schede"][j % len(self.P["schede"])])
            pezzi.append(f'<div class="cd-p" id="cd{n}p{j}" style="left:{x:.0f}px;top:{y:.0f}px;--g:{gira}deg">'
                         f'<div class="cd-t"><i></i><b></b></div><div class="cd-f" style="background:{fondo}"></div>'
                         f'<div class="cd-b"><i></i><i></i><i></i></div></div>')
        self.corpo.append(f'<div class="cd" id="cd{n}">{"".join(pezzi)}</div>')
        self.tl.append(f'tl.set("#cd{n}",{{opacity:1}},{da:.3f});tl.to("#cd{n}",{{opacity:0,duration:0.3}},{a - 0.3:.3f});')
        self.suono_libreria("hyperframes/sparkle.mp3", da, 0.3)   # un solo fruscio luminoso, come nel 22 (non un pop per post)
        for j, (_, quota, gira) in enumerate(posti):
            t = da + j * 0.16
            self.tl.append(f'tl.fromTo("#cd{n}p{j}",{{y:-900,rotation:{-gira * 3},opacity:1}},'
                           f'{{y:0,rotation:{gira},duration:0.42,ease:"bounce.out",immediateRender:false}},{t:.3f});')

    def timbro(self, e, faccia):
        """Timbro rosso: sulla parola un grosso timbro di gomma (bordo doppio, lettere maiuscole, inchiostro un po'
        consumato) sbatte storto sul petto e resta lì. Per smontare un'idea: "NO", "A CASO", "SBAGLIATO".
        e = {"da": quando lo dici, "a": fine, "testo": "NO", "colore": facoltativo (rosso timbro)}."""
        import numpy as np
        from PIL import Image, ImageFilter
        da, a = e["da"], e["a"]
        self.font_extra("InterTight.ttf")
        n = len(self.corpo)
        testo = e.get("testo", "NO").upper()
        col = e.get("colore", "#E1262D")
        dim = 190 if len(testo) <= 3 else 150 if len(testo) <= 6 else 118 if len(testo) <= 9 else 92
        y = min(faccia["mento"] + 150, 1250)
        chiaro = self.si_confonde(col, da, y, dim + 60)   # timbro rosso su vestito rosso: inchiostro bianco, senza "multiply"
        if chiaro:
            col = "#FFFFFF"
        gira = e.get("gira", -11)
        if not os.path.exists(os.path.join(self.assets, "timbro-ruvido.png")):
            # inchiostro consumato: macchie chiare a caso, sempre le stesse (seme fisso), usate come maschera
            rng = np.random.default_rng(7)
            m = Image.fromarray((rng.random((180, 360)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6))
            v = np.array(m, dtype=float)
            v = (v - v.min()) / (v.max() - v.min())
            Image.fromarray(np.where(v > 0.30, 255, 0).astype(np.uint8)).resize((720, 360)).save(os.path.join(self.assets, "timbro-ruvido.png"))
        self.corpo.append(f'<div class="tb" id="tb{n}" style="top:{y}px;--g:{gira}deg"><div class="tb-in" id="tb{n}i" '
                          f'style="color:{col};border-color:{col};font-size:{dim}px'
                          f'{";mix-blend-mode:normal;filter:drop-shadow(0 4px 14px rgba(0,0,0,.55))" if chiaro else ""}">{html.escape(testo)}</div></div>')
        self.tl.append(f'tl.fromTo("#tb{n}i",{{opacity:0,scale:2.4}},{{opacity:0.92,scale:1,duration:0.13,ease:"power4.in",immediateRender:false}},{da - 0.13:.3f});'
                       f'tl.fromTo("#tb{n}i",{{scale:1}},{{scale:1.035,duration:0.06,yoyo:true,repeat:1,ease:"power1.out",immediateRender:false}},{da:.3f});'
                       f'tl.to("#tb{n}i",{{opacity:0,duration:0.2}},{a - 0.2:.3f});'
                       # il colpo fa tremare tutta l'immagine, come un pugno sul tavolo (margine: non tocca lo zoom)
                       f'tl.fromTo("#cam",{{marginTop:0}},{{keyframes:[{{marginTop:-18,duration:.05}},{{marginTop:12,duration:.06}},{{marginTop:-7,duration:.06}},{{marginTop:3,duration:.06}},{{marginTop:0,duration:.07}}],ease:"none",immediateRender:false}},{da:.3f});')
        self.suono_libreria("hyperframes/impact-bass-1.mp3", da - 0.02, 0.45)   # il colpo sordo del timbro sul tavolo
        self.nascondi.append((da, a))

    def segui(self, e, faccia):
        """Tasto Segui: sotto il mento spunta la scheda del tuo profilo (la tua foto, il nome, il tasto blu "Segui");
        un tocco lo preme e diventa "Seguito". Per il finale dei reel organici o quando dici "seguimi".
        e = {"da", "a", "tocco": secondo del tocco, "nome": "networkerdelfuturo", "sotto": "Networker del Futuro"}."""
        da, a = e["da"], e["a"]
        tocco = e.get("tocco", da + 1.2)
        self.font_extra("InterTight.ttf")
        n = len(self.corpo)
        # il profilo vero sta in DATI/profilo.json ({"nome", "sotto", "foto": "profilo.jpg"}, la foto accanto in DATI);
        # senza foto, un quadrato attorno alla tua faccia preso dal video in quel momento
        pp = os.path.join(DATI, "profilo.json")
        pf = json.load(open(pp, encoding="utf-8")) if os.path.exists(pp) else {}
        e = dict(pf, **e)
        foto = f"segui-{n}.jpg"
        vera = os.path.join(DATI, e["foto"]) if e.get("foto") else ""   # "foto": "" nel piano = la faccia dal video (profilo di un cliente)
        if os.path.exists(vera):
            subprocess.run([FFMPEG, "-v", "error", "-y", "-i", vera, "-vf", "scale=200:200:force_original_aspect_ratio=increase,crop=200:200",
                            "-q:v", "3", os.path.join(self.assets, foto)], check=True)
        else:
            lato = int((faccia["destra"] - faccia["sinistra"]) * 1.5)
            cx, cy = (faccia["sinistra"] + faccia["destra"]) / 2, (faccia["occhi"] + faccia["mento"]) / 2
            subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{max(da, 0):.3f}", "-i", os.path.join(self.assets, "tagliato.mp4"), "-frames:v", "1",
                            "-vf", f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
                                   f"crop={lato}:{lato}:{max(cx - lato / 2, 0):.0f}:{max(cy - lato / 2, 0):.0f},scale=200:200", "-q:v", "3",
                            os.path.join(self.assets, foto)], check=True)
        y = min(faccia["mento"] + 140, 1250)
        self.corpo.append(f'<div class="sg" id="sg{n}" style="top:{y}px"><img class="sg-f" src="assets/{foto}">'
                          f'<div class="sg-n"><b>{html.escape(e.get("nome", ""))}</b><span>{html.escape(e.get("sotto", ""))}</span></div>'
                          f'<div class="sg-b" id="sg{n}b"><span id="sg{n}s">Segui</span><span id="sg{n}t" style="display:none">Seguito</span></div>'
                          f'<i class="sg-tocco" id="sg{n}c"></i></div>')
        self.tl.append(f'tl.fromTo("#sg{n}",{{opacity:0,y:40,scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.35,ease:"back.out(1.7)",immediateRender:false}},{da:.3f});'
                       f'tl.fromTo("#sg{n}c",{{opacity:0.9,scale:0.2}},{{opacity:0,scale:1.6,duration:0.45,ease:"power2.out",immediateRender:false}},{tocco - 0.05:.3f});'
                       f'tl.fromTo("#sg{n}b",{{scale:1}},{{scale:0.9,duration:0.07,yoyo:true,repeat:1,immediateRender:false}},{tocco - 0.05:.3f});'
                       f'tl.set("#sg{n}b",{{backgroundColor:"#EFEFEF",color:"#111"}},{tocco + 0.02:.3f});'
                       f'tl.set("#sg{n}s",{{display:"none"}},{tocco + 0.02:.3f});tl.set("#sg{n}t",{{display:"inline"}},{tocco + 0.02:.3f});'
                       f'tl.to("#sg{n}",{{opacity:0,y:30,duration:0.25,ease:"power2.in"}},{a - 0.25:.3f});')
        self.nascondi.append((da, a))   # silenzioso (19/12/2026)

    def mappa(self, e, faccia):
        """Mappa: per un negozio, uno studio, un locale. Quando dici dove si trova, dal basso sale una scheda con la
        cartina vera della zona (OpenStreetMap), il segnaposto rosso cade sul punto e sotto ci sono nome e indirizzo.
        e = {"da", "a", "nome": "Lavana Mandiram", "indirizzo": "Via Risorgimento 31, San Lazzaro di Savena",
             "lat": 44.46, "lon": 11.40 (se mancano si cercano dall'indirizzo), "suono": false per nessun suono}."""
        import urllib.parse
        import urllib.request
        da, a = e["da"], e["a"]
        self.font_extra("InterTight.ttf")
        n = len(self.corpo)
        ua = {"User-Agent": "NDFCreatorStudio/0.1 (montaggio reel)"}
        lat, lon = e.get("lat"), e.get("lon")
        if lat is None or lon is None:
            q = urllib.parse.urlencode({"q": e["indirizzo"], "format": "json", "limit": 1})
            with urllib.request.urlopen(urllib.request.Request(f"https://nominatim.openstreetmap.org/search?{q}", headers=ua), timeout=20) as r:
                trovato = json.load(r)
            if not trovato:
                print(f"NOTA: indirizzo non trovato sulla mappa: {e['indirizzo']}")
                return
            lat, lon = float(trovato[0]["lat"]), float(trovato[0]["lon"])
        # cartina: 3x3 tasselli attorno al punto (zoom 17, vie e numeri leggibili), tagliata con il punto al centro
        L, H, z = 900, 440, 17
        cache = os.path.join(DATI, "immagini", f"mappa-{lat:.5f}-{lon:.5f}.png")
        if not os.path.exists(cache):
            from io import BytesIO
            from PIL import Image
            xt = (lon + 180) / 360 * 2 ** z
            yt = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * 2 ** z
            tela = Image.new("RGB", (256 * 5, 256 * 5))
            for i in range(-2, 3):
                for j in range(-2, 3):
                    url = f"https://tile.openstreetmap.org/{z}/{int(xt) + i}/{int(yt) + j}.png"
                    with urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=20) as r:
                        tela.paste(Image.open(BytesIO(r.read())).convert("RGB"), ((i + 2) * 256, (j + 2) * 256))
            px, py = (xt - int(xt) + 2) * 256, (yt - int(yt) + 2) * 256
            sc = 1.4   # un po' più grande: le scritte delle vie si leggono sul telefono
            w, h = L / sc, H / sc
            os.makedirs(os.path.dirname(cache), exist_ok=True)
            tela.crop((int(px - w / 2), int(py - h / 2), int(px + w / 2), int(py + h / 2))).resize((L, H), Image.LANCZOS).save(cache)
        shutil.copy2(cache, os.path.join(self.assets, f"mappa-{n}.png"))
        y = min(max(faccia["mento"] - 40, 820), 1460 - H - 170)
        pin = ('<svg viewBox="0 0 48 64" width="72" height="96"><path d="M24 2C12 2 3 11 3 23c0 16 21 38 21 38s21-22 21-38C45 11 36 2 24 2z" '
               'fill="#EA4335" stroke="#B3261E" stroke-width="2"/><circle cx="24" cy="23" r="8" fill="#7A1A12"/></svg>')
        self.corpo.append(f'<div class="mp" id="mp{n}" style="top:{y}px"><div class="mp-m"><img src="assets/mappa-{n}.png">'
                          f'<i class="mp-onda" id="mp{n}o"></i><div class="mp-pin" id="mp{n}p">{pin}</div>'
                          f'<small>© OpenStreetMap</small></div>'
                          f'<div class="mp-t"><b>{html.escape(e.get("nome", ""))}</b><span>{html.escape(e["indirizzo"])}</span></div></div>')
        self.tl.append(f'tl.fromTo("#mp{n}",{{opacity:0,y:80,scale:0.94}},{{opacity:1,y:0,scale:1,duration:0.5,ease:"power3.out",immediateRender:false}},{da:.3f});'
                       f'tl.fromTo("#mp{n}p",{{opacity:0,y:-160}},{{opacity:1,y:0,duration:0.45,ease:"bounce.out",immediateRender:false}},{da + 0.35:.3f});'
                       f'tl.fromTo("#mp{n}o",{{opacity:0.7,scale:0.2}},{{opacity:0,scale:1.4,duration:0.9,ease:"power2.out",repeat:2,immediateRender:false}},{da + 0.75:.3f});'
                       f'tl.to("#mp{n}",{{opacity:0,y:40,duration:0.3,ease:"power2.in"}},{a - 0.3:.3f});')
        if e.get("suono", True):
            self.suono("pop", da + 0.75, 0.2)
        self.nascondi.append((da, a))

    def tessere(self, e, faccia):
        """Nomi sul muro, uno alla volta: ogni nome è una tessera scura un po' storta che arriva grande e trasparente e
        sbatte sul muro DIETRO la testa (con i tratti dell'urto); quando arriva il nome dopo, quella di prima viene
        barrata in rosso e cade via; l'ultima viene barrata e vola via alla fine. Per "non ti serve X, Y, Z".
        e = {"a": fine, "voci": [["Programmi", secondo], ["Montatore", secondo], ...] (al massimo 4),
        "etichetta": riga piccola sotto ogni nome (facoltativa)}."""
        self.font_extra("InterTight.ttf")
        voci = e["voci"][:4]
        a = e["a"]
        t0 = voci[0][1]
        sel = self.ritaglio(t0 - 0.35, max(a, voci[-1][1] + 1.25) + 0.05)   # la persona ritagliata sta davanti alle tessere
        sx, dx, occhi, mento = faccia["sinistra"], faccia["destra"], faccia["occhi"], faccia["mento"]
        cima = occhi - (mento - occhi) * 1.1
        # i posti sul muro, a turno: di fianco alla testa a sinistra, in alto a destra, sopra la testa
        largo = max(len(t) for t, _ in voci) * 50 + 72          # quanto è larga la tessera più lunga (Inter Tight 900: ~0,68 em a lettera)
        # se non c'è posto di fianco alla testa la tessera si rimpicciolisce (la testa ne copre solo un angolo)
        f = max(0.6, min(1.0, (sx - 40 - 15) / largo, (1010 - dx - 15) / largo))
        largo *= f
        posti = [(max(sx - largo - 15, 40), occhi - 70, -4), (min(dx + 15, 1010 - largo), cima - 40, 3),
                 ((sx + dx - largo) / 2, max(cima - 190, 240), -2), (max(sx - largo * 0.85, 40), max(cima - 150, 240), 4)]
        etich = html.escape(e.get("etichetta", ""))
        lati = [(-1, -0.6), (1, -0.7), (0.4, -1), (-0.8, -0.9)]
        for j, (testo, quando) in enumerate(voci):
            x, y, gira = posti[j % len(posti)]
            m = len(self.camera)
            tratti = "".join(f'<i style="left:{math.cos(math.radians(k * 36 + 8)) * 270 - 3:.0f}px;top:{math.sin(math.radians(k * 36 + 8)) * 105 - 14:.0f}px;'
                             f'transform:rotate({k * 36 + 8 + 90}deg)"></i>' for k in range(10))   # i tratti dell'urto, tutto attorno
            self.camera.insert(0, f'<div class="ko" id="ko{m}" style="left:{x:.0f}px;top:{y:.0f}px;--g:{gira}deg;--f:{f:.2f}">'
                                  f'<div class="ko-urto" id="ko{m}u">{tratti}</div>'
                                  f'<b>{html.escape(testo)}</b>{f"<small>{etich}</small>" if etich else ""}'
                                  f'<i class="ko-riga" id="ko{m}r"></i></div>')
            via = voci[j + 1][1] if j + 1 < len(voci) else max(a - 0.55, quando + 0.6)   # quando arriva il nome dopo (o alla fine)
            dx_via, dy_via = lati[j % len(lati)]
            ultimo = j + 1 == len(voci)
            self.tl.append(f'tl.fromTo("#ko{m}",{{opacity:0.45,scale:1.6,rotation:{gira - 7}}},{{opacity:1,scale:1,rotation:{gira},duration:0.2,ease:"power3.in",immediateRender:false}},{quando - 0.2:.3f});'
                           f'tl.fromTo("#ko{m}u",{{opacity:1,scale:0.7}},{{opacity:0,scale:1.25,duration:0.3,ease:"power2.out",immediateRender:false}},{quando:.3f});'
                           f'tl.fromTo("#ko{m}r",{{scaleX:0}},{{scaleX:1,duration:0.12,ease:"power2.out",immediateRender:false}},{via - 0.08:.3f});'
                           + (f'tl.to("#ko{m}",{{x:{dx_via * 420:.0f},y:-260,rotation:{gira + 60 * (1 if dx_via > 0 else -1)},opacity:0,duration:0.45,ease:"power2.in"}},{via + 0.12:.3f});' if ultimo else
                              f'tl.to("#ko{m}",{{y:520,x:{dx_via * 80:.0f},rotation:{gira + 28 * (1 if dx_via > 0 else -1)},opacity:0,duration:0.5,ease:"power2.in"}},{via + 0.1:.3f});'))
            self.suono("pop", quando, 0.35)
            self.suono("transizione", via + 0.1, 0.2)
        fine = max(a, voci[-1][1] + 1.25)
        self.tl.append(f'tl.set("{sel}",{{opacity:1}},{t0 - 0.35:.3f});tl.set("{sel}",{{opacity:0}},{fine:.3f});')

    def classifica(self, e, faccia):
        """Classifica (tier list): sotto il mento compare una classifica S, A, B, C con delle voci già messe in basso;
        sulla parola chiave la voce giusta vola su fino alla riga S. Per i confronti: "il modo migliore", "funziona di più".
        e = {"da", "a", "titolo": "Cosa pubblicare", "voci": [["Post a caso", "C"], ...], "vola": ["Risposte alle domande", secondo]}."""
        self.font_extra("InterTight.ttf")
        n = len(self.corpo)
        da, a = e["da"], e["a"]
        righe = [("S", "#FF7F7F"), ("A", "#FFBF7F"), ("B", "#FFDF7F"), ("C", "#BFFF7F")]
        y = min(faccia["mento"] + 60, 1080)
        voci = {}
        for testo, riga in e.get("voci", []):
            voci.setdefault(riga, []).append(testo)
        html_righe = "".join(f'<div class="cl-r"><i style="background:{col}">{l}</i><div class="cl-v" id="cl{n}{l}">'
                             + "".join(f'<span>{html.escape(t)}</span>' for t in voci.get(l, [])) + '</div></div>' for l, col in righe)
        testo_vola, quando = e["vola"]
        self.corpo.append(f'<div class="cl" id="cl{n}" style="top:{y}px"><div class="cl-t">{html.escape(e.get("titolo", ""))}</div>{html_righe}'
                          f'<span class="cl-vola" id="cl{n}x">{html.escape(testo_vola)}</span></div>')
        self.tl.append(f'tl.fromTo("#cl{n}",{{opacity:0,y:50,scale:0.95}},{{opacity:1,y:0,scale:1,duration:0.35,ease:"back.out(1.5)",immediateRender:false}},{da:.3f});'
                       f'tl.fromTo("#cl{n}x",{{opacity:0,y:560,scale:0.8,rotation:-8}},{{opacity:1,y:440,scale:1,rotation:-4,duration:0.25,ease:"power2.out",immediateRender:false}},{quando - 0.45:.3f});'
                       f'tl.to("#cl{n}x",{{y:0,rotation:0,duration:0.42,ease:"back.out(1.4)"}},{quando - 0.2:.3f});'
                       f'tl.to("#cl{n}",{{opacity:0,y:30,duration:0.25,ease:"power2.in"}},{a - 0.25:.3f});')
        self.suono("pop", da, 0.25)
        self.suono_libreria("hyperframes/whoosh-short.mp3", quando - 0.25, 0.25)
        self.suono("ding", quando + 0.2, 0.35, se_manca="pop")
        self.nascondi.append((da, a))

    def prima_dopo(self, e, faccia):
        """Prima e dopo: lo schermo mostra il "prima" (senza colori e senza grafica, o un video/foto dato) con la targhetta
        scura "prima"; una linea bianca con la maniglia sbuca da destra, torna indietro e poi spazza verso sinistra
        scoprendo il "dopo" (il reel vero) con la targhetta nel colore del brand. Silenzioso (14/12/2026). e = {"da": quando appare il prima, "quando": la parola
        dello scambio, "prima": file video o foto (facoltativo), "testi": ["prima", "dopo"]}."""
        self.font_extra("InterTight.ttf")
        n = len(self.camera)
        da, quando = e["da"], e["quando"]
        fine = quando + 0.95
        t1, t2 = (e.get("testi") or ["prima", "dopo"])[:2]
        c = self.stile["colori"]
        acc = c.get("accento") or GIALLO
        scritta = "#111" if _luce(_rgb(acc)) > 0.35 else "#fff"
        src = e.get("prima")
        if src and not os.path.isabs(src):
            src = trova(src)
        if src and os.path.exists(src) and src.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            nome = f"prima-{n}{os.path.splitext(src)[1]}"
            shutil.copy2(src, os.path.join(self.assets, nome))
            strato = f'<img class="pd-v" src="assets/{nome}">'
        elif src and os.path.exists(src):
            nome = f"prima-{n}.mp4"
            shutil.copy2(src, os.path.join(self.assets, nome))
            strato = (f'<video class="pd-v" src="assets/{nome}" muted playsinline data-start="{da:.3f}" data-media-start="0" '
                      f'data-duration="{fine - da:.3f}"></video>')
        else:   # il prima di serie: lo stesso video, spento, come appena girato
            strato = (f'<video class="pd-v pd-spento" src="assets/tagliato.mp4" muted playsinline data-start="{da:.3f}" '
                      f'data-media-start="{da:.3f}" data-duration="{fine - da:.3f}"></video>')
        self.camera.append(f'<div class="pd" id="pd{n}" style="--x:1080px">{strato}<i class="pd-l"></i><b class="pd-m">‹ ›</b>'
                           f'<span class="pd-t1" id="pd{n}t1">{html.escape(t1)}</span><span class="pd-t2" id="pd{n}t2" style="background:{acc};color:{scritta}">{html.escape(t2)}</span></div>')
        self.tl.append(f'tl.set("#pd{n}",{{opacity:1}},{da:.3f});'
                       f'tl.to("#pd{n}",{{"--x":"860px",duration:0.35,ease:"power2.out"}},{quando - 0.75:.3f});'
                       f'tl.to("#pd{n}",{{"--x":"990px",duration:0.3,ease:"power2.inOut"}},{quando - 0.4:.3f});'
                       f'tl.to("#pd{n}",{{"--x":"-60px",duration:0.85,ease:"power2.inOut"}},{quando - 0.1:.3f});'
                       # le targhette non escono dai bordi: il "dopo" arriva quando la linea è passata, il "prima" se ne va
                       f'tl.set("#pd{n}t2",{{opacity:0}},{da:.3f});tl.to("#pd{n}t2",{{opacity:1,duration:0.2}},{quando + 0.15:.3f});'
                       f'tl.to("#pd{n}t1",{{opacity:0,duration:0.2}},{quando + 0.3:.3f});'
                       f'tl.set("#pd{n}",{{opacity:0}},{fine:.3f});')

    def grafico(self, e, faccia):
        """Grafico che sale: sul muro dietro di te si disegna un grafico con i giorni in alto e la griglia; la linea
        bianca va piatta con piccole onde, poi sulla parola piega e sale gialla e luminosa fino in cima, con una
        targhetta. Silenzioso (13/12/2026), nel colore del brand se si legge sul muro (se no giallo, poi bianco).
        e = {"da", "a", "quando": la parola della salita, "etichetta": "CRESCITA ↗",
        "giorni": ["L","M","M","G","V","S","D"]}."""
        self.font_extra("InterTight.ttf")
        da, a, quando = e["da"], e["a"], e["quando"]
        quando = max(min(quando, a - 1.6), da + 1.0)   # la salita resta sullo schermo almeno 1,6 s (Michael 14/12)
        giorni = e.get("giorni") or ["L", "M", "M", "G", "V", "S", "D"]
        k = len(giorni)
        sel = self.ritaglio(da, a)
        n = len(self.camera)
        x0, x1, ytop, ybase = 160, 920, 345, 1080   # margini larghi: il grafico sta nella camera e lo zoom lo allarga
        xs = [x0 + j * (x1 - x0) / (k - 1) for j in range(k)]
        piega = k - 2   # la salita sta a destra della testa, non dietro
        c = self.stile["colori"]
        acc = self.colore_leggibile(quando, (xs[piega] - 40, ytop, x1 + 40, 900), c.get("accento_luce") or c.get("accento"), c.get("accento") or GIALLO)
        scuro = "#111" if _luce(_rgb(acc)) > 0.35 else "#fff"
        ys = [760 + (14 if j % 2 else -10) * (j > 0) for j in range(piega + 1)]
        ys += [ytop + 120]
        griglia = "".join(f'<line x1="{x:.0f}" y1="{ytop + 40}" x2="{x:.0f}" y2="{ybase}"/>' for x in xs)
        griglia += "".join(f'<line x1="{x0 - 30}" y1="{y}" x2="{x1 + 30}" y2="{y}"/>' for y in range(ytop + 80, ybase + 1, 110))
        lettere = "".join(f'<text id="gf{n}g{j}" x="{x:.0f}" y="{ytop}">{html.escape(g)}</text>' for j, (g, x) in enumerate(zip(giorni, xs)))
        piatta = " ".join(f"{x:.0f},{y:.0f}" for x, y in zip(xs[:piega + 1], ys[:piega + 1]))
        sale = " ".join(f"{x:.0f},{y:.0f}" for x, y in zip(xs[piega:], ys[piega:]))
        luce = sale + f" {xs[-1]:.0f},{ybase} {xs[piega]:.0f},{ybase}"
        lp = sum(math.hypot(xs[j + 1] - xs[j], ys[j + 1] - ys[j]) for j in range(piega))
        ls = sum(math.hypot(xs[j + 1] - xs[j], ys[j + 1] - ys[j]) for j in range(piega, k - 1))
        punti = "".join(f'<circle id="gf{n}p{j}" cx="{x:.0f}" cy="{y:.0f}" r="9" class="{"gf-pg" if j >= piega else "gf-pb"}"{f' style="fill:{acc};filter:drop-shadow(0 0 10px {acc})"' if j >= piega else ""}/>' for j, (x, y) in enumerate(zip(xs, ys)))
        et = html.escape(e.get("etichetta", "CRESCITA ↗"))
        self.camera.insert(0, f'<div class="gf" id="gf{n}"><svg viewBox="0 0 1080 1920" width="1080" height="1920">'
                              f'<defs><linearGradient id="gf{n}lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{acc}" stop-opacity=".35"/>'
                              f'<stop offset="1" stop-color="{acc}" stop-opacity="0"/></linearGradient></defs>'
                              f'<g class="gf-gr">{griglia}</g><g class="gf-le">{lettere}</g>'
                              f'<polygon id="gf{n}lu" points="{luce}" fill="url(#gf{n}lg)" opacity="0"/>'
                              f'<polyline id="gf{n}a" points="{piatta}" class="gf-a" stroke-dasharray="{lp:.0f}" stroke-dashoffset="{lp:.0f}"/>'
                              f'<polyline id="gf{n}b" points="{sale}" class="gf-b" style="stroke:{acc};filter:drop-shadow(0 0 14px {acc})" stroke-dasharray="{ls:.0f}" stroke-dashoffset="{ls:.0f}"/>'
                              f'<line id="gf{n}d" x1="{xs[piega]:.0f}" y1="{ytop + 70}" x2="{xs[piega]:.0f}" y2="{ys[piega]:.0f}" class="gf-d" style="stroke:{acc}" opacity="0"/>'
                              f'{punti}</svg><span class="gf-et" id="gf{n}e" style="left:{xs[piega]:.0f}px;top:{ytop + 25}px;background:{acc};color:{scuro}">{et}</span></div>')
        tl = [f'tl.set("{sel}",{{opacity:1}},{da:.3f});tl.set("{sel}",{{opacity:0}},{a:.3f});',
              f'tl.fromTo("#gf{n}",{{opacity:0}},{{opacity:1,duration:0.35}},{da:.3f});',
              # la stanza si abbassa un po': su un muro chiaro il grafico prima si vedeva appena
              f'tl.fromTo("#bg",{{filter:"brightness(1)"}},{{filter:"brightness(0.58) saturate(0.8)",duration:0.35,immediateRender:false}},{da:.3f});'
              f'tl.to("#bg",{{filter:"brightness(1) saturate(1)",duration:0.3}},{a - 0.3:.3f});tl.set("#bg",{{filter:"none"}},{a:.3f});',
              f'tl.to("#gf{n}a",{{strokeDashoffset:0,duration:{max(quando - da - 0.4, 0.4):.2f},ease:"none"}},{da + 0.3:.3f});',
              f'tl.to("#gf{n}b",{{strokeDashoffset:0,duration:0.6,ease:"power2.in"}},{quando:.3f});',
              f'tl.to("#gf{n}lu",{{opacity:1,duration:0.4}},{quando + 0.3:.3f});',
              f'tl.set("#gf{n}g{piega}",{{fill:"{acc}"}},{quando:.3f});',
              f'tl.to("#gf{n}d",{{opacity:1,duration:0.2}},{quando + 0.35:.3f});',
              f'tl.fromTo("#gf{n}e",{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2)",immediateRender:false}},{quando + 0.4:.3f});',
              f'tl.to("#gf{n}",{{opacity:0,duration:0.3}},{a - 0.3:.3f});']
        span = max(quando - da - 0.4, 0.4)
        for j in range(k):
            t = da + 0.3 + span * j / piega if j <= piega else quando + 0.6
            tl.append(f'tl.fromTo("#gf{n}p{j}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.15,transformOrigin:"center",immediateRender:false}},{t:.3f});')
        self.tl.append("".join(tl))

    def muro(self, e, faccia):
        """Muro di titoli: il muro dietro di te si riempie di ritagli che dicono tutti la stessa cosa: titoli di giornale,
        una chat di gruppo, una ricerca che si scrive, il post di qualcuno, con la parola chiave evidenziata in giallo.
        Dietro piccoli e sfocati, davanti grandi. e = {"da", "a", "chiave": "networker", "titoli": ["...", ...] (4-8),
        "cerca": "testo della ricerca", "autore": "Un creator" (facoltativo, il nome sul post)}. Silenzioso."""
        self.font_extra("InterTight.ttf")
        self.font_extra("PlayfairDisplay.ttf")
        da, a = e["da"], e["a"]
        chiave = e.get("chiave", "")
        titoli = e["titoli"][:8]
        sel = self.ritaglio(da, a)
        n = len(self.camera)

        def evid(t):
            t = html.escape(t)
            return re.sub(f"(?i)({re.escape(html.escape(chiave))})", r"<em>\1</em>", t) if chiave else t
        # dove sta la testa in questi secondi (i campioni della faccia): i ritagli grandi non ci vanno sopra
        camp = [c for c in faccia.get("campioni", []) if da - 0.3 <= c["t"] <= a + 0.3 and c.get("h")]
        if camp:
            hl = min(c["x"] for c in camp) - 25
            hr = max(c["x"] + c["l"] for c in camp) + 25
            ht = min(c["y"] - 0.36 * c["h"] for c in camp)
        else:
            hl, hr = faccia["sinistra"] - 25, faccia["destra"] + 25
            ht = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
        cx = (hl + hr) / 2
        # dietro: tanti ritagli piccoli e sfocati che coprono tutto il muro, in una griglia un po' mossa
        rng = __import__("random").Random(11)
        dietro = []
        fondo_muro = max(faccia["mento"] - 60, 700)
        righe = max(4, int((fondo_muro - 30) / 118))   # fitti ma non troppo (Michael 10/12: "esagerato un pochino")
        k = 0
        for rr in range(righe):
            for cc in range(5):
                x = -60 + cc * 232 + (116 if rr % 2 else 0) + rng.uniform(-25, 25)
                y = 30 + rr * (fondo_muro - 30) / righe + rng.uniform(-18, 18)
                t = titoli[k % len(titoli)]
                scuro = k % 4 == 3
                dietro.append(f'<div class="mu-p{" mu-s" if scuro else ""}" id="mu{n}d{k}" style="left:{x:.0f}px;top:{y:.0f}px;width:{rng.uniform(200, 260):.0f}px;--g:{rng.uniform(-7, 7):.1f}deg">'
                              f'{evid(t)}</div>')
                k += 1
        quanti = k
        # davanti: la ricerca in alto, due ritagli grandi sopra la testa, un post e un video ai lati; ognuno
        # rimpicciolito quanto serve per stare nello spazio libero, mai sopra la faccia
        cerca = e.get("cerca", "")
        alto_cerca = 150
        y_su = alto_cerca + (100 if cerca else 0)
        spazio_su = ht - 20 - y_su                               # altezza libera sopra la testa
        s_su = max(0.5, min(1.0, spazio_su / 230, 500 / 400))
        largo_su = 400 * s_su
        forme = [
            (30, y_su, -4, s_su, f'<div class="mu-g mu-gn"><small>NOTIZIE</small><b>{evid(titoli[0])}</b></div>'),
            (1050 - largo_su, y_su + 10, 3, s_su, f'<div class="mu-g mu-gc"><small>CHAT DI GRUPPO</small><b>{evid(titoli[1 % len(titoli)])}</b></div>'),
        ]
        s_dx = min(1.0, (1055 - hr) / 400)
        if s_dx >= 0.55:
            forme.append((hr, max(ht + 60, y_su + 240 * s_su), 3, s_dx,
                          f'<div class="mu-g mu-gp"><div class="mu-a"><i></i>{html.escape(e.get("autore", "Un creator"))}</div>'
                          f'<b>{evid(titoli[2 % len(titoli)])}</b><div class="mu-ic"><i></i><i></i><i></i></div></div>'))
        s_sx = min(1.0, (hl - 25) / 330)
        if s_sx >= 0.55:
            forme.append((hl - 330 * s_sx, max(ht + 160, y_su + 260 * s_su), -2, s_sx,
                          f'<div class="mu-g mu-gv"><b>{evid(titoli[3 % len(titoli)])}</b><div class="mu-play"><i></i></div></div>'))
        davanti = [f'<div class="mu-f" id="mu{n}f{j}" style="left:{x:.0f}px;top:{y:.0f}px;--g:{g}deg">{h}</div>' for j, (x, y, g, sc, h) in enumerate(forme)]
        if cerca:
            davanti.append(f'<div class="mu-f mu-cerca" id="mu{n}c" style="left:{max(20, min(cx - 280, 1080 - 40 - 22 * len(cerca) - 90)):.0f}px;top:{alto_cerca}px">'
                           f'<i>⌕</i><span id="mu{n}ct"></span><b class="mu-car"></b></div>')
        # il muro dietro si scurisce e perde colore, così i ritagli saltano fuori (la persona ritagliata resta davanti)
        self.camera.insert(0, f'<div class="mu" id="mu{n}"><div class="mu-buio" id="mu{n}b"></div>{"".join(dietro)}{"".join(davanti)}</div>')
        tl = [f'tl.set("{sel}",{{opacity:1}},{da:.3f});tl.set("{sel}",{{opacity:0}},{a:.3f});tl.set("#mu{n}",{{opacity:1}},{da:.3f});',
              f'tl.fromTo("#mu{n}b",{{opacity:0}},{{opacity:1,duration:0.35,ease:"power1.out",immediateRender:false}},{da:.3f});']
        for j in range(quanti):
            tl.append(f'tl.fromTo("#mu{n}d{j}",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:0.18,ease:"power2.out",immediateRender:false}},{da + j * 1.0 / max(quanti, 1):.3f});')   # tutti dentro in circa un secondo
        for j, f in enumerate(forme):
            t = da + 0.5 + j * 0.28
            sc = f[3]
            tl.append(f'tl.fromTo("#mu{n}f{j}",{{opacity:0,scale:{sc * 1.25:.3f},y:-20}},{{opacity:1,scale:{sc:.3f},y:0,duration:0.25,ease:"back.out(1.6)",immediateRender:false}},{t:.3f});')
        if cerca:
            t = da + 0.4
            tl.append(f'tl.fromTo("#mu{n}c",{{opacity:0,y:-15}},{{opacity:1,y:0,duration:0.2,immediateRender:false}},{t:.3f});'
                      f'scrivi("#mu{n}ct",{json.dumps(cerca)},{t + 0.2:.3f},{t + 0.2 + 0.05 * len(cerca):.3f});')
        tl.append(f'tl.to("#mu{n}",{{opacity:0,duration:0.3}},{a - 0.3:.3f});')
        self.tl.append("".join(tl))   # silenzioso (Michael, 08/12/2026)

    def etichetta(self, e, faccia):
        """Etichetta attaccata: un cartellino giallo (parola piccola sopra, parola grande, riga scura sotto) attaccato di
        fianco alla testa, un po' storto, che ti segue quando ti muovi. Con "dove": "petto" sta sul petto con una freccia
        disegnata che punta alla faccia. e = {"da", "a", "piccolo": "IL", "grande": "METODO", "sotto": "...", "dove": "testa"}."""
        self.font_extra("InterTight.ttf")
        da, a = e["da"], e["a"]
        n = len(self.camera)
        petto = e.get("dove") == "petto"
        gr = html.escape(e.get("grande", "").upper())
        if petto:
            dentro = (f'<svg class="et2-fr" viewBox="0 0 60 70"><path id="et2{n}fr" d="M10 66 C 18 40, 30 22, 48 8 M34 8 L48 8 L46 22" '
                      f'stroke-dasharray="120" stroke-dashoffset="120"/></svg><div class="et2-c">{gr}</div>')
        else:
            dentro = (f'<div class="et2-c">{f"<small>{html.escape(e["piccolo"].upper())}</small>" if e.get("piccolo") else ""}{gr}</div>'
                      + (f'<div class="et2-s" id="et2{n}s">{html.escape(e["sotto"])}</div>' if e.get("sotto") else ""))
        self.camera.append(f'<div class="et2{" et2-petto" if petto else ""}" id="et2{n}">{dentro}</div>')
        # segue la testa: i campioni della faccia (ogni mezzo secondo) diventano tappe dell'etichetta
        camp = [c for c in faccia.get("campioni", []) if da - 0.5 <= c["t"] <= a + 0.5] or \
               [{"t": da, "x": faccia["sinistra"], "y": faccia["occhi"] - 90, "l": faccia["destra"] - faccia["sinistra"]}]
        def posto(c):
            return (c["x"] + c["l"] * 0.3, c["y"] + c["l"] * 1.35) if petto else (c["x"] + c["l"] * 0.92, c["y"] - c["l"] * 0.05)
        x, y = posto(camp[0])
        if not petto:   # la parola grande si rimpicciolisce quanto serve per stare tra la testa e il bordo
            spazio = 1050 - max(posto(c)[0] for c in camp)
            dim = max(44, min(84, (spazio - 50) / max(len(gr) * 0.68, 1)))
            self.camera[-1] = self.camera[-1].replace('class="et2-c"', f'class="et2-c" style="font-size:{dim:.0f}px"', 1)
        tl = [f'tl.set("#et2{n}",{{x:{x:.0f},y:{y:.0f}}},{da:.3f});',
              f'tl.fromTo("#et2{n}",{{opacity:0,scale:0.4,rotation:{-14 if not petto else 8}}},{{opacity:1,scale:1,rotation:{-5 if not petto else 2},duration:0.3,ease:"back.out(2.2)",immediateRender:false}},{da:.3f});']
        for c1, c2 in zip(camp, camp[1:]):
            if c2["t"] <= da or c1["t"] >= a:
                continue
            x, y = posto(c2)
            t = max(c1["t"], da)
            tl.append(f'tl.to("#et2{n}",{{x:{x:.0f},y:{y:.0f},duration:{max(c2["t"] - t, 0.05):.2f},ease:"sine.inOut"}},{t:.3f});')
        if petto:
            tl.append(f'tl.to("#et2{n}fr",{{strokeDashoffset:0,duration:0.35,ease:"power2.out"}},{da + 0.25:.3f});')
        elif e.get("sotto"):
            tl.append(f'tl.fromTo("#et2{n}s",{{opacity:0,y:-10}},{{opacity:1,y:0,duration:0.25,immediateRender:false}},{da + 0.5:.3f});')
        tl.append(f'tl.to("#et2{n}",{{opacity:0,scale:0.8,duration:0.2}},{a - 0.2:.3f});')
        self.tl.append("".join(tl))
        self.suono("pop", da, 0.3)

    def prompt(self, e, faccia):
        """Prompt che si scrive: sul petto un riquadro di vetro con la scritta "prompt" sul bordo, e dentro si scrive da
        solo quello che dici di scrivere, con il cursore. e = {"da", "a", "testo": "...", "scrivi_da": secondo,
        "scrivi_a": secondo, "etichetta": "prompt"}."""
        da, a = e["da"], e["a"]
        self.font_extra("InterTight.ttf")
        n = len(self.corpo)
        testo = e["testo"]
        scrivi_da = e.get("scrivi_da", da + 0.3)
        scrivi_a = e.get("scrivi_a", min(scrivi_da + 0.06 * len(testo), a - 0.6))
        y = min(faccia["mento"] + 150, 1280)
        dim = 58 if len(testo) <= 22 else 46 if len(testo) <= 44 else 38
        self.corpo.append(f'<div class="pr2" id="pr{n}" style="top:{y}px"><span class="pr2-lab">{html.escape(e.get("etichetta", "prompt"))}</span>'
                          f'<div class="pr2-tx" style="font-size:{dim}px"><span id="pr{n}t"></span><span class="pr2-car" id="pr{n}c"></span></div></div>')
        self.tl.append(f'tl.fromTo("#pr{n}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.25,ease:"power2.out",immediateRender:false}},{da:.3f});'
                       f'scrivi("#pr{n}t",{json.dumps(testo)},{scrivi_da:.3f},{scrivi_a:.3f});'
                       f'tl.fromTo("#pr{n}c",{{opacity:1}},{{opacity:0,duration:0.25,repeat:{max(int((a - da) / 0.25), 1)},yoyo:true,immediateRender:false}},{da:.3f});'
                       f'tl.to("#pr{n}",{{opacity:0,duration:0.2}},{a - 0.2:.3f});')
        self.suono("tastiera", scrivi_da, 0.3, dur=scrivi_a - scrivi_da)
        self.nascondi.append((da, a))

    def targhetta(self, e, faccia):
        """Targhetta fissa in alto: un riquadro del colore d'accento sopra la testa, con il tema del video su due righe
        (la prima in grassetto, la seconda in corsivo). Entra sfocata e resta fino alla fine (o fino ad "a").
        e = {"da": secondo, "riga1": "Il metodo NDF", "riga2": "spiegato semplice", "a": facoltativo}.
        Con "versione": "testatina" (10/12/2026) niente riquadro: lettere bianche grosse e spesse in maiuscolo, larghe, su due
        righe con un filo sottile sotto ognuna, come l'intestazione di una pagina (scure se dietro è chiaro). Silenziosa."""
        if e.get("versione") == "testatina":
            return self.testatina(e, faccia)
        self.font_extra("InterTight.ttf")
        self.font_extra("InstrumentSerif-Italic.ttf")
        n = len(self.corpo)
        da, a = e["da"], min(e.get("a", self.D), self.D)
        cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95   # la cima della testa
        y = int(min(max(cima - 230, 250), 420))   # sopra la testa, mai nella fascia alta che Instagram copre
        righe = f'<b>{html.escape(e["riga1"])}</b>' + (f'<i>{html.escape(e["riga2"])}</i>' if e.get("riga2") else "")
        colore = e.get("colore", self.stile["colori"]["accento"])
        self.corpo.append(f'<div class="tg" id="tg{n}" style="top:{y}px;background:{colore}">{righe}</div>')
        self.tl.append(f'tl.fromTo("#tg{n}",{{opacity:0,y:-14,scale:0.94,filter:"blur(10px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",'
                       f'duration:0.4,ease:"power2.out",immediateRender:false}},{da:.3f});')
        if a < self.D - 0.1:
            self.tl.append(f'tl.to("#tg{n}",{{opacity:0,duration:0.25}},{a - 0.25:.3f});')
        # silenziosa (Michael, 10/12/2026)

    def testatina(self, e, faccia):
        """Targhetta, versione testatina: vedi targhetta()."""
        self.font_extra("InterTight-ExtraBold.ttf")
        n = len(self.corpo)
        da, a = e["da"], min(e.get("a", self.D), self.D)
        cs = faccia.get("campioni") or []
        testa = min((c["y"] - 0.36 * c["h"] for c in cs if c.get("h")), default=faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95)
        y = int(min(max(testa - 190, 230), 420))   # sopra la testa, mai nella fascia alta che Instagram copre
        col = "#FFFFFF"
        fondo = self.colore_dietro(da + 0.2, 250, y, 830, y + 160)
        if fondo is not None and _luce(fondo) > 0.55:
            col = "#161616"
        righe = [x for x in (e.get("riga1", ""), e.get("riga2", "")) if x]
        html_r = "".join(f'<div style="border-bottom:3px solid {col}">{html.escape(x.upper())}</div>' for x in righe)
        if not getattr(self, "css_testatina", False):
            self.css_testatina = True
            self.corpo.append("<style>@font-face{font-family:'InterTe';src:url('assets/InterTight-ExtraBold.ttf')}"
                              ".tt{position:absolute;left:0;right:0;text-align:center;z-index:31;opacity:0;font-family:InterTe;"
                              "font-size:46px;letter-spacing:.1em;line-height:1;text-shadow:0 1px 10px rgba(0,0,0,.4)}"
                              ".tt-b{display:inline-block}.tt-b div{padding:0 0 14px .1em;margin-bottom:16px}</style>")
        self.corpo.append(f'<div class="tt" id="tt{n}" style="top:{y}px;color:{col}"><div class="tt-b">{html_r}</div></div>')
        self.tl.append(f'tl.fromTo("#tt{n}",{{opacity:0,y:-8}},{{opacity:1,y:0,duration:0.35,ease:"power2.out",immediateRender:false}},{da:.3f});')
        if a < self.D - 0.1:
            self.tl.append(f'tl.to("#tt{n}",{{opacity:0,duration:0.25}},{a - 0.25:.3f});')

    def popup(self, e, faccia):
        """Pop-up (dal reel di esempio 05): quando nomini un'app o una cosa, compare una notifica come quelle del
        telefono, con l'icona, il nome in grassetto, il messaggio e "ora"; scende dall'alto (o sale da sotto i
        sottotitoli con "dove": "basso") e poi se ne va. e = {"da", "a", "app": "ChatGPT", "testo": "...",
        "icona": nome di ICONE (facoltativo; se no l'iniziale dell'app), "colore": sfondo dell'icona, "dove": "alto"|"basso"}.
        "forma": "adesivo" = l'adesivo domande delle storie Instagram ("testo" in alto, "Scrivi qualcosa..." sotto)."""
        self.font_extra("InterTight.ttf")
        n = len(self.corpo)
        da, a = e["da"], e["a"]
        basso = e.get("dove") == "basso"
        y = min(faccia["mento"] + 330, 1420) if basso else 250
        col = e.get("colore", self.stile["colori"]["accento"])
        logo = LOGHI_APP.get(e.get("app", "").lower().replace(" ", ""))
        if logo and not e.get("icona"):
            col = logo[0]
        if e.get("forma") == "adesivo":
            self.corpo.append(f'<div class="pop-ad" id="pop{n}" style="top:{y}px"><div class="pop-ad-t">{html.escape(e.get("testo", "Fammi una domanda"))}</div>'
                              f'<div class="pop-ad-c">Scrivi qualcosa…</div></div>')
            self.tl.append(f'tl.fromTo("#pop{n}",{{opacity:0,scale:0.4,rotate:-6}},{{opacity:1,scale:1,rotate:-3,duration:0.4,ease:"back.out(2)",immediateRender:false}},{da:.3f});'
                           f'tl.to("#pop{n}",{{opacity:0,scale:0.8,duration:0.22,ease:"power2.in"}},{a - 0.22:.3f});')
            self.suono("pop", da, 0.35)
            return
        ico = (f'<svg viewBox="0 0 64 64">{ICONE[e["icona"]]}</svg>' if e.get("icona") in ICONE
               else f'<svg viewBox="0 0 64 64" style="width:58px;height:58px">{logo[1]}</svg>' if logo
               else html.escape(e.get("app", "?")[:1].upper()))
        self.corpo.append(f'<div class="pop" id="pop{n}" style="top:{y}px"><i class="pop-ico" style="background:{col};{"border-radius:18px" if logo else ""}">{ico}</i>'
                          f'<div class="pop-tx"><b>{html.escape(e.get("app", ""))}</b><span>{html.escape(e.get("testo", ""))}</span></div>'
                          f'<em>ora</em></div>')
        dy = 60 if basso else -60
        self.tl.append(f'tl.fromTo("#pop{n}",{{opacity:0,y:{dy},scale:0.96}},{{opacity:1,y:0,scale:1,duration:0.35,ease:"back.out(1.6)",immediateRender:false}},{da:.3f});'
                       f'tl.to("#pop{n}",{{opacity:0,y:{dy},duration:0.25,ease:"power2.in"}},{a - 0.25:.3f});')
        self.suono("ding", da, 0.3, se_manca="pop")

    def barrate(self, e, faccia):
        """Icone barrate: sopra la testa spuntano i riquadri di alcuni programmi, un po' storti, e poi una X disegnata a
        mano li cancella uno dopo l'altro ("senza nessun programma"). e = {"da": secondo, "barra": secondo della prima X,
        "a": fine, "icone": ["forbici", "pellicola", "timeline"]} (icone: nomi di ICONE, 1-4).
        Con "barra": false le icone spuntano e basta, senza X: "l'ho fatto con Claude" -> "icone": ["claude"]."""
        n = len(self.corpo)
        da, a = e["da"], e["a"]
        nomi = (e.get("icone") or ["forbici", "pellicola", "timeline"])[:4]
        cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
        y = int(min(max(cima - 250, 260), 440))
        piastre = [("#FFFFFF", "#111111"), ("#141414", self.P["acc"]), ("#141414", "#FFB547"), ("#FFFFFF", "#3F7BFF")]
        storti = [-7, 4, 8, -4]
        x_col = e.get("colore", self.P["acc"])
        pezzi = []
        for j, nome in enumerate(nomi):
            fondo, segno = LOGHI.get(nome, piastre[j % 4])
            pezzi.append(f'<div class="br-i" id="br{n}i{j}" style="transform:rotate({storti[j % 4]}deg)">'
                         f'<div class="br-p" style="background:{fondo};color:{segno}"><svg viewBox="0 0 64 64">{ICONE.get(nome, ICONE["stella"])}</svg></div>'
                         f'<svg class="br-x" viewBox="0 0 100 100"><path id="br{n}i{j}a" d="M10 12L90 88" pathLength="1" stroke="{x_col}"/>'
                         f'<path id="br{n}i{j}b" d="M90 10L12 90" pathLength="1" stroke="{x_col}"/></svg></div>')
        self.corpo.append(f'<div class="br" id="br{n}" style="top:{y}px">{"".join(pezzi)}</div>')
        T = self.tl.append
        T(f'tl.set("#br{n}",{{opacity:1}},{da:.3f});tl.to("#br{n}",{{opacity:0,duration:0.2}},{a - 0.2:.3f});')
        barra = e.get("barra", da + 1.0)
        for j in range(len(nomi)):
            T(f'tl.fromTo("#br{n}i{j}",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2.2)",immediateRender:false}},{da + j * 0.08:.3f});')
            if barra is False:
                continue
            t = barra + j * 0.2
            T(f'tl.fromTo("#br{n}i{j}a",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:0.1,ease:"none",immediateRender:false}},{t:.3f});'
              f'tl.fromTo("#br{n}i{j}b",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:0.1,ease:"none",immediateRender:false}},{t + 0.1:.3f});')
            self.suono("click", t, 0.3, se_manca="pop")
        self.suono("pop", da, 0.25)

    def telefono3d(self, e, faccia):
        """Telefono 3D: un telefono vero, inclinato, vola accanto a te e mostra una chat: l'intestazione dell'app, i
        messaggi che arrivano e una scheda con un bottone giallo che viene toccato sulla parola giusta.
        e = {"da", "a", "app": "ChatGPT", "messaggi": [["testo", secondo, "io"|"app"], ...],
        "scheda": {"etichetta": "RISPOSTA", "titolo": "15 domande pronte", "bottone": "Copia", "da": secondo},
        "tocco": secondo (facoltativo), "fatto": "Copiato" (facoltativo)}."""
        da, a = e["da"], e["a"]
        self.font_extra("InterTight.ttf")
        n = len(self.corpo)
        destra = 1080 - faccia["destra"] >= faccia["sinistra"]
        # grande quanto il posto accanto alla testa (tra 0.7 e 1 volte il telefono intero da 400 px)
        posto = (1080 - faccia["destra"]) if destra else faccia["sinistra"]
        scala = max(0.7, min(1.0, (posto - 10) / 400))
        larg = 400 * scala
        x = (1080 - larg - 16) if destra else 16
        y = max(faccia["occhi"] - 420 * scala, 120)
        msg = "".join(f'<div class="tf-m {"io" if (m[2] if len(m) > 2 else "io") == "io" else "app"}" id="tf{n}m{j}">{html.escape(m[0])}</div>'
                      for j, m in enumerate(e.get("messaggi", [])[:3]))
        sc = e.get("scheda")
        scheda = ""
        if sc:
            scheda = (f'<div class="tf-sch" id="tf{n}k"><div class="tf-sl">✦ {html.escape(sc.get("etichetta", "RISPOSTA").upper())}</div>'
                      f'<div class="tf-st">{html.escape(sc["titolo"])}</div>'
                      f'<div class="tf-bot" id="tf{n}b"><span id="tf{n}bt">{html.escape(sc.get("bottone", "Approva"))}</span></div>'
                      f'<i class="tf-onda" id="tf{n}o"></i></div>')
        self.corpo.append(
            f'<div class="tf-scena" style="left:{x:.0f}px;top:{y:.0f}px;transform:scale({scala:.2f});transform-origin:0 0"><div class="tf" id="tf{n}" style="transform-origin:{"0" if destra else "100%"} 50%">'
            f'<div class="tf-isola"></div><div class="tf-stato"><b>9:41</b><span>▮▮▮ ◠ ▭</span></div>'
            f'<div class="tf-testa"><span class="tf-av">✦</span><div><b>{html.escape(e.get("app", "Assistente"))}</b><small><i></i>Online</small></div></div>'
            f'<div class="tf-chat">{msg}{scheda}</div><div class="tf-scrivi">Messaggio<span>↑</span></div><i class="tf-riflesso"></i></div></div>')
        giro = -14 if destra else 14
        T = self.tl.append
        T(f'tl.fromTo("#tf{n}",{{opacity:0,x:{300 if destra else -300},rotationY:{giro * 3},rotationX:6,scale:0.85}},'
          f'{{opacity:1,x:0,rotationY:{giro},rotationX:4,scale:1,duration:0.6,ease:"power3.out",immediateRender:false}},{da:.3f});'
          f'tl.to("#tf{n}",{{y:-14,duration:{max((a - da - 1) / 2, 0.3):.2f},ease:"sine.inOut",yoyo:true,repeat:1}},{da + 0.6:.3f});'
          f'tl.to("#tf{n}",{{opacity:0,x:{260 if destra else -260},rotationY:{giro * 3},duration:0.4,ease:"power3.in"}},{a - 0.4:.3f});')
        for j, m in enumerate(e.get("messaggi", [])[:3]):
            T(f'tl.fromTo("#tf{n}m{j}",{{opacity:0,y:14,scale:0.96}},{{opacity:1,y:0,scale:1,duration:0.25,ease:"power2.out",immediateRender:false}},{m[1]:.3f});')
            self.suono("pop", m[1], 0.25)
        if sc:
            T(f'tl.fromTo("#tf{n}k",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,ease:"power3.out",immediateRender:false}},{sc["da"]:.3f});')
            self.suono("ding", sc["da"], 0.25)
            if e.get("tocco"):
                t = e["tocco"]
                T(f'tl.fromTo("#tf{n}o",{{opacity:0.8,scale:0.2}},{{opacity:0,scale:2.4,duration:0.6,ease:"power2.out",immediateRender:false}},{t:.3f});'
                  f'tl.fromTo("#tf{n}b",{{scale:1}},{{keyframes:[{{scale:0.92,duration:0.08}},{{scale:1,duration:0.12}}],immediateRender:false}},{t:.3f});'
                  f'tl.set("#tf{n}b",{{backgroundColor:"#F4E06D",color:"#141414"}},{t + 0.08:.3f});'
                  f'tl.set("#tf{n}bt",{{textContent:"✓ {e.get("fatto", "Fatto")}"}},{t + 0.08:.3f});')
                self.suono("click", t, 0.45)
        self.suono("transizione", da, 0.3)

    def orbita(self, e, faccia):
        """Orbita: le copertine dei tuoi reel ti girano attorno su un'ellisse, passano dietro di te (ritaglio) e davanti,
        più piccole e scure quando sono dietro. e = {"da", "a", "immagini": ["file.jpg", ...] (facoltativo: senza,
        prende un fotogramma dai tuoi reel già montati), "giri": 1}."""
        da, a = e["da"], e["a"]
        cart = os.path.dirname(self.reel)
        copertine = []
        for k, f in enumerate(e.get("immagini", [])[:7]):
            # come lo schermo: il file dato, nel lavoro, in DATI/immagini o DATI/clip (prima lo cercava tra i suoni e
            # fermava tutto il montaggio, 18/12/2026)
            src = next((q for q in (f, os.path.join(cart, f), os.path.join(DATI, "immagini", f), os.path.join(DATI, "clip", f))
                        if os.path.isfile(q)), None)
            if src:
                dest = f"orbita-{k}.jpg"
                subprocess.run([FFMPEG, "-v", "error", "-y", "-i", src, "-vf", "scale=300:534:force_original_aspect_ratio=increase,crop=300:534",
                                "-frames:v", "1", os.path.join(self.assets, dest)], check=True)
                copertine.append(dest)
        if len(copertine) < 5:   # i reel già montati, uno per lavoro, un fotogramma a un terzo
            import glob
            lavori = sorted({os.path.dirname(os.path.dirname(v)) for v in glob.glob(os.path.join(os.path.dirname(cart), "*", "finale", "*.mp4"))
                             if os.path.dirname(os.path.dirname(v)) != cart})
            for k, lav in enumerate(lavori):
                if len(copertine) >= 7:
                    break
                v = sorted(glob.glob(os.path.join(lav, "finale", "*.mp4")))[-1]
                for quota in (0.3, 0.6):
                    if len(copertine) >= 7:
                        break
                    dest = f"orbita-r{k}-{int(quota * 10)}.jpg"
                    subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{durata(v) * quota:.2f}", "-i", v, "-vf",
                                    "scale=300:534:force_original_aspect_ratio=increase,crop=300:534", "-frames:v", "1",
                                    os.path.join(self.assets, dest)], check=True)
                    copertine.append(dest)
        if len(copertine) < 5:   # un cliente nuovo non ha ancora reel montati: senza copertine l'orbita gira vuota
            print(f'NOTA: "Orbita" saltata: servono almeno 5 copertine (reel già montati o "immagini" nel piano), ne ho {len(copertine)}')
            return
        sel = self.ritaglio(da, a)
        n = len(self.camera)
        self.camera.append(f'<div class="ob" id="ob{n}">' + "".join(f'<img class="ob-c" src="assets/{c}">' for c in copertine) + '</div>')
        cx = (faccia["sinistra"] + faccia["destra"]) / 2
        cy = faccia["mento"] + 60   # anello inclinato attorno a testa e spalle: un lato sale verso la testa, l'altro scende al petto
        giri = e.get("giri", 1)
        self.tl.append(f'tl.set("{sel}",{{opacity:1}},{da:.3f});tl.set("{sel}",{{opacity:0}},{a:.3f});'
                       f'tl.set("#ob{n}",{{opacity:1}},{da:.3f});tl.set("#ob{n}",{{opacity:0}},{a:.3f});'
                       f'orbita("#ob{n}",{cx:.0f},{cy:.0f},{da:.3f},{a:.3f},{giri});')   # silenziosa (18/12/2026)

    def app(self, e, faccia):
        """Tu davanti allo schermo di un'app: scende dall'alto fino al petto, tu resti davanti (ritaglio) e lo schermo
        segue quello che dici: si scrive un messaggio, parte, arriva la risposta, i passi si spuntano, accanto alla
        testa spunta il risultato. Solo quando nella frase c'è uno strumento da usare. e = {"da", "a",
        "nome": "Assistente" (nome dell'app in alto), "saluto": "Cosa facciamo oggi?",
        "allega": [secondo, ["foto", "video", ...]] (facoltativo), "scrivi": [secondo, "testo"], "invia": secondo,
        "etichetta": [secondo, "UN MESSAGGIO"] (facoltativa, gialla accanto alla casella),
        "risposta": [secondo, "Ci penso io."], "passi": [[secondo, "riga"], ...] (1-4),
        "risultato": [secondo, "titolo", "Pronto"] (facoltativo), "immagine": "file in DATI/immagini" (facoltativa:
        al posto della chat il tuo screenshot o la tua pagina)}."""
        c = self.stile["colori"]
        da, a = e["da"], e["a"]
        self.font_extra("InstrumentSerif-Regular.ttf")
        self.font_extra("InterTight.ttf")
        self.usa_app = True
        sel = self.ritaglio(da - 0.1, a + 0.1)
        sp = getattr(self, "sposta", 0)
        cima = (self.cima_testa(self.ultimo_ritaglio, 0.3) or faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95) + sp
        dy = round(780 - cima)                      # la testa scende (o sale) appena sotto lo schermo
        if not sp:
            dy = max(dy, 0)                         # a tutto schermo non si sale: sotto resterebbe un buco
        testa = cima + dy
        bordo = min(faccia["mento"] + sp + dy + 110, 1720)   # il bordo dello schermo passa sul petto
        n = len(self.camera)
        q = f"ap{n}"
        # sottotitoli nella stanza sotto lo schermo; se lì non c'è posto (girato troppo vicino) si fermano per questi
        # pochi secondi: le parole importanti sono già scritte sullo schermo
        sotto = bordo + 30 + 150 <= 1470
        y_sub = bordo + 30
        if e.get("immagine"):
            src = os.path.join(DATI, "immagini", e["immagine"])
            shutil.copy2(src, os.path.join(self.assets, os.path.basename(src)))
            dentro = f'<img class="ap-img" src="assets/{os.path.basename(src)}">'
        else:
            nome = html.escape(e.get("nome", "Assistente"))
            saluto = html.escape(e.get("saluto", "Cosa facciamo oggi?"))
            allega = ""
            if e.get("allega"):
                allega = "".join(f'<span class="ap-file" id="{q}f{j}"><i></i>{html.escape(x)}</span>' for j, x in enumerate(e["allega"][1][:5]))
                allega = f'<div class="ap-files">{allega}</div>'
            passi = "".join(f'<div class="ap-p" id="{q}p{j}"><span class="ap-ico"><b class="ap-giro" id="{q}g{j}"></b>'
                            f'<b class="ap-ok" id="{q}k{j}"><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg></b></span>'
                            f'<span>{html.escape(t)}</span></div>' for j, (_, t) in enumerate(e.get("passi", [])[:4]))
            scheda = (f'<div class="ap-scheda" id="{q}s"><div class="ap-bar"><i id="{q}b"></i></div>{passi}</div>') if passi else ""
            risposta = e.get("risposta")
            dentro = (f'<div class="ap-testa"><i class="ap-segno">✦</i>{nome}</div>'
                      f'<div class="ap-ciao" id="{q}h">{saluto}</div>'
                      f'<div class="ap-box" id="{q}x">{allega}<div class="ap-riga"><span id="{q}t"></span><span class="ap-car" id="{q}c"></span>'
                      f'<span class="ap-vuoto" id="{q}v">Scrivi un messaggio…</span></div>'
                      f'<div class="ap-piede"><i>+</i><b class="ap-invia" id="{q}i">↑</b></div></div>'
                      f'<div class="ap-mio" id="{q}m"></div>'
                      + (f'<div class="ap-risp" id="{q}r"><i class="ap-segno">✦</i><span id="{q}rt"></span></div>' if risposta else "")
                      + scheda)
        etich = ""
        if e.get("etichetta"):
            etich = f'<div class="ap-tag" id="{q}e">{html.escape(e["etichetta"][1].upper())}</div>'
        risult = ""
        if e.get("risultato"):
            t_r, titolo, badge = (e["risultato"] + ["Pronto"])[:3]
            img = f"app-{n}.jpg"
            subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{max(t_r - 1.5, 0):.2f}", "-i", os.path.join(self.assets, "tagliato.mp4"),
                            "-frames:v", "1", "-vf", "scale=240:-1", os.path.join(self.assets, img)], check=True)
            # dal lato con più posto accanto alla testa; a destra restano liberi i tasti di Instagram
            lato = "left:44px" if faccia.get("sinistra", 300) - 44 >= 950 - faccia.get("destra", 700) else "right:130px"
            risult = (f'<div class="ap-ris" id="{q}z" style="top:{testa + 30:.0f}px;{lato}"><div class="ap-ris-t">{html.escape(titolo)}</div>'
                      f'<div class="ap-ris-v"><img src="assets/{img}"><span class="ap-pronto">✓ {html.escape(badge)}</span></div></div>')
        # lo schermo sta nell'inquadratura (dietro al ritaglio, sopra il video), le schede accanto alla testa sopra tutto;
        # si spostano video e ritaglio, non l'inquadratura: se no in fondo resterebbe una striscia vuota
        # parte fuori dallo schermo, in alto: se no resta dietro il pannello e ne sporge sotto (barra chiara)
        self.camera.insert(0, f'<div class="ap" id="{q}" style="top:0;height:{bordo}px;transform:translateY({-bordo - 60}px);'
                              f'--acc:{c["accento"]}">{dentro}{etich}</div>')
        self.corpo.append(risult)
        T = self.tl.append
        entra, esce = 0.5, max(a - 0.45, da + 1)
        T(f'tl.set("#cam",{{zIndex:12}},{da:.3f});tl.set("{sel}",{{opacity:1}},{da:.3f});'
          f'tl.fromTo("#{q}",{{y:{-bordo - 60}}},{{y:0,duration:{entra},ease:"power3.out",immediateRender:false}},{da:.3f});'
          f'tl.fromTo(["#bg","{sel}"],{{y:0}},{{y:{dy},duration:{entra + 0.1},ease:"power3.inOut",immediateRender:false}},{da:.3f});'
          f'tl.to("#{q}",{{y:{-bordo - 60},duration:0.45,ease:"power3.in"}},{esce:.3f});'
          f'tl.to(["#bg","{sel}"],{{y:0,duration:0.5,ease:"power3.inOut"}},{esce:.3f});'
          f'tl.set("#cam",{{zIndex:5}},{a + 0.05:.3f});tl.set("{sel}",{{opacity:0}},{a + 0.05:.3f});')
        # i sottotitoli si spostano per il tempo dello schermo
        if sotto:
            T(f'tl.set(".st,.sub",{{top:{y_sub}}},{da:.3f});tl.set(".st,.sub",{{top:{self.y_sub}}},{a:.3f});')
        else:
            self.nascondi.append((da, a))
        self.suono("transizione", da, 0.3)
        if e.get("allega"):
            t0, voci = e["allega"]
            T(f'tl.set("#{q}x",{{borderStyle:"dashed",borderColor:"{c["accento"]}"}},{t0 - 0.2:.3f});'
              f'tl.set("#{q}x",{{borderStyle:"solid",borderColor:"rgba(0,0,0,.08)"}},{t0 + 0.4 + 0.12 * len(voci):.3f});')
            for j in range(len(voci[:5])):
                T(f'tl.fromTo("#{q}f{j}",{{opacity:0,y:-260,x:{(j - 2) * 60},rotate:{(-1) ** j * 14}}},'
                  f'{{opacity:1,y:0,x:0,rotate:0,duration:0.42,ease:"back.out(1.4)",immediateRender:false}},{t0 + 0.12 * j:.3f});')
                self.suono("pop", t0 + 0.12 * j + 0.3, 0.18)
        if e.get("etichetta"):
            t_e = e["etichetta"][0]
            T(f'tl.fromTo("#{q}e",{{opacity:0,scale:0.6,rotate:-6}},{{opacity:1,scale:1,rotate:-3,duration:0.3,ease:"back.out(2.5)",immediateRender:false}},{t_e:.3f});')
        if e.get("scrivi"):
            t_s, testo = e["scrivi"]
            fine = min(t_s + 0.055 * len(testo), e.get("invia", a) - 0.1)
            T(f'tl.set("#{q}v",{{display:"none"}},{t_s:.3f});scrivi("#{q}t",{json.dumps(testo)},{t_s:.3f},{fine:.3f});'
              f'tl.fromTo("#{q}c",{{opacity:1}},{{opacity:0,duration:0.25,repeat:{max(int((fine - t_s) / 0.25) + 2, 1)},yoyo:true,immediateRender:false}},{t_s:.3f});'
              f'tl.set("#{q}i",{{backgroundColor:"{c["accento"]}",color:"#fff"}},{t_s + 0.1:.3f});')
            self.suono("tastiera", t_s, 0.3, dur=fine - t_s, se_manca="click")
            if e.get("invia"):
                t_i = e["invia"]
                T(f'tl.fromTo("#{q}i",{{scale:1}},{{scale:0.82,duration:0.08,yoyo:true,repeat:1,immediateRender:false}},{t_i:.3f});'
                  f'tl.set("#{q}m",{{textContent:{json.dumps(testo)}}},{t_i:.3f});'
                  f'tl.to({json.dumps([f"#{q}h", f"#{q}x"] + ([f"#{q}e"] if e.get("etichetta") else []))},{{opacity:0,y:-40,duration:0.3,ease:"power2.in"}},{t_i:.3f});'
                  f'tl.fromTo("#{q}m",{{opacity:0,y:120}},{{opacity:1,y:0,duration:0.4,ease:"power3.out",immediateRender:false}},{t_i + 0.1:.3f});')
                self.suono("click", t_i, 0.35)
        if e.get("risposta"):
            t_r, testo = e["risposta"]
            parole_r = testo.split()
            T(f'tl.fromTo("#{q}r",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25,immediateRender:false}},{t_r:.3f});'
              + "".join(f'tl.set("#{q}rt",{{textContent:{json.dumps(" ".join(parole_r[:k + 1]))}}},{t_r + 0.09 * k:.3f});' for k in range(len(parole_r))))
        passi = e.get("passi", [])[:4]
        if passi and not e.get("immagine"):
            t_p0 = passi[0][0]
            T(f'tl.fromTo("#{q}s",{{opacity:0,y:24,scale:0.96}},{{opacity:1,y:0,scale:1,duration:0.3,ease:"back.out(1.6)",immediateRender:false}},{t_p0 - 0.15:.3f});')
            for j, (t, _) in enumerate(passi):
                fatto = passi[j + 1][0] - 0.1 if j + 1 < len(passi) else t + 0.7
                T(f'tl.fromTo("#{q}p{j}",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:0.25,immediateRender:false}},{t:.3f});'
                  f'tl.fromTo("#{q}g{j}",{{rotate:0}},{{rotate:360*{max(int((fatto - t) / 0.6), 1)},duration:{fatto - t:.3f},ease:"none",immediateRender:false}},{t:.3f});'
                  f'tl.set("#{q}g{j}",{{display:"none"}},{fatto:.3f});'
                  f'tl.fromTo("#{q}k{j}",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(3)",immediateRender:false}},{fatto:.3f});'
                  f'tl.to("#{q}b",{{width:"{(j + 1) / len(passi) * 100:.0f}%",duration:0.35,ease:"power2.out"}},{fatto:.3f});')
                self.suono("pop", fatto, 0.25)
        if e.get("risultato"):
            t_r = e["risultato"][0]
            T(f'tl.fromTo("#{q}z",{{opacity:0,scale:0.5,rotate:8}},{{opacity:1,scale:1,rotate:2,duration:0.4,ease:"back.out(1.8)",immediateRender:false}},{t_r:.3f});'
              f'tl.to("#{q}z",{{opacity:0,scale:0.9,duration:0.25}},{max(esce - 0.1, t_r + 0.55):.3f});')   # sempre dopo che è entrata: prima restava a schermo per sempre
            self.suono("ding", t_r, 0.3)

    def sfumatura(self, t, dur=1.3):
        """Transizione "sfumatura di luce": una luce calda arancio cresce sull'immagine, diventa bianca piena sul
        cambio (t) e poi si ritira lasciando un velo caldo che svanisce. Sotto il bianco l'immagine si sfoca appena."""
        n = len(self.corpo)
        self.corpo.append(f'<div class="sfu" id="sf{n}"><i class="sfu-calda" id="sf{n}c"></i><i class="sfu-bianca" id="sf{n}b"></i></div>')
        su, giu = dur * 0.4, dur * 0.6
        self.tl.append(f'tl.set("#sf{n}",{{opacity:1}},{t - su:.3f});'
                       f'tl.fromTo("#sf{n}c",{{opacity:0,scale:0.6}},{{opacity:1,scale:1.15,duration:{su:.3f},ease:"power1.in",immediateRender:false}},{t - su:.3f});'
                       f'tl.fromTo("#sf{n}b",{{opacity:0}},{{opacity:1,duration:{su * 0.45:.3f},ease:"power2.in",immediateRender:false}},{t - su * 0.45:.3f});'
                       f'tl.to("#sf{n}b",{{opacity:0,duration:{giu * 0.5:.3f},ease:"power2.out"}},{t + 0.04:.3f});'
                       f'tl.to("#sf{n}c",{{opacity:0,scale:1.3,duration:{giu:.3f},ease:"power1.out"}},{t + 0.04:.3f});'
                       f'tl.fromTo("#bg",{{filter:"blur(0px) brightness(1) saturate(1)"}},{{filter:"blur(6px) brightness(1.55) saturate(1.25)",duration:{su:.3f},ease:"power1.in",immediateRender:false}},{t - su:.3f});'
                       f'tl.fromTo("#bg",{{filter:"blur(3px) brightness(1.3) saturate(1.2)"}},{{filter:"blur(0px) brightness(1) saturate(1)",duration:{giu * 0.8:.3f},immediateRender:false}},{t + 0.04:.3f});'
                       f'tl.set("#sf{n}",{{opacity:0}},{t + giu + 0.05:.3f});')
        # con il suono "sfumatura" diventa il fruscio brillante (vedi suono): parte appena prima del bianco pieno, come nell'esempio 02
        self.suono("transizione", t - 0.1 if self.stile["suoni"].get("sfumatura") else t - su * 0.6, 0.3)

    def transizione(self, t):
        """La transizione dello stile (o scelta nella pagina) su un cambio di argomento."""
        tipo = self.stile.get("transizione_scelta") or self.stile.get("transizione", "bande")
        if tipo == "sfumatura":
            self.sfumatura(t)
        elif tipo == "bande":
            self.bande(t)

    def titolo_box(self, testo, da, a, y):
        """Titolo d'apertura semplice: un riquadro bianco con il testo nero, due righe al massimo ("|" = a capo)."""
        n = len(self.corpo)
        righe = "<br>".join(html.escape(r.strip()) for r in testo.split("|"))
        self.corpo.append(f'<div class="tbox" id="tb{n}" style="top:{y}px"><span>{righe}</span></div>')
        self.tl.append(f'tl.fromTo("#tb{n}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.25,ease:"power2.out",immediateRender:false}},{da:.3f});'
                       f'tl.to("#tb{n}",{{opacity:0,duration:0.2}},{a - 0.2:.3f});')

    # ---------- scene a tutto schermo (stile dal reel di esempio 04) ----------
    def scena(self, e, faccia):
        """Scena a tutto schermo: fondo scuro o carta, in alto un'etichetta piccola e un titolo che arriva riga per riga
        (una riga può stare su una targa d'accento), al centro un pezzo animato (e["modulo"]). La persona non si vede.
        e = {"da", "a", "fondo": "scuro"|"carta", "etichetta": "NEL PRIMO MESE",
             "titolo": [{"testo": "PER MONTARE", "da": s}, {"testo": "UN REEL", "da": s, "targa": true}],
             "modulo": {...} (riempi, esplodi, righe, play, pellicola: vedi i metodi m_*)}."""
        da, a = e["da"], e["a"]
        n = len(self.corpo)
        carta = e.get("fondo", "scuro") == "carta"
        righe_t = []
        for j, r in enumerate(e.get("titolo", [])):
            righe_t.append(f'<div class="sc-r{" targa-sc" if r.get("targa") else ""}" id="sc{n}t{j}">{html.escape(r["testo"])}</div>')
            self.tl.append(f'tl.fromTo("#sc{n}t{j}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.18,ease:"power2.out",immediateRender:false}},{r.get("da", da):.3f});')
        lab = f'<div class="sc-lab">{html.escape(e["etichetta"].upper())}</div>' if e.get("etichetta") else ""
        mod = e.get("modulo", {})
        dentro = getattr(self, "m_" + mod["tipo"])(mod, n, da, a, carta) if mod else ""
        self.corpo.append(f'<div class="scn{" carta" if carta else ""}" id="sc{n}">{lab}<div class="sc-tit">{"".join(righe_t)}</div>{dentro}</div>')
        self.tl.append(f'tl.set("#sc{n}",{{opacity:1}},{da:.3f});tl.set("#sc{n}",{{opacity:0}},{a:.3f});')
        self.suono("transizione", da - 0.05, 0.25)
        self.nascondi.append((da, a))

    def _barretta(self, id_, x, y, w=40, h=120, rot=0, spenta=False):
        """Una barretta arancio. Spenta = grigia, con dentro quella accesa nascosta: si accende con tl.set(id + " b", opacity 1)."""
        dentro = '<b class="bar-on"></b>' if spenta else ""
        return (f'<i class="bar{" spenta" if spenta else ""}" id="{id_}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px;height:{h}px;'
                f'transform:rotate({rot:.0f}deg)">{dentro}</i>')

    def m_riempi(self, m, n, da, a, carta):
        """Barrette che riempiono un telefono vuoto (cadono e si ammucchiano) o una griglia (cella dopo cella), con il
        contatore sotto; alla fine può sbattere un timbro. m = {"tipo": "riempi", "contenitore": "telefono"|"griglia",
        "unita": "MINUTI", "passi": [[15, s], [39, s]], "timbro": ["1 ORA", s], "segno": "+"}."""
        passi, unita = m["passi"], m.get("unita", "")
        totale = passi[-1][0]
        pezzi, T = [], self.tl.append
        if m.get("contenitore", "griglia") == "telefono":
            pezzi.append('<div class="sc-tel"></div>')
            k_max = min(totale, 36)
            prima, t0 = 0, da + 0.3
            for valore, quando in passi:
                quanti = round(k_max * valore / totale)
                for k in range(prima, quanti):   # cadono nell'intervallo prima del numero detto
                    riga, col = divmod(k, 3)
                    x = 420 + col * 120 + (riga % 2) * 30
                    y = 1300 - riga * 34
                    rot = 86 + ((k * 37) % 17) - 8
                    pezzi.append(self._barretta(f"sc{n}b{k}", x, y - 40, 34, 110, rot))
                    t = t0 + (quando - t0) * (k - prima + 1) / max(quanti - prima, 1)
                    T(f'tl.fromTo("#sc{n}b{k}",{{y:-760,opacity:1,rotate:{rot - 40}}},{{y:0,rotate:{rot},duration:0.35,ease:"bounce.out",immediateRender:false}},{t - 0.35:.3f});')
                prima, t0 = quanti, quando
            y_conta = 1450
        else:
            cols, rows = 10, 6
            celle = cols * rows
            for k in range(celle):
                riga, col = divmod(k, cols)
                pezzi.append(self._barretta(f"sc{n}b{k}", 150 + col * 80, 560 + riga * 150, 42, 120, 0, True))
            prima, t0 = 0, da + 0.2
            for valore, quando in passi:
                quante = round(celle * valore / totale) if not m.get("celle_per_unita") else valore
                for k in range(prima, min(quante, celle)):
                    t = t0 + (quando - t0) * (k - prima + 1) / max(quante - prima, 1)
                    T(f'tl.set("#sc{n}b{k} b",{{opacity:1}},{t:.3f});')
                prima, t0 = quante, quando
            y_conta = 1540
        segno = m.get("segno", "")
        pezzi.append(f'<div class="sc-conta" style="top:{y_conta}px"><b id="sc{n}c">{segno}0</b><span>{html.escape(unita.upper())}</span></div>')
        prec = 0
        for valore, quando in passi:
            T(f'contaCon("#sc{n}c",{json.dumps(segno)},{prec},{valore},{max(quando - 0.6, da):.3f},0.6);')
            prec = valore
        self.suono("livello", passi[-1][1], 0.3)
        if m.get("timbro"):
            testo, quando = m["timbro"]
            pezzi.append(f'<div class="sc-timbro" id="sc{n}x">{html.escape(testo)}</div>')
            T(f'tl.fromTo("#sc{n}x",{{opacity:0,scale:2.4,rotate:-4}},{{opacity:1,scale:1,rotate:-12,duration:0.22,ease:"power4.in",immediateRender:false}},{quando - 0.2:.3f});')
            self.suono("impatto", quando, 0.45)
        return "".join(pezzi)

    def m_esplodi(self, m, n, da, a, carta):
        """Tante barrette in griglia: sul secondo detto volano via tutte tranne poche, che si mettono in fila al centro;
        poi arriva un numero grande con l'unità. m = {"tipo": "esplodi", "quando": s, "resta": 5, "numero": "5",
        "unita": "MINUTI", "numero_da": s}."""
        resta, q = m.get("resta", 5), m["quando"]
        pezzi, T = [], self.tl.append
        cols, rows = 10, 6
        for k in range(cols * rows):
            riga, col = divmod(k, cols)
            x, y = 150 + col * 80, 560 + riga * 150
            pezzi.append(self._barretta(f"sc{n}b{k}", x, y))
            if k < resta:   # quelle che restano vanno in fila al centro
                fx = 540 - (resta * 90) / 2 + k * 90 + 25 - x
                T(f'tl.to("#sc{n}b{k}",{{x:{fx:.0f},y:{760 - y:.0f},duration:0.45,ease:"power3.inOut"}},{q + 0.15:.3f});')
            else:
                ang = (k * 2.399) % (2 * math.pi)
                d = 700 + (k * 53) % 500
                T(f'tl.to("#sc{n}b{k}",{{x:{math.cos(ang) * d:.0f},y:{math.sin(ang) * d + 300:.0f},rotate:{(k * 77) % 540 - 270},opacity:0,'
                  f'duration:0.7,ease:"power2.out"}},{q:.3f});')
        pezzi.append(f'<div class="sc-num" id="sc{n}n"><b>{html.escape(str(m.get("numero", resta)))}</b><span>{html.escape(m.get("unita", "").upper())}</span></div>')
        T(f'tl.fromTo("#sc{n}n",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2)",immediateRender:false}},{m.get("numero_da", q + 0.7):.3f});')
        self.suono("impatto", q, 0.4)
        return "".join(pezzi)

    def m_righe(self, m, n, da, a, carta):
        """Scritta che si costruisce riga per riga, grande, a sinistra; una riga può essere barrata e sotto sbatte un timbro
        con un'etichetta piccola sopra. m = {"tipo": "righe", "righe": [["NON", s], ["L'ABBIAMO", s], ...],
        "barra": [indice_riga, s], "timbro": ["L'AI.", s], "sopra_timbro": "L'HA MONTATO"}."""
        pezzi, T = [], self.tl.append
        for j, (testo, quando) in enumerate(m["righe"]):
            pezzi.append(f'<div class="sc-riga" id="sc{n}r{j}" style="top:{560 + j * 150}px">{html.escape(testo)}<i class="sc-barra" id="sc{n}r{j}b"></i></div>')
            T(f'tl.fromTo("#sc{n}r{j}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.2,ease:"power3.out",immediateRender:false}},{quando:.3f});')
            self.suono("pop", quando, 0.25)
        if m.get("barra"):
            j, quando = m["barra"]
            T(f'tl.fromTo("#sc{n}r{j}b",{{scaleX:0}},{{scaleX:1,duration:0.25,ease:"power2.out",immediateRender:false}},{quando:.3f});'
              f'tl.to("#sc{n}r{j}",{{opacity:0.45,duration:0.2}},{quando + 0.2:.3f});')
        if m.get("timbro"):
            testo, quando = m["timbro"]
            y = 560 + len(m["righe"]) * 150 + 40
            sopra = f'<div class="sc-lab sx" style="top:{y - 50}px">{html.escape(m.get("sopra_timbro", "").upper())}</div>' if m.get("sopra_timbro") else ""
            pezzi.append(f'{sopra}<div class="sc-timbro sx" id="sc{n}x" style="top:{y}px">{html.escape(testo)}</div>')
            T(f'tl.fromTo("#sc{n}x",{{opacity:0,scale:2.4,rotate:-2}},{{opacity:1,scale:1,rotate:-6,duration:0.22,ease:"power4.in",immediateRender:false}},{quando - 0.2:.3f});')
            self.suono("impatto", quando, 0.45)
        return "".join(pezzi)

    def m_play(self, m, n, da, a, carta):
        """Un telefono bianco con il tasto play arancio e un'etichetta in alto; sotto si accendono delle barrette; sul
        secondo "pronto" lo schermo diventa scuro con la spunta e la scritta. m = {"tipo": "play", "etichetta": "IL TUO VIDEO",
        "barre": [s, s, s, s, s], "pronto": s, "scritta": "PRONTO"}."""
        pezzi, T = [], self.tl.append
        pezzi.append(f'<div class="sc-play" id="sc{n}p"><span class="sc-pl">{html.escape(m.get("etichetta", "IL TUO VIDEO").upper())}</span>'
                     f'<i class="sc-tasto"></i><div class="sc-pronto" id="sc{n}k"><b>✓</b>{html.escape(m.get("scritta", "PRONTO").upper())}</div></div>')
        barre = m.get("barre", [])
        for k, quando in enumerate(barre):
            pezzi.append(self._barretta(f"sc{n}b{k}", 540 - len(barre) * 30 + k * 60, 1480, 34, 90, 0, True))
            T(f'tl.set("#sc{n}b{k} b",{{opacity:1}},{quando:.3f});')
            self.suono("pop", quando, 0.2)
        if m.get("pronto"):
            T(f'tl.fromTo("#sc{n}k",{{opacity:0}},{{opacity:1,duration:0.25,immediateRender:false}},{m["pronto"]:.3f});'
              f'tl.fromTo("#sc{n}k b",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)",immediateRender:false}},{m["pronto"] + 0.1:.3f});')
            self.suono("ding", m["pronto"], 0.35)
        return "".join(pezzi)

    def m_pellicola(self, m, n, da, a, carta):
        """Una pellicola con i fotogrammi di questo stesso video scorre verso sinistra; una linea arancio ferma al
        centro è "adesso". m = {"tipo": "pellicola", "adesso": s (quando compare la scritta), "scritta": "ADESSO"}."""
        D = durata(os.path.join(self.assets, "tagliato.mp4"))
        foto = []
        for k in range(10):   # fotogrammi del video, dal primo fino a questo momento
            t = min(da, D - 0.1) * k / 9
            nome = f"pell-{n}-{k}.jpg"
            subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", os.path.join(self.assets, "tagliato.mp4"), "-frames:v", "1",
                            "-vf", "scale=170:302:force_original_aspect_ratio=increase,crop=170:302", "-q:v", "4", os.path.join(self.assets, nome)], check=True)
            foto.append(f'<img src="assets/{nome}">')
        larg = 10 * 200
        self.tl.append(f'tl.fromTo("#sc{n}f",{{x:{200}}},{{x:{540 - larg + 100},duration:{max(a - da, 0.5):.2f},ease:"none",immediateRender:false}},{da:.3f});')
        pez = (f'<div class="sc-pell"><div class="sc-film" id="sc{n}f">{"".join(foto)}</div></div><i class="sc-adesso-l"></i>'
               f'<span class="sc-adesso" id="sc{n}d">{html.escape(m.get("scritta", "ADESSO").upper())}</span>')
        if m.get("adesso"):
            self.tl.append(f'tl.fromTo("#sc{n}d",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(2)",immediateRender:false}},{m["adesso"]:.3f});')
        return pez

    def finale_clicca(self, piano, da):
        """Finale del Reel 04: fondo scuro, il marchio in alto, il titolo con una parola barrata e quella giusta in
        arancio, le barrette, "CLICCA QUI SOTTO" e una freccia tonda che salta. piano["finale_clicca"] = {
        "marchio": "Networker del Futuro", "righe": [["DA", "1 ORA", "barrata"], ["A", "5 MINUTI."]], "barre": 5,
        "scritta": "CLICCA QUI SOTTO"}."""
        f = piano["finale_clicca"]
        n = len(self.corpo)
        righe = []
        lunga = max((len(" ".join(r[:2])) for r in f.get("righe", [])), default=8)
        dim = min(96, int(900 / (lunga * 0.82)))   # ogni riga sta su una riga sola
        for j, r in enumerate(f.get("righe", [])):
            parte2 = f'<span class="{"fc-barrata" if len(r) > 2 and r[2] == "barrata" else "fc-acc"}">{html.escape(r[1])}</span>' if len(r) > 1 else ""
            righe.append(f'<div class="fc-r" style="font-size:{dim}px">{html.escape(r[0])} {parte2}</div>')
        barre = "".join('<i class="bar" style="position:relative;width:30px;height:76px"></i>' for _ in range(f.get("barre", 5)))
        self.corpo.append(f'<div class="scn" id="fc{n}"><div class="fc-marchio"><i>NDF</i>{html.escape(f.get("marchio", ""))}</div>'
                          f'<div class="fc-tit">{"".join(righe)}<div class="fc-barre">{barre}</div></div>'
                          f'<div class="fc-sc">{html.escape(f.get("scritta", "CLICCA QUI SOTTO").upper())}</div><div class="fc-freccia" id="fc{n}a">↓</div></div>')
        self.tl.append(f'tl.set("#fc{n}",{{opacity:1}},{da:.3f});'
                       f'tl.fromTo("#fc{n} .fc-barrata",{{"--b":0}},{{"--b":1,duration:0.3,immediateRender:false}},{da + 0.6:.3f});'
                       f'tl.fromTo("#fc{n}a",{{y:0}},{{y:18,duration:0.4,repeat:{int((self.D - da) / 0.4)},yoyo:true,ease:"sine.inOut",immediateRender:false}},{da + 0.4:.3f});')
        self.nascondi.append((da, self.D + 1))
        self.suono("transizione", da - 0.05, 0.25)

    # ---------- schermo diviso (stile copiato da esempi/spunto) ----------
    PAN_H = 1000   # altezza del pannello in alto; sotto c'è la persona
    RIQ_TOP = 820  # con "riquadro" (come lo Show and Tell): dove comincia il riquadro della persona

    def pannello(self, e, faccia):
        """Grafica nel pannello in alto (o a tutto schermo con "pieno": "scuro" | "chiaro"), una per frase.
        e = {"da", "a", "pieno": null, "modulo": {"tipo": titolo|schede|icone|lista|flusso|numero|cta, ...}}.
        Stile "Diviso forte" (stile.json "forte"): anche telefoni|foto|scrivi|confronto, e "testa": [{"testo", "stile", "da"}]
        nel modulo per il titolo grosso in alto con il disegno sotto (stili/diviso-forte/stile.md dice quando)."""
        da, a = e["da"], e["a"]
        self.font_extra("InstrumentSerif-Italic.ttf")
        n = len(self.corpo)
        # "sempre in vista" (scelto nella pagina, o "stacchi": false nello stile): niente grafiche a tutto schermo,
        # la persona resta sempre sotto il pannello
        pieno = e.get("pieno") if self.stile.get("stacchi", True) else None
        cy = 560 if pieno else 470            # centro della grafica; a tutto schermo resta in alto, i sottotitoli sotto
        if self.stile.get("testo_fisso"):   # il testo fisso sta in alto: la grafica scende per non toccarlo
            cy += 40 if pieno else 90
        m = e["modulo"]
        if self.stile.get("forte") and da > 0.1:
            # cambio di frase, come nell'esempio: un lampo bianco leggero e la persona che scatta più vicina, poi torna
            # al suo posto in un terzo di secondo (Michael, 24/11/2026: "uno zoom che è un colpo")
            if not getattr(self, "lampo_forte", False):
                self.lampo_forte = True
                self.corpo.append('<div id="lf" style="position:absolute;inset:0;background:#fff;opacity:0;z-index:60;pointer-events:none"></div>')
            # più deciso (Michael: "il suo è un po' più efficace"): lampo più forte, zoom più vicino che resta un attimo
            self.tl.append(f'tl.fromTo("#lf",{{opacity:0.6}},{{opacity:0,duration:0.2,ease:"power1.out",immediateRender:false}},{da:.3f});'
                           f'tl.fromTo("#bg",{{scale:1.24}},{{scale:1,duration:0.34,ease:"power3.inOut",immediateRender:false}},{da + 0.1:.3f});'
                           f'tl.set("#bg",{{scale:1.24}},{da:.3f});')
        testa = ""
        alto_g = None
        if m.get("testa"):   # aspetto "forte": il titolo grosso in alto e la grafica sotto, come una pagina
            righe = m["testa"]
            # sotto la zona di Instagram in alto (fino a 230 px) e sotto il testo fisso, se c'è
            su = 250 + (85 if self.stile.get("testo_fisso") else 0)
            for j, r in enumerate(righe):
                testa += (f'<div class="pt-r testa {r.get("stile", "forte")}" id="pe{n}h{j}" style="top:{su + j * 112}px">'
                          f'{html.escape(r["testo"])}</div>')
                self._entra(f"#pe{n}h{j}", r.get("da", da), 18)
                self._suono_riga(r.get("stile", "forte"), r.get("da", da))
            alto_g = su + len(righe) * 112 + 30   # dove comincia la grafica
            cy = round((alto_g + 950) / 2)        # al centro dello spazio fino alla riga dei sottotitoli
        dentro = getattr(self, "p_" + m["tipo"])(m, n, da, a, cy)
        sfondo = f'<div class="pan-fondo{" chiaro" if pieno == "chiaro" else ""}"></div>' if pieno else ""
        # icone, schede, liste e caselle si disegnano piccole e si ingrandiscono attorno al centro: grandi come nell'esempio
        # quanto ingrandire senza uscire dai lati: dipende da quante cose ci sono in fila
        quante = len(m.get("icone") or m.get("nodi") or []) or m.get("quante", 3)
        scala = {"titolo": 1.0, "nota": 1.0, "cta": 1.25, "numero": 1.1, "lista": 1.15, "schede": 1.35,
                 "icone": 1.5 if quante <= 2 else 1.12, "flusso": 1.4 if quante <= 3 else 1.1}.get(m["tipo"], 1.2)
        if m.get("testa") or m["tipo"] in ("telefoni", "scrivi", "confronto", "foto"):
            # già grandi giusti; le icone e le schede sotto il titolo si ingrandiscono un po'
            scala = {"icone": 1.12, "schede": 1.2, "lista": 1.1, "flusso": 1.2 if quante <= 3 else 1.0}.get(m["tipo"], 1.0)
            if alto_g is not None:   # mai sopra la riga dei sottotitoli: se lo spazio è poco, la grafica si rimpicciolisce
                alt = {"telefoni": 540, "foto": 580, "scrivi": 300, "confronto": 400, "icone": 300, "schede": 400, "lista": 400,
                       "flusso": 220, "numero": 420, "nota": 300, "cta": 350}.get(m["tipo"], 400)
                scala = min(scala, (950 - alto_g) / alt)
        dentro = testa + f'<div style="position:absolute;inset:0;transform-origin:540px {cy}px;transform:scale({scala})">{dentro}</div>'
        self.corpo.append(f'<div class="pan-el{" pieno " + pieno if pieno else ""}" id="pe{n}">{sfondo}{dentro}</div>')
        if m["tipo"] == "titolo":   # la frase scritta grande nel pannello è già il sottotitolo: niente doppione sotto
            self.nascondi.append((da, a))
        if pieno == "chiaro":   # sul fondo chiaro i sottotitoli diventano scuri, poi tornano bianchi
            self.tl.append(f'tl.set(".st",{{color:"{self.P['testo_chiaro']}",textShadow:"none"}},{da:.3f});'
                           f'tl.set(".st",{{color:"#FFFFFF",textShadow:"0 3px 14px rgba(0,0,0,.6)"}},{a:.3f});')
        # come nell'esempio: si entra e si esce con un taglio netto (a tutto schermo) o quasi (nel pannello)
        self.tl.append(f'tl.set("#pe{n}",{{opacity:1}},{da:.3f});' + (f'tl.set("#pe{n}",{{opacity:0}},{a:.3f});' if pieno else
                       f'tl.to("#pe{n}",{{opacity:0,duration:0.1}},{a - 0.1:.3f});'))

    def _suono_riga(self, stile_riga, t):
        """Il suono di una riga di titolo. Aspetto "forte": ogni cosa il suo suono, come nell'esempio (Michael, 24/11/2026:
        "il colpetto, tutto uguale"): la fascia arancione entra con l'impatto, le altre righe in silenzio."""
        if not self.stile.get("forte"):
            self.suono("pop", t, 0.2)
        elif "accento" in stile_riga:
            self.suono("impatto", t, 0.32, dur=1.0)
        # le righe bianche entrano senza suono: il fruscio "non si può sentire" (Michael, 24/11/2026)

    def _entra(self, sel, t, dy=24):
        self.tl.append(f'tl.fromTo("{sel}",{{opacity:0,y:{dy},scale:0.92}},{{opacity:1,y:0,scale:1,duration:0.22,ease:"back.out(1.8)",immediateRender:false}},{t:.3f});')

    def p_titolo(self, m, n, da, a, cy):
        """Righe grandi: "corsivo" (serif italic), "forte" (grassetto bianco), "accento" (grassetto magenta)."""
        righe = m["righe"]
        alto = cy - len(righe) * 60
        out = []
        for j, r in enumerate(righe):
            out.append(f'<div class="pt-r {r.get("stile", "forte")}" id="pe{n}t{j}" style="top:{alto + j * 120}px">{html.escape(r["testo"])}</div>')
            self._entra(f"#pe{n}t{j}", r.get("da", da), 18)
            self._suono_riga(r.get("stile", "forte"), r.get("da", da))
        return "".join(out)

    def p_nota(self, m, n, da, a, cy):
        """Una frase piccola e, sotto, un cartoncino bianco con una parola (e un'icona, facoltativa): il modo più semplice
        di dire una cosa nel pannello. m = {"etichetta": "ti serve", "testo": "il link", "icona": "telefono", "carta": secondo}."""
        t = m.get("carta", da + 0.35)
        ico = f'<svg viewBox="0 0 64 64">{ICONE[m["icona"]]}</svg>' if m.get("icona") in ICONE else ""
        out = [f'<div class="pno-e" id="pe{n}e" style="top:{cy - 150:.0f}px">{html.escape(m.get("etichetta", ""))}<i>↓</i></div>',
               f'<div class="pno-c" id="pe{n}c" style="top:{cy - 20:.0f}px">{ico}<span>{html.escape(m["testo"])}</span></div>']
        self._entra(f"#pe{n}e", da, 14)
        self._entra(f"#pe{n}c", t)
        self.suono("pop", t, 0.25)
        return "".join(out)

    def p_schede(self, m, n, da, a, cy):
        """Tre (o più) schede video colorate con il play; "accendi": [[indice, secondo, "etichetta"], ...] ingrandisce
        quella detta con il bagliore e un'etichetta sopra, le altre si spengono. "nomi": etichette sotto le schede.
        Per un elenco detto ("3 cose"): "voci": [["mentalità", secondo], ...] -> ogni scheda ha il suo numero grande
        (1, 2, 3) e il nome compare quando lo dici; niente play (Michael: le schede video vuote "non c'entrano niente")."""
        k = m.get("quante", 3)
        if m.get("voci"):
            self.font_extra("InterTight.ttf")
        larg, alt, gap = 200, 330, 30
        x0 = 540 - (k * larg + (k - 1) * gap) / 2
        out = []
        for j in range(k):
            nome = (m.get("nomi") or [None] * k)[j]
            voce = (m.get("voci") or [None] * k)[j] if j < len(m.get("voci") or [None] * k) else None
            dentro = (f'<span class="ps-num">{j + 1}</span>' if m.get("voci") else '<i class="ps-play"></i><b></b><b class="corta"></b>')
            if voce and da <= voce[1] < a:   # il nome della cosa detta, sotto la scheda, quando la dici
                dentro += f'<span class="ps-nome" id="pe{n}s{j}v" style="opacity:0">{html.escape(voce[0])}</span>'
                self.tl.append(f'tl.fromTo("#pe{n}s{j}v",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.22,ease:"power2.out",immediateRender:false}},{voce[1]:.3f});')
            out.append(f'<div class="ps" id="pe{n}s{j}" style="left:{x0 + j * (larg + gap):.0f}px;top:{cy - alt / 2:.0f}px;'
                       f'background:{self.P["schede"][j % len(self.P["schede"])]}">{dentro}'
                       + (f'<span class="ps-nome">{html.escape(nome)}</span>' if nome else "") + '<em class="ps-lab"></em></div>')
            self._entra(f"#pe{n}s{j}", da + 0.08 * j)
        for (j, t, lab) in m.get("accendi", []):
            altri = [f"#pe{n}s{x}" for x in range(k) if x != j]
            self.tl.append(f'tl.to("#pe{n}s{j}",{{scale:1.18,zIndex:3,boxShadow:"0 0 0 5px {self.P['acc']},0 0 60px rgba({self.P['acc_rgb']},.6)",duration:0.25,ease:"back.out(2)"}},{t:.3f});'
                           + (f'tl.to({json.dumps(altri)},{{opacity:0.35,scale:0.94,duration:0.25}},{t:.3f});' if altri else "")
                           + f'tl.set("#pe{n}s{j} .ps-lab",{{textContent:{json.dumps(lab or "")},opacity:{1 if lab else 0}}},{t:.3f});')
            self.suono("pop", t, 0.3)
        return "".join(out)

    def p_icone(self, m, n, da, a, cy):
        """Icone a linea in fila, con un'etichetta sotto; "x": true le barra in rosso. m = {"icone": [["ufficio",
        "in ufficio", secondo, true], ...]}. Icone: ufficio, fabbrica, persone, telefono, tazza, spunta, soldi, porta,
        crescita, cervello, stella."""
        ic = m["icone"]
        passo = 300 if len(ic) <= 3 else 230
        x0 = 540 - passo * (len(ic) - 1) / 2
        out = []
        for j, v in enumerate(ic):
            nome, lab, t = v[0], v[1], v[2]
            barra = len(v) > 3 and v[3]
            out.append(f'<div class="pi" id="pe{n}i{j}" style="left:{x0 + j * passo - 110:.0f}px;top:{cy - 150:.0f}px">'
                       f'<svg viewBox="0 0 64 64">{ICONE.get(nome, ICONE["stella"])}</svg><span>{html.escape(lab)}</span>'
                       + (f'<i class="pi-x" id="pe{n}i{j}x"></i>' if barra else "") + '</div>')
            self._entra(f"#pe{n}i{j}", t)
            self.suono("pop", t, 0.25)
            if barra:
                self.tl.append(f'tl.fromTo("#pe{n}i{j}x",{{scaleX:0}},{{scaleX:1,duration:0.2,ease:"power2.out",immediateRender:false}},{t + 0.35:.3f});')
                if self.stile.get("forte"):   # la barra rossa ha il suo suono
                    self.suono("glitch", t + 0.35, 0.25, dur=0.4)
        return "".join(out)

    def p_lista(self, m, n, da, a, cy):
        """Scheda di vetro con un'intestazione e righe colorate che entrano una alla volta. m = {"titolo": "oggi",
        "righe": [["comunicare", secondo], ...], "fine": ["libera", secondo] (facoltativo: le righe spariscono e
        resta una pillola verde)}."""
        righe = m["righe"]
        alt = 90 + len(righe) * 78
        out = [f'<div class="pl2" id="pe{n}c" style="top:{cy - alt / 2:.0f}px;height:{alt}px"><div class="pl2-t">{html.escape(m.get("titolo", ""))}</div>']
        for j, (testo, t) in enumerate(righe):
            out.append(f'<div class="pl2-r" id="pe{n}r{j}" style="background:{self.P["righe"][j % len(self.P["righe"])]}">{html.escape(testo)}</div>')
            self.tl.append(f'tl.fromTo("#pe{n}r{j}",{{opacity:0,scaleX:0.2}},{{opacity:1,scaleX:1,duration:0.22,ease:"power3.out",immediateRender:false}},{t:.3f});')
            self.suono("pop", t, 0.2)
        if m.get("fine"):
            testo, t = m["fine"]
            out.append(f'<div class="pl2-fine" id="pe{n}f">✓ {html.escape(testo)}</div>')
            self.tl.append(f'tl.to("#pe{n}c .pl2-r",{{opacity:0,duration:0.2}},{t:.3f});')
            self._entra(f"#pe{n}f", t + 0.1)
            self.suono("ding", t, 0.3)
        out.append('</div>')
        self._entra(f"#pe{n}c", da)
        return "".join(out)

    def p_flusso(self, m, n, da, a, cy):
        """Caselle con un'icona collegate da linee: si accendono una dopo l'altra in magenta.
        m = {"nodi": [["persone", "amicizie", secondo], ["porta", "porte", secondo], ...]} (al massimo 4)."""
        nodi = m["nodi"][:4]
        passo = 240
        x0 = 540 - passo * (len(nodi) - 1) / 2
        out = []
        for j, (ico, lab, t) in enumerate(nodi):
            x = x0 + j * passo
            if j:
                out.append(f'<i class="pf-l" id="pe{n}l{j}" style="left:{x - passo + 80:.0f}px;top:{cy - 2:.0f}px;width:{passo - 160}px"></i>')
                self.tl.append(f'tl.fromTo("#pe{n}l{j}",{{scaleX:0}},{{scaleX:1,duration:0.2,immediateRender:false}},{t - 0.15:.3f});')
            out.append(f'<div class="pf" id="pe{n}n{j}" style="left:{x - 80:.0f}px;top:{cy - 80:.0f}px"><svg viewBox="0 0 64 64">'
                       f'{ICONE.get(ico, ICONE["stella"])}</svg><span>{html.escape(lab)}</span></div>')
            self._entra(f"#pe{n}n{j}", da + 0.06 * j)
            self.tl.append(f'tl.to("#pe{n}n{j}",{{borderColor:"{self.P['acc']}",boxShadow:"0 0 0 2px {self.P['acc']},0 0 40px rgba({self.P['acc_rgb']},.5)",color:"#FFFFFF",duration:0.2}},{t:.3f});')
            self.suono("pop", t, 0.25)
        return "".join(out)

    def p_numero(self, m, n, da, a, cy):
        """Numero grande che sale fino al valore detto, con una parola corsiva sopra, un'etichetta magenta sotto e
        delle barre che crescono. m = {"valore": 3, "sopra": "oltre", "etichetta": "cose", "conta": secondo}."""
        t = m.get("conta", da + 0.2)
        out = [f'<div class="pn-sopra" id="pe{n}o" style="top:{cy - 230:.0f}px">{html.escape(m.get("sopra", ""))}</div>',
               f'<div class="pn" id="pe{n}v" style="top:{cy - 170:.0f}px">0</div>',
               f'<div class="pn-lab" style="top:{cy + 10:.0f}px">{html.escape(m.get("etichetta", ""))}</div>',
               f'<div class="pn-barre" style="top:{cy + 80:.0f}px">'
               + "".join(f'<i id="pe{n}b{j}" style="height:{30 + j * 18}px"></i>' for j in range(8)) + '</div>']
        self.tl.append(f'conta("#pe{n}v",0,{int(m["valore"])},{t:.3f},0.7);')
        for j in range(8):
            self.tl.append(f'tl.fromTo("#pe{n}b{j}",{{scaleY:0}},{{scaleY:1,duration:0.3,ease:"back.out(2)",immediateRender:false}},{t + 0.07 * j:.3f});')
        self.suono("livello", t + 0.6, 0.3)
        return "".join(out)

    def p_cta(self, m, n, da, a, cy):
        """Scheda finale: nome in alto, una riga piccola, un bottone verde e la freccia del mouse che lo clicca.
        m = {"titolo": "Networker del Futuro", "riga": "commenta INFO", "bottone": "Scrivi INFO", "clic": secondo}."""
        out = [f'<div class="pc2" id="pe{n}c" style="top:{cy - 170:.0f}px"><div class="pc2-t">{html.escape(m["titolo"])}</div>'
               f'<div class="pc2-r" id="pe{n}r">{html.escape(m.get("riga", ""))}</div>'
               f'<div class="pc2-b" id="pe{n}b">{html.escape(m.get("bottone", ""))}</div>'
               f'<svg class="pc2-m" id="pe{n}m" viewBox="0 0 24 24"><path d="M4 2l15 11-7 1-3 7z" fill="#fff" stroke="#111" stroke-width="1.5"/></svg></div>']
        self._entra(f"#pe{n}c", da)
        self.tl.append(f'tl.fromTo("#pe{n}r",{{opacity:0}},{{opacity:1,duration:0.2,immediateRender:false}},{da + 0.3:.3f});'
                       f'tl.fromTo("#pe{n}b",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.22,immediateRender:false}},{da + 0.5:.3f});')
        if m.get("clic"):
            t = m["clic"]
            self.tl.append(f'tl.fromTo("#pe{n}m",{{opacity:0,x:160,y:120}},{{opacity:1,x:0,y:0,duration:0.5,ease:"power2.out",immediateRender:false}},{t - 0.5:.3f});'
                           f'tl.fromTo("#pe{n}b",{{scale:1}},{{keyframes:[{{scale:0.94,duration:0.08}},{{scale:1,duration:0.12}}],immediateRender:false}},{t:.3f});')
            self.suono("click", t, 0.45)
        return "".join(out)

    def p_telefoni(self, m, n, da, a, cy):
        """Tre telefoni in fila con l'anteprima di uno stile ciascuno (quella dello studio, stili/<nome>/anteprima.jpg),
        che entrano uno alla volta quando li indichi ("così, così o così"). m = {"stili": ["pulito", "diviso-forte", "confronto"],
        "tempi": [secondo, ...], "nomi": ["Talking head", ...] (facoltativo)}."""
        stili, tempi = m["stili"][:3], m.get("tempi") or [da + 0.3 * j for j in range(3)]
        larg, gap = 280, 36
        x0 = 540 - (len(stili) * larg + (len(stili) - 1) * gap) / 2
        out = []
        for j, s in enumerate(stili):
            src = os.path.join(STUDIO, "stili", s, "anteprima.jpg")
            nome = f"tel-{s}.jpg"
            if os.path.exists(src) and not os.path.exists(os.path.join(self.assets, nome)):
                shutil.copy2(src, os.path.join(self.assets, nome))
            ruota = (-7, 0, 7)[j] if len(stili) == 3 else 0
            alza = 30 if j == 1 and len(stili) == 3 else 0
            out.append(f'<div class="ptel" id="pe{n}t{j}" style="left:{x0 + j * (larg + gap):.0f}px;top:{cy - 250 - alza:.0f}px;'
                       f'transform:rotate({ruota}deg)"><img src="assets/{nome}"></div>')
            t = tempi[j] if j < len(tempi) else da
            self.tl.append(f'tl.fromTo("#pe{n}t{j}",{{opacity:0,y:120,rotation:{ruota * 2}}},{{opacity:1,y:0,rotation:{ruota},duration:0.3,'
                           f'ease:"back.out(1.6)",immediateRender:false}},{t:.3f});')
            self.suono("pop", t, 0.3)   # niente fruscio (Michael, 24/11/2026)
            if m.get("nomi"):
                out.append(f'<div class="ptel-n" id="pe{n}t{j}n" style="left:{x0 + j * (larg + gap) - 30:.0f}px;width:{larg + 60}px;'
                           f'right:auto;top:{cy + 250:.0f}px;opacity:0">{html.escape(m["nomi"][j])}</div>')
                self.tl.append(f'tl.fromTo("#pe{n}t{j}n",{{opacity:0}},{{opacity:1,duration:0.2,immediateRender:false}},{t + 0.15:.3f});')
        return "".join(out)

    def p_scrivi(self, m, n, da, a, cy):
        """Casella bianca in cui la frase si scrive lettera per lettera, poi il tasto d'invio si colora e (facoltativo)
        sotto compare un bollino verde. m = {"vuoto": "Scrivi qui...", "testo": "monta questo video", "scrivi": secondo,
        "fine": secondo, "invia": secondo, "ok": "video pronto"}."""
        testo, t0 = m["testo"], m.get("scrivi", da + 0.3)
        t1 = max(m.get("fine", t0 + 0.05 * len(testo)), t0 + 0.2)
        invia = m.get("invia", t1 + 0.25)
        out = [f'<div class="psc" id="pe{n}c" style="top:{cy - 68:.0f}px"><div class="psc-t"><span id="pe{n}x" class="psc-v">'
               f'{html.escape(m.get("vuoto", "Scrivi..."))}</span><i id="pe{n}k"></i></div><div class="psc-b" id="pe{n}b">↑</div></div>']
        self._entra(f"#pe{n}c", da)
        passo = (t1 - t0) / max(len(testo), 1)
        self.tl.append(f'tl.set("#pe{n}x",{{className:""}},{t0:.3f});')
        for k in range(1, len(testo) + 1):
            self.tl.append(f'tl.set("#pe{n}x",{{textContent:{json.dumps(testo[:k])}}},{t0 + passo * (k - 1):.3f});')
        self.suono("tastiera", t0, 0.3, dur=t1 - t0 + 0.1, se_manca="click")   # i tasti mentre si scrive
        self.tl.append(f'tl.set("#pe{n}k",{{opacity:0}},{invia:.3f});'
                       f'tl.to("#pe{n}b",{{backgroundColor:"{self.P['acc']}",scale:1.12,duration:0.12}},{invia:.3f});'
                       f'tl.to("#pe{n}b",{{scale:1,duration:0.15}},{invia + 0.12:.3f});')
        self.suono("click", invia, 0.45)
        if m.get("ok"):
            out.append(f'<div class="psc-ok" id="pe{n}o" style="top:{cy + 110:.0f}px">✓ {html.escape(m["ok"])}</div>')
            ok = m.get("ok_da", invia + 0.35)
            self.tl.append(f'tl.fromTo("#pe{n}o",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(2)",immediateRender:false}},{ok:.3f});')
            self.suono("ding", ok, 0.35)
        return "".join(out)

    def p_foto(self, m, n, da, a, cy):
        """Foto vere (DATI/immagini, scaricate da Pexels con clip.py) in schede col bordo del colore d'accento, sotto il
        titolo: quando la persona nomina una cosa che si vede (un prodotto, un risultato, un luogo). Da 1 a 3 foto, ognuna
        entra quando la dici e dentro si avvicina piano. m = {"foto": [["oli", secondo], ["capelli", secondo]]}."""
        foto = m["foto"][:3]
        k = len(foto)
        larg, alt = {1: (760, 560), 2: (420, 560), 3: (290, 440)}[k]
        gap = 40 if k > 1 else 0
        x0 = 540 - (k * larg + (k - 1) * gap) / 2
        out = []
        for j, (nome, t) in enumerate(foto):
            src = os.path.join(DATI, "immagini", nome + ".jpg")
            dest = f"foto-{re.sub(r'[^\w-]', '-', nome)}.jpg"
            if os.path.exists(src) and not os.path.exists(os.path.join(self.assets, dest)):
                shutil.copy2(src, os.path.join(self.assets, dest))
            ruota = 0 if k == 1 else (-3, 3, -2)[j]
            out.append(f'<div class="pfo" id="pe{n}f{j}" style="left:{x0 + j * (larg + gap):.0f}px;top:{cy - alt / 2:.0f}px;'
                       f'width:{larg}px;height:{alt}px;transform:rotate({ruota}deg)"><img id="pe{n}f{j}i" src="assets/{dest}"></div>')
            self.tl.append(f'tl.fromTo("#pe{n}f{j}",{{opacity:0,y:90,scale:0.85}},{{opacity:1,y:0,scale:1,duration:0.3,ease:"back.out(1.6)",'
                           f'immediateRender:false}},{t:.3f});'
                           f'tl.fromTo("#pe{n}f{j}i",{{scale:1}},{{scale:1.1,duration:{max(a - t, 0.5):.3f},ease:"none",immediateRender:false}},{t:.3f});')
            self.suono("pop", t, 0.3)
        return "".join(out)

    def p_confronto(self, m, n, da, a, cy):
        """Prima e adesso: due schede affiancate; a sinistra quella di prima (grigia, poi barrata), a destra quella di
        adesso che si accende. m = {"prima": ["prima", "3 ore", secondo], "dopo": ["adesso", "5 min", secondo]}."""
        (e1, v1, t1), (e2, v2, t2) = m["prima"], m["dopo"]
        out = [f'<div class="pcf prima" id="pe{n}p" style="left:90px;top:{cy - 200:.0f}px"><div class="pcf-e">{html.escape(e1)}</div>'
               f'<div class="pcf-v">{html.escape(v1)}</div><i class="pcf-x" id="pe{n}x"></i></div>',
               f'<div class="pcf dopo" id="pe{n}d" style="left:570px;top:{cy - 200:.0f}px"><div class="pcf-e">{html.escape(e2)}</div>'
               f'<div class="pcf-v">{html.escape(v2)}</div></div>']
        self._entra(f"#pe{n}p", t1)
        self.suono("pop", t1, 0.3)
        self.tl.append(f'tl.fromTo("#pe{n}x",{{scaleX:0}},{{scaleX:1,duration:0.2,ease:"power2.out",immediateRender:false}},{t2 - 0.1:.3f});'
                       f'tl.fromTo("#pe{n}d",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2)",immediateRender:false}},{t2:.3f});')
        self.suono("glitch", t2 - 0.1, 0.25, dur=0.4)   # "3 ore" barrato
        self.suono("livello", t2, 0.35, dur=1.2, se_manca="pop")   # "5 min" si accende
        return "".join(out)

    def finale(self, piano, da):
        self.bande(da)
        self.scuro(da, self.D)
        f = (self.stile.get("finale") or {})
        testo = piano.get("finale_testo", f.get("testo", "COMMENTA"))
        bottone = piano.get("finale_bottone", f.get("bottone", "INFO"))
        sopra = piano.get("finale_sopra", f.get("sopra", ""))
        self.corpo.append(f'<div class="finale" id="fin"><div class="mono-sotto" style="position:static;opacity:1" id="fm"></div>'
                          f'<div class="fin-g">{html.escape(testo)}</div><div class="bottone" id="bot">{html.escape(bottone)}</div>'
                          f'<div class="freccia" id="fr">↓</div>'
                          f'<svg class="fin-m" id="fmo" viewBox="0 0 24 24"><path d="M4 2l15 11-7 1-3 7z" fill="#fff" stroke="#111" stroke-width="1.5"/></svg></div>')
        self.tl.append(f'tl.fromTo("#fin",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.4,ease:"power3.out"}},{da + 0.1:.3f});'
                       f'tl.fromTo("#bot",{{scale:0.6}},{{scale:1,duration:0.35,ease:"back.out(2)"}},{da + 0.35:.3f});'
                       f'tl.fromTo("#fr",{{y:0}},{{y:22,duration:0.4,repeat:{int((self.D - da) / 0.4)},yoyo:true,ease:"sine.inOut"}},{da + 0.5:.3f});')
        if sopra:
            self.decodifica("#fm", sopra, da + 0.3)
        self.suono("impatto", da + 0.35, 0.4)
        # la freccia del mouse arriva e clicca il bottone, col suo clic (Michael, 15/11/2026)
        clic = min(da + 1.5, self.D - 0.3)
        self.tl.append(f'tl.fromTo("#fmo",{{opacity:0,x:220,y:260}},{{opacity:1,x:0,y:0,duration:0.55,ease:"power2.out",immediateRender:false}},{clic - 0.6:.3f});'
                       f'tl.fromTo("#fmo",{{scale:1}},{{keyframes:[{{scale:0.85,duration:0.08}},{{scale:1,duration:0.12}}],immediateRender:false}},{clic:.3f});'
                       f'tl.fromTo("#bot",{{scale:1}},{{keyframes:[{{scale:0.92,duration:0.08}},{{scale:1,duration:0.14}}],immediateRender:false}},{clic:.3f});')
        self.suono("click", clic, 0.5)

    def sottotitoli(self, parole, chiave, y):
        """1-3 parole alla volta; la parola chiave su targhetta d'accento. Spariscono prima di ogni grafica."""
        gruppi, g = [], []
        for w in parole:
            g.append(w)
            if re.search(r"[.,?!]$", w["testo"]) or len(g) == 3 or sum(len(x["testo"]) for x in g) > 13:
                gruppi.append(g)
                g = []
        if g:
            gruppi.append(g)
        for i, g in enumerate(gruppi):
            da = g[0]["da"]
            if any(x <= da < z for x, z in self.nascondi):
                continue
            fine = gruppi[i + 1][0]["da"] if i + 1 < len(gruppi) else g[-1]["a"]
            fine = min([fine, g[-1]["a"] + 0.5] + [x for x, _ in self.nascondi if x > da])
            pezzi = []
            for w in g:
                t = re.sub(r"[.,;:!?\"«»]", "", w["testo"]).upper()
                pezzi.append(f'<span class="{"k" if t.lower() in chiave else ""}">{html.escape(t)}</span>')
            self.corpo.append(f'<div class="sub" id="u{i}" style="top:{y}px">{" ".join(pezzi)}</div>')
            self.tl.append(f'tl.set("#u{i}",{{opacity:1}},{da:.3f});'
                           f'tl.fromTo("#u{i}",{{scale:0.8,y:14}},{{scale:1,y:0,duration:0.14,ease:"back.out(2)"}},{da:.3f});'
                           f'tl.set("#u{i}",{{opacity:0}},{fine:.3f});')


ZOOM_LIVELLI = [1.0, 1.07, 1.0, 1.12]   # tra una frase e l'altra l'inquadratura cambia: il salto non si vede
ZOOM_OGNI = 5.0   # secondi minimi tra due cambi (Michael, 14/11: "troppi zoom" con un cambio a ogni taglio)


def zoom_sui_tagli(r, cart, piano, stile, faccia, riq):
    """A ogni taglio lo zoom cambia livello (largo, stretto, largo, più stretto), centrato sulla faccia, così il salto
    tra due pezzi non si nota. Si salta dove c'è una grafica o uno zoom del piano, e alla fine si torna a 1.
    piano o stile.json: "zoom_tagli": false per spegnerlo; stile.json "zoom_tagli_da": secondi (niente prima, c'è il gancio);
    stile.json "zoom_ogni" (secondi minimi tra due cambi, di serie 5) e "zoom_livelli" (le inquadrature che si alternano)."""
    ogni, livelli = stile.get("zoom_ogni", ZOOM_OGNI), stile.get("zoom_livelli", ZOOM_LIVELLI)
    if not piano.get("zoom_tagli", stile.get("zoom_tagli", True)) or riq or stile.get("layout") == "diviso":
        return
    p = os.path.join(cart, "segmenti.json")
    if not os.path.exists(p):
        return
    occupati = []
    for e in piano.get("elementi", []):
        if e.get("tipo") == "zoom":
            occupati += [(m[0] - 0.3, m[1] + 0.6) for m in e.get("mosse", [])]
            continue
        inizio = e.get("da", e.get("quando"))
        if inizio is None and e.get("voci"):
            inizio = e["voci"][0][-1]
        if inizio is not None:   # senza "a" (il commento in chiusura): fino alla fine
            occupati.append((inizio - 0.2, e["a"] + 0.2 if "a" in e else 1e9))
    fine = piano.get("finale_da") or 1e9
    da_quando = stile.get("zoom_tagli_da", 0)
    # il gancio: se nei primi secondi non c'è già uno zoom o una grafica, uno zoom lento e morbido verso la faccia
    # (regole/gancio.md: è il movimento che ferma il pollice; mai di scatto all'inizio)
    if not any(a < 2.6 and b > 0.1 for a, b in occupati) and stile.get("zoom_gancio", 1.1) > 1:
        x, y = r.viso(faccia, 0.2)
        r.tl.append(f'tl.set("#cam",{{transformOrigin:"{x:.0f}px {y:.0f}px",scale:1}},0.05);'
                    f'tl.to("#cam",{{scale:{stile.get("zoom_gancio", 1.1)},duration:2.6,ease:"sine.inOut"}},0.1);')
        print(f"Zoom del gancio: lento nei primi 2,6 s (fino a {stile.get('zoom_gancio', 1.1)})")
    parole = leggi(os.path.join(cart, "parole.json")) if os.path.exists(os.path.join(cart, "parole.json")) else []
    k, n, ultimo, prec = 0, 0, -99.0, None
    for seg in leggi(p):
        base = seg["id"].rsplit("-", 1)[0] if re.search(r"-\d+$", seg["id"]) else seg["id"]
        t = seg["inizio"]
        prima = [w for w in parole if w["a"] <= t + 0.05]
        fine_frase = bool(prima) and prima[-1]["testo"].rstrip()[-1:] in ".?!,;:"   # il taglio cade alla fine di una frase
        nuova_frase, prec = base != prec or fine_frase, base
        # solo tra una frase e l'altra (non sui tagli delle pause), al massimo uno ogni ZOOM_OGNI secondi
        if t == 0 or not nuova_frase or t - ultimo < ogni or t < da_quando or t > fine - 0.3 \
                or any(a <= t <= b for a, b in occupati):
            continue
        k += 1
        x, y = r.viso(faccia, t)
        livello = livelli[k % len(livelli)]
        if k % 2:   # a scatto, sul taglio
            r.tl.append(f'tl.set("#cam",{{transformOrigin:"{x:.0f}px {y:.0f}px",scale:{livello}}},{t:.3f});')
        else:       # lento: ci si avvicina piano per un secondo e mezzo
            r.tl.append(f'tl.set("#cam",{{transformOrigin:"{x:.0f}px {y:.0f}px"}},{t:.3f});'
                        f'tl.to("#cam",{{scale:{livello},duration:1.5,ease:"sine.inOut"}},{t:.3f});')
        ultimo, n = t, n + 1
    fermo = stile.get("zoom_max_fermo")
    if fermo and parole:
        # mai più di `fermo` secondi con l'immagine ferma (talking head veri: qualcosa cambia ogni 2-3 s). Dove non c'è
        # un taglio, una grafica o uno zoom, una spinta lenta che parte all'inizio di una parola (senza taglio, mai a scatto)
        eventi = sorted([0.0] + [float(x) for x in re.findall(r'tl\.(?:set|to)\("#cam",\{[^}]*scale:[^}]*\},([\d.]+)\)', "".join(r.tl))]
                        + [x for ab in occupati for x in ab if x < 1e8])
        livello_ora = 1.0
        for w in parole:
            t = w["da"]
            if t < max(da_quando, 2.6) or t > fine - 1.5 or any(a <= t <= b for a, b in occupati):
                continue
            prima = max([e for e in eventi if e <= t] or [0.0])
            if t - prima >= fermo - 1.2:
                livello_ora = 1.12 if livello_ora != 1.12 else 1.2
                x, y = r.viso(faccia, t)
                r.tl.append(f'tl.set("#cam",{{transformOrigin:"{x:.0f}px {y:.0f}px"}},{t:.3f});'
                            f'tl.to("#cam",{{scale:{livello_ora},duration:1.4,ease:"sine.inOut"}},{t:.3f});')
                eventi.append(t)
                n += 1
    for a, _ in occupati:   # prima di ogni grafica l'inquadratura torna larga (all'inizio lo è già: non toccare il gancio)
        if a > 0.05:
            r.tl.append(f'tl.set("#cam",{{scale:1}},{a:.3f});')
    if fine < 1e9:
        r.tl.append(f'tl.set("#cam",{{scale:1}},{max(fine - 0.3, 0):.3f});')
    if n:
        print(f"Zoom tra le frasi: {n} cambi di inquadratura")


TESTO_SOTT = ("jakarta", "poppins", "poppins-forte", "archivo")   # font dei sottotitoli buoni anche per le scritte piccole


def font_degli_effetti(pagina, nome_sott):
    """Gli effetti prendono il font dei sottotitoli del reel: le scritte delle schede, delle
    etichette e delle notifiche usano lo stesso carattere dei sottotitoli, così tutto il reel sembra una famiglia.
    I titoli grandi restano nel font dello stile. Font da insegna (Anton, Bebas, pennarello) non vanno nelle scritte piccole."""
    s = sottotitoli.CATALOGO.get(nome_sott or "")
    k = next((f for f in (s or {}).get("font", []) if f in TESTO_SOTT), None)
    if not k:
        return pagina
    fam = sottotitoli.FONT[k][0]
    tieni = "@font-face{font-family:'Inter Tight'"
    pagina = pagina.replace(tieni, "@@INTER@@")
    pagina = pagina.replace("'Inter Tight'", f"'{fam}'").replace('"Inter Tight"', f'"{fam}"')
    return pagina.replace("@@INTER@@", tieni)


def colore_degli_effetti(pagina, acc):
    """Il colore di evidenza degli effetti (spunte, chip, commento, barre: di serie un giallo) diventa il colore del brand
    scelto nella pagina. Se il colore è scuro, il testo sopra diventa bianco."""
    if not acc:
        return pagina
    r, g, b = (int(acc[i:i + 2], 16) for i in (1, 3, 5))
    for giallo in ("#F4E06D", "#FFD84A"):
        pagina = pagina.replace(giallo, acc)
    pagina = pagina.replace("244,224,109", f"{r},{g},{b}")
    # colore scuro: testo chiaro sopra il colore. Il testo scuro su schede crema o bianche usa #151515 e resta scuro
    if 0.2126 * r + 0.7152 * g + 0.0722 * b < 150:
        pagina = pagina.replace('color:"#141414"', 'color:"#FFFFFF"').replace("color:#141414", "color:#FFFFFF").replace("color:#3a3420", "color:#FFFFFF")
    return pagina


def costruisci(cart, piano, stile, cart_stile, parole, faccia, D, zone_html=""):
    if piano.get("versione", stile.get("versione")) == "semplice":   # versione semplice (Talking head): sfumatura come passaggio, niente mirino REC
        stile = dict(stile, transizione="sfumatura", mirino=False, zoom_muto=True)   # zoom senza whoosh (Michael, 2026-11-04)
    if piano.get("colori"):   # colori solo per questo video (es. oro al posto dell'arancio), il resto dallo stile
        stile = dict(stile, colori=dict(stile["colori"], **piano["colori"]))
    reel = os.path.join(cart, "reel")
    r = Reel(stile, cart_stile, reel, D)
    r.vol_transizione = piano.get("transizione_vol")
    r.cart_video = cart   # le immagini della scena libera (logo, schermata) possono stare nella cartella del video
    os.makedirs(r.assets, exist_ok=True)
    dest = os.path.join(r.assets, "tagliato.mp4")
    if os.path.exists(dest):
        os.remove(dest)
    try:
        os.link(girato(cart), dest)
    except OSError:
        shutil.copy2(girato(cart), dest)
    ft, fm = stile["font"]["titoli"], stile["font"]["mono"]
    for f in (ft, fm):
        shutil.copy2(os.path.join(cart_stile, f["file"]), os.path.join(r.assets, os.path.basename(f["file"])))

    petto = min(faccia["mento"] + 70, 1180)  # titoli e targhette sul petto, sotto il mento
    y_sub = min(max(faccia["mento"] + 190, 1270), 1350)   # sul petto, ben sotto la bocca (Michael, 14/11/2026)
    diviso = stile.get("layout") == "diviso"
    sposta = 0
    riq = None
    if diviso:   # schermo diviso: la persona scende sotto il pannello, la cima della testa appena sotto il bordo
        cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
        sposta = int(Reel.PAN_H + 40 - cima)
        y_sub = Reel.PAN_H - 90
        if stile.get("riquadro") and stile.get("forte"):   # cornice larga sotto la grafica, la testa appena sotto il bordo
            ct = stile.get("riq_top", 1060)
            alto = 1920 - 34 - ct                 # quanto è alta la cornice
            sc = 1020 / 1080
            if (faccia["mento"] - cima) * sc > 0.85 * alto:   # faccia ripresa da vicino: la persona più piccola, il mento dentro
                sc = 0.85 * alto / (faccia["mento"] - cima)
            w = round(1080 * sc)
            # la faccia al centro della cornice, un po' in alto; il video copre sempre tutta la cornice
            y = round(0.47 * alto - (cima + faccia["mento"]) / 2 * sc)
            y = max(min(y, 0), round(alto - 1920 * sc))
            riq = {"top": ct, "w": w, "left": (1080 - w) // 2, "s": sc, "y": y}
            sposta = 0
            y_sub = ct - 62   # la riga dei sottotitoli tra la grafica e la cornice
            r.tl.append(f'tl.set("#bg",{{transformOrigin:"50% {(faccia["occhi"] / 1920) * 100:.0f}%"}},0);')
        elif stile.get("riquadro"):   # la persona più piccola in un riquadro arrotondato, il fondo chiaro tutto intorno
            ct = Reel.RIQ_TOP
            sc = max(0.6, min(0.9, (1290 - ct - 50) / (faccia["mento"] - cima)))   # il mento sopra la zona dei tasti
            sc = max(sc, (1920 + 60 - ct - 50) / (1920 - cima))   # ma il video arriva fino in fondo al riquadro
            w = round(1080 * sc)
            riq = {"top": ct, "w": w, "left": (1080 - w) // 2, "s": sc, "y": round(50 - cima * sc)}
            sposta = 0
            y_sub = round(min(ct + riq["y"] + faccia["mento"] * sc + 40, 1390))   # sotto il mento
            # avvicinamento lentissimo per tutto il video, attorno alla faccia
            r.tl.append(f'tl.set("#bg",{{transformOrigin:"50% {(faccia["occhi"] / 1920) * 100:.0f}%"}},0);'
                        f'tl.fromTo("#bg",{{scale:1}},{{scale:1.06,duration:{D:.3f},ease:"none",immediateRender:false}},0);')
    if stile.get("sott_sopra") and not diviso:   # stile.json "sott_sopra": la riga dei sottotitoli sopra la testa
        cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
        y_sub = int(max(cima - 260, 290))
        if stile.get("testo_fisso"):   # il testo fisso sta in alto (235-305 px): le scritte sopra la testa scendono sotto
            y_sub = max(y_sub, 400)
    if stile.get("layout") in FORMATI:   # Confronto, Domanda e risposta: il loro fondo e dove vanno i sottotitoli
        y_sub = FORMATI[stile["layout"]].prepara(r, cart, piano, stile, faccia, D)
    r.sposta, r.y_sub = sposta, y_sub
    ap = piano.get("apertura")
    # effetti accesi: quelli scelti nella pagina, se no quelli dello stile (stile.json "effetti"), se no tutti
    accesi = stile.get("effetti_scelti", stile.get("effetti"))
    if accesi is not None:   # i pezzi del modello (stile.json "effetti" che sono in effetti.DEL_MODELLO) valgono sempre, non sono effetti da scegliere
        accesi = list(accesi) + [k for k in stile.get("effetti", []) if k in effetti.DEL_MODELLO]
    commento = False
    if ap and ap.get("box"):
        r.titolo_box(ap["box"], 0.0, ap.get("a", 4.0), max(faccia["mento"] - 40, 900))
        r.suono("apertura", 0.0, 0.3)
        ap = None
    if ap and accesi is not None and "titolo" not in accesi:
        print('NOTA: "Titolo" non è tra gli effetti scelti, niente titolo d\'apertura')
        ap = None
    if ap:
        r.titolo(ap["sopra"], ap["targa"], 0.0, ap.get("a", 2.0), petto - 20)
        r.nascondi.append((0.0, ap.get("a", 2.0)))
        r.suono("apertura", 0.0, 0.4)
    # un pannello che finisce poco prima della grafica dopo (meno di 0,3 s) lascia uno o due fotogrammi dello schermo
    # vuoto in mezzo: sul telefono è un lampo. Si allunga fino all'inizio della grafica dopo.
    for e in piano.get("elementi", []):
        accorcia(e)
    con_tempi = sorted((e for e in piano.get("elementi", []) if "da" in e and "a" in e), key=lambda x: x["da"])
    for e, dopo in zip(con_tempi, con_tempi[1:]):
        if e["tipo"] == "pannello" and 0 < dopo["da"] - e["a"] < 0.3:
            e["a"] = dopo["da"]
    zoom_sui_tagli(r, cart, piano, stile, faccia, riq)
    # le mani: un titolo sul petto che copre per quasi tutto il tempo le mani che gesticolano si nota. Solo un avviso:
    # chi monta decide se spostarlo di qualche secondo (sottotitoli esclusi: stanno sempre lì)
    if not diviso:
        for e in piano.get("elementi", []):
            sul_petto = e.get("tipo") in ("titolo", "numero", "prompt", "contatore") or e.get("dove") == "petto"
            if sul_petto and "da" in e and e.get("a", e["da"]) - e["da"] >= 1.0:
                q = comune.mani_nella_fascia(faccia, e["da"], e["a"], petto - 40, petto + 320)
                if q is not None and q >= 0.6:
                    print(f'NOTA MANI: {e["tipo"]} {e["da"]:.1f}-{e["a"]:.1f} s copre le mani che gesticolano per il {q * 100:.0f}% '
                          f'del tempo: se il gesto conta, spostalo dove le mani sono giù')
    for e in sorted(piano.get("elementi", []), key=lambda x: x["da"] if "da" in x else x["quando"] if "quando" in x else x["voci"][0][-1] if x.get("voci") else 0):
        tipo = e["tipo"]
        di_formato = next((k for k, m in FORMATI.items() if tipo in m.TIPI), None)
        if di_formato:   # i pezzi di un format (Confronto, Domanda e risposta): non sono effetti da scegliere
            if stile.get("layout") == di_formato:
                FORMATI[di_formato].TIPI[tipo](r, e, faccia)
            else:
                print(f'NOTA: "{tipo}" è del format {di_formato}, qui lo salto')
            continue
        prima = len(r.corpo)
        con_numeri = tipo == "fondo" and any(x.get("tipo") == "numeri" and x.get("da", 0) < e.get("a", 0) and e.get("da", 0) < x.get("a", 0)
                                             for x in piano.get("elementi", []))   # il fondo dei passi numerati va con loro
        if tipo not in ("scena", "pannello", "libera") and not con_numeri and accesi is not None and effetti.chiave_di(e) not in accesi:   # le scene sono lo stile, non un effetto; la libera si crea dal testo
            print(f'NOTA: "{effetti.CATALOGO.get(effetti.chiave_di(e), {}).get("nome", effetti.chiave_di(e))}" non è tra gli effetti accesi, lo salto')
            continue
        if tipo == "scena" and stile.get("modello") and not stile.get("scene"):
            # i modelli pronti (Talking head, Schermo diviso...) non hanno le schermate scure a tutto schermo: una scena qui
            # sembra una transizione non chiesta (Michael, 23/11, video di una cliente con Pulito: "PER TE", "GRATUITA")
            print(f'NOTA: la scena "{e.get("testo") or e.get("scena") or ""}" non fa parte di questo modello, la salto')
            continue
        if tipo == "gigante":
            r.gigante(e)
            r.bande(e["a"])
        elif tipo == "titolo":
            r.titolo(e["sopra"], e["targa"], e["da"], e["a"], petto - 20)
            if e.get("sotto"):
                r.sotto_mono(e["sotto"], e.get("sotto_da", e["da"] + 1), e["a"], petto + 230)
            r.nascondi.append((e["da"], e["a"]))
        elif tipo == "targhette":
            r.targhette(e["voci"], e["a"], petto)
        elif tipo == "contatore":
            r.contatore(e, faccia["mento"] + 40)
        elif tipo in ("cornice", "telefono"):
            r.cornice(e, telefono=tipo == "telefono")
        elif tipo == "dietro":
            r.dietro(e, faccia)
        elif tipo == "numero_dietro":
            r.numero_dietro(e, faccia)
        elif tipo == "adesivo":
            r.adesivo(e, faccia)
        elif tipo == "zoom":
            r.zoom(e, faccia)
        elif tipo == "schermo":
            r.schermo(e, faccia)
        elif tipo == "luce":
            r.luce(e, faccia)
        elif tipo == "commento":
            r.commento(e, faccia)
            commento = True
        elif tipo == "numero":
            r.numero(e, faccia)
        elif tipo == "etichette":
            r.etichette(e, faccia)
        elif tipo == "neon":
            r.neon(e, faccia)
        elif tipo == "percorso":
            r.percorso(e)
        elif tipo == "checklist":
            r.checklist(e, faccia)
        elif tipo == "contachilometri":
            r.contachilometri(e, faccia)
        elif tipo == "pillole":
            r.pillole(e, faccia)
        elif tipo == "prompt":
            r.prompt(e, faccia)
        elif tipo == "popup":
            r.popup(e, faccia)
        elif tipo == "bianconero":
            r.bianconero(e, faccia)
        elif tipo == "targhetta":
            r.targhetta(e, faccia)
        elif tipo == "barrate":
            r.barrate(e, faccia)
        elif tipo == "telefono3d":
            r.telefono3d(e, faccia)
        elif tipo == "orbita":
            r.orbita(e, faccia)
        elif tipo == "caduta":
            r.caduta(e, faccia)
        elif tipo == "timbro":
            r.timbro(e, faccia)
        elif tipo == "segui":
            r.segui(e, faccia)
        elif tipo == "mappa":
            r.mappa(e, faccia)
        elif tipo == "tessere":
            r.tessere(e, faccia)
        elif tipo == "classifica":
            r.classifica(e, faccia)
        elif tipo == "prima_dopo":
            r.prima_dopo(e, faccia)
        elif tipo == "grafico":
            r.grafico(e, faccia)
        elif tipo == "muro":
            r.muro(e, faccia)
        elif tipo == "etichetta":
            r.etichetta(e, faccia)
        elif tipo == "app":
            r.app(e, faccia)
        elif tipo == "scena":
            r.scena(e, faccia)
        elif tipo == "pannello":
            r.pannello(e, faccia)
        elif tipo in effetti_sopra.TIPI:
            effetti_sopra.TIPI[tipo](r, e, faccia)
        elif tipo in effetti_chiaro.TIPI:
            effetti_chiaro.TIPI[tipo](r, e, faccia)
        elif tipo in effetti_piu.TIPI:
            effetti_piu.TIPI[tipo](r, e, faccia)
        elif tipo in effetti_testimonianza.TIPI:
            effetti_testimonianza.TIPI[tipo](r, e, faccia)
        elif tipo in effetti_nuovi.TIPI:
            effetti_nuovi.TIPI[tipo](r, e, faccia)
        elif tipo in effetti_scena.TIPI:
            effetti_scena.TIPI[tipo](r, e, faccia)
        elif tipo in effetti_carte.TIPI:
            effetti_carte.TIPI[tipo](r, e, faccia)
        elif tipo in effetti_parole.TIPI:
            effetti_parole.TIPI[tipo](r, e, faccia)
        elif tipo in effetti_liste.TIPI:
            effetti_liste.TIPI[tipo](r, e, faccia)
        elif tipo in effetti_sfondi.TIPI:
            effetti_sfondi.TIPI[tipo](r, e, faccia)
        elif tipo in scena_libera.TIPI:
            scena_libera.TIPI[tipo](r, e, faccia)
        # mentre l'effetto resta sullo schermo non sta mai fermo: lo avvolge un contenitore che ondeggia piano
        # (gli effetti a tutto schermo e quelli che si muovono già per conto loro restano come sono)
        inizio = e.get("da") if isinstance(e.get("da"), (int, float)) else _primo_tempo(e.get("voci"))
        fine = e["a"] if isinstance(e.get("a"), (int, float)) else (D if tipo == "targhetta" else None)   # la targhetta resta fino alla fine
        if (tipo not in SENZA_RESPIRO and len(r.corpo) > prima and inizio is not None
                and fine is not None and fine - inizio >= 1.6):
            r.corpo[prima] = f'<div class="resp" data-da="{inizio:.3f}" data-a="{fine:.3f}">' + r.corpo[prima]
            r.corpo[-1] += "</div>"
    if stile.get("layout") == "confronto":
        effetti_confronto.allarga_tutto(r)
    r.tl.append(JS_RESPIRO)
    for t in piano.get("transizioni", []):   # cambi di argomento scelti da Claude
        r.transizione(t)
    # il commento fa da chiusura: senza "finale_da" nel piano, niente finale scuro sopra
    finale_da = piano.get("finale_da", D + 1 if commento or stile.get("finale") is False else D - 2.3)
    if piano.get("finale_clicca"):
        r.finale_clicca(piano, piano.get("finale_da", D - 3.0))
    elif finale_da < D:
        r.finale(piano, finale_da)
    if piano.get("musica", True):
        r.frasi_chiave(piano)
        r.musica(brano=piano["musica"] if isinstance(piano.get("musica"), str) else None, sotto=piano.get("musica_sotto"))
    chiave = {p.lower() for p in piano.get("parole_chiave", [])}
    css_sott = ""
    propri = stile.get("sottotitoli_nome") if stile.get("sottotitoli_nome") not in (None, "ndf-targhetta") else None
    if piano.get("sottotitoli") is False:   # video d'esempio della pagina: i sottotitoli li disegna la pagina dal vivo
        pass
    elif stile.get("sottotitoli_scelti") or propri:  # scelti nella pagina, o quelli dello stile (strumenti/sottotitoli.py)
        css_sott, c_sott, tl_sott, f_sott = sottotitoli.parti(stile.get("sottotitoli_scelti") or propri, parole, chiave, y_sub,
                                                            r.nascondi + [(finale_da, D + 1)], stile["colori"], stile.get("ritocchi_sott"))
        r.corpo += c_sott
        r.tl += tl_sott
        for f in f_sott:
            shutil.copy2(os.path.join(STUDIO, "font", f), os.path.join(r.assets, f))
    else:
        r.sottotitoli(parole, chiave, y_sub)

    c = stile["colori"]
    acc, luce, scuro, testo, banda = c["accento"], c["accento_luce"], c["scuro"], c["testo"], c["banda"]
    P = dict(r.P)
    P["fondo_rgb"] = ",".join(str(int(P["fondo"][i:i + 2], 16)) for i in (1, 3, 5))
    rgb = ",".join(str(int(luce[i:i + 2], 16)) for i in (1, 3, 5))  # il colore chiaro, per bordi e aloni trasparenti
    W = f"font-family:'{ft['famiglia']}';font-weight:{ft.get('peso', 900)};font-stretch:{ft.get('larghezza', 100)}%"
    M = f"font-family:'{fm['famiglia']}';font-weight:700"
    pagina = f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:'{ft["famiglia"]}';src:url('assets/{os.path.basename(ft["file"])}');font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:'{fm["famiglia"]}';src:url('assets/{os.path.basename(fm["file"])}');font-weight:100 800}}
html,body{{margin:0;background:{scuro}}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{scuro}}}
#cam{{position:absolute;inset:0;overflow:hidden;z-index:5;transform-origin:540px 960px}}
#cam.cor{{box-shadow:0 0 0 5px {luce},0 0 60px 10px rgba({rgb},.45)}}
#cam.tel{{box-shadow:0 0 0 14px #111,0 0 0 18px {luce},0 0 70px 14px rgba({rgb},.4)}}
#bg{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}}
.scuro{{position:absolute;inset:0;z-index:6;background:radial-gradient(ellipse at 50% 35%,{banda} 0%,{scuro} 65%);opacity:0;overflow:hidden}}
.griglia{{position:absolute;left:-600px;right:-600px;top:1150px;height:1500px;transform:perspective(700px) rotateX(62deg);
 transform-origin:50% 0;background-image:linear-gradient(rgba({rgb},.22) 2px,transparent 2px),
 linear-gradient(90deg,rgba({rgb},.22) 2px,transparent 2px);background-size:120px 120px}}
.alone{{position:absolute;left:0;right:0;top:1120px;height:90px;background:radial-gradient(ellipse at 50% 50%,rgba({rgb},.35),transparent 70%)}}
.mirino{{position:absolute;inset:0;z-index:20;pointer-events:none}}
.mirino i{{position:absolute;width:70px;height:70px;border-color:rgba(255,255,255,.85);border-style:solid;border-width:0}}
.mirino .a{{left:60px;top:240px;border-left-width:5px;border-top-width:5px}}
.mirino .b{{right:60px;top:240px;border-right-width:5px;border-top-width:5px}}
.mirino .c{{left:60px;top:1380px;border-left-width:5px;border-bottom-width:5px}}
.mirino .d{{right:110px;top:1380px;border-right-width:5px;border-bottom-width:5px}}
.mir-lab{{position:absolute;top:260px;{M};font-size:26px;color:#fff;letter-spacing:1px;text-shadow:0 2px 8px rgba(0,0,0,.6)}}
.mir-lab .rosso{{color:#FF3B30}}
.banda{{position:absolute;left:-60px;width:1200px;z-index:40}}
.bande{{position:absolute;inset:0;z-index:40;pointer-events:none}}
.sub{{position:absolute;left:80px;right:110px;text-align:center;opacity:0;z-index:30;{W};text-transform:uppercase;
 font-size:62px;line-height:1.15;color:{testo};text-shadow:0 4px 16px rgba(0,0,0,.7)}}
.sub .k{{background:{acc};color:#fff;padding:2px 14px;border-radius:10px;text-shadow:none;box-decoration-break:clone}}
.titolo{{position:absolute;left:80px;right:110px;text-align:center;opacity:0;z-index:30}}
.riga-b{{{W};font-size:84px;line-height:1;color:#fff;text-shadow:0 4px 16px rgba(0,0,0,.6)}}
.targa{{display:inline-block;margin-top:10px;background:{acc};color:#fff;{W};font-size:84px;line-height:1;padding:8px 26px 12px;
 border-radius:12px;transform-origin:0 50%;box-shadow:0 8px 30px rgba({rgb},.4)}}
.gigante{{position:absolute;left:0;right:0;top:820px;height:400px;opacity:0;z-index:35}}
.targa-g{{position:absolute;left:50%;top:50%;margin-left:-480px;margin-top:-100px;width:960px;text-align:center;{W};
 line-height:200px;color:{acc};border:8px solid {acc};border-radius:26px;background:rgba({rgb},.1);
 box-shadow:0 0 50px rgba({rgb},.55),inset 0 0 40px rgba({rgb},.25);text-shadow:0 0 30px rgba({rgb},.6);white-space:nowrap}}
.sc{{position:absolute;left:540px;top:200px;width:14px;height:14px;border-radius:3px;background:{luce}}}
.sc:nth-child(odd){{background:{acc}}}
.mono-sotto{{position:absolute;left:0;right:0;top:400px;text-align:center;{M};font-size:36px;letter-spacing:3px;color:{luce}}}
.mono-sotto.fisso{{left:80px;right:110px;z-index:31;opacity:0;text-shadow:0 2px 10px rgba(0,0,0,.8)}}
.chip{{position:absolute;left:70px;height:84px;display:flex;align-items:center;gap:18px;padding:0 30px 0 16px;border-radius:16px;
 background:{scuro}ee;border:3px solid rgba({rgb},.55);z-index:31;opacity:0;{W};font-size:42px;color:#fff;box-shadow:0 10px 30px rgba(0,0,0,.4)}}
.chip .ico{{width:52px;height:52px;border-radius:12px;border:3px solid {luce};color:{luce};display:flex;align-items:center;
 justify-content:center;font-size:30px;{M}}}
.prompt{{position:absolute;left:110px;right:140px;top:1290px;min-height:150px;padding:22px 90px 22px 28px;border-radius:24px;
 background:#fff;color:#111;font-family:'{ft["famiglia"]}';font-weight:600;font-size:36px;line-height:1.25;z-index:32;opacity:0;
 box-shadow:0 0 0 4px {luce},0 18px 50px rgba(0,0,0,.5)}}
.pr-lab{{{M};font-size:22px;color:{acc};margin-bottom:8px;letter-spacing:2px}}
.invia{{position:absolute;right:20px;bottom:20px;width:58px;height:58px;border-radius:50%;background:{acc};color:#fff;
 font-size:34px;display:flex;align-items:center;justify-content:center;font-weight:900}}
.prezzo{{position:absolute;left:190px;right:220px;height:150px;border-radius:20px;background:{scuro}f0;
 border:3px solid rgba({rgb},.55);z-index:32;opacity:0;display:flex;align-items:center;justify-content:center;gap:24px;transform-origin:0 50%}}
.pz-lab,.pz-sotto{{{M};font-size:26px;color:{luce};letter-spacing:2px;width:200px}}
.pz-lab{{text-align:right}}
.pz-num{{{W};font-size:120px;color:{acc};line-height:1;min-width:150px;text-align:center}}
.barra{{position:absolute;left:110px;right:140px;top:1340px;height:110px;display:flex;gap:12px;padding:14px;border-radius:20px;
 background:{scuro}f2;border:3px solid rgba({rgb},.4);z-index:32;opacity:0}}
.passo{{flex:1;position:relative}}
.passo .riemp{{height:52px;border-radius:10px;background:{luce};transform-origin:0 50%;transform:scaleX(0);display:flex;align-items:center;justify-content:flex-end;padding-right:12px}}
.passo:nth-child(2) .riemp{{background:{acc}}}
.passo .riemp span{{display:inline-block;font-weight:900;font-size:30px;color:{scuro}}}
.passo .pl{{{M};font-size:20px;color:{testo};margin-top:8px;letter-spacing:1px}}
.rec-tel{{position:absolute;left:510px;top:1350px;width:60px;height:60px;border-radius:50%;border:5px solid #fff;z-index:32;opacity:0}}
.rec-tel b{{position:absolute;inset:7px;border-radius:50%;background:#FF3B30}}
.rec-lab{{position:absolute;left:330px;top:560px;{M};font-size:24px;color:#fff;background:rgba(0,0,0,.55);padding:6px 14px;border-radius:10px;z-index:32;opacity:0}}
.cd{{position:absolute;inset:0;z-index:31;opacity:0;pointer-events:none}}
.cd-p{{position:absolute;width:300px;background:#fff;border-radius:18px;padding:10px;box-shadow:0 18px 40px rgba(0,0,0,.45);transform:rotate(var(--g))}}
.cd-t{{display:flex;align-items:center;gap:8px;margin-bottom:8px}}.cd-t i{{width:26px;height:26px;border-radius:50%;background:#ddd}}
.cd-t b{{height:9px;width:90px;border-radius:5px;background:#ddd}}.cd-f{{height:300px;border-radius:10px}}
.cd-b{{display:flex;gap:10px;margin-top:9px}}.cd-b i{{width:22px;height:22px;border-radius:50%;border:3px solid #222}}
.tb{{position:absolute;left:0;right:0;display:flex;justify-content:center;z-index:31;pointer-events:none;transform:rotate(var(--g))}}
.tb-in{{opacity:0;font-family:"Inter Tight";font-weight:900;letter-spacing:6px;line-height:1;padding:22px 40px 18px;border:12px solid;
 border-radius:22px;outline:5px solid currentColor;outline-offset:-30px;mix-blend-mode:multiply;
 -webkit-mask-image:url(assets/timbro-ruvido.png);-webkit-mask-size:cover;mask-image:url(assets/timbro-ruvido.png);mask-size:cover}}
.mp{{position:absolute;left:90px;width:900px;z-index:31;opacity:0;background:#fff;border-radius:34px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.35)}}
.mp-m{{position:relative;height:440px}}.mp-m img{{display:block;width:900px;height:440px;object-fit:cover}}
.mp-m small{{position:absolute;right:12px;bottom:8px;font:500 18px 'Inter Tight';color:#555;background:rgba(255,255,255,.8);padding:2px 8px;border-radius:6px}}
.mp-pin{{position:absolute;left:414px;top:124px;filter:drop-shadow(0 6px 6px rgba(0,0,0,.35))}}
.mp-onda{{position:absolute;left:390px;top:200px;width:120px;height:40px;border-radius:50%;border:5px solid #EA4335;opacity:0}}
.mp-t{{padding:26px 36px 30px;display:flex;flex-direction:column;gap:6px;font-family:'Inter Tight'}}
.mp-t b{{font-size:44px;font-weight:800;color:#111}}.mp-t span{{font-size:32px;font-weight:500;color:#555}}
.sg{{position:absolute;left:90px;right:90px;z-index:31;opacity:0;display:flex;align-items:center;gap:22px;background:#fff;border-radius:34px;
 padding:22px 26px;box-shadow:0 22px 50px rgba(0,0,0,.4);font-family:"Inter Tight"}}
.sg-f{{width:104px;height:104px;border-radius:50%;object-fit:cover;border:4px solid #fff;outline:5px solid #E1306C}}
.sg-n{{flex:1;min-width:0;display:flex;flex-direction:column}}.sg-n b{{font-size:36px;font-weight:800;color:#111;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.sg-n span{{font-size:28px;color:#777}}
.sg-b{{position:relative;background:#0095F6;color:#fff;font-size:34px;font-weight:800;padding:16px 34px;border-radius:18px}}
.sg-tocco{{position:absolute;right:70px;top:50%;width:110px;height:110px;margin-top:-55px;border-radius:50%;background:rgba(120,120,120,.45);opacity:0}}
.ko{{position:absolute;z-index:2;padding:calc(22px * var(--f,1)) calc(36px * var(--f,1)) calc(20px * var(--f,1));background:#151515;border-radius:24px;opacity:0;font-family:'Inter Tight';
 text-align:center;transform:rotate(var(--g));box-shadow:0 14px 34px rgba(0,0,0,.4);white-space:nowrap}}
.ko b{{display:block;font-size:calc(72px * var(--f,1));font-weight:900;line-height:1;color:#fff;letter-spacing:-0.02em}}
.ko small{{display:block;font-size:24px;font-weight:700;color:#F3D55B;margin-top:8px;letter-spacing:1px}}
.ko-riga{{position:absolute;left:14px;right:14px;top:46%;height:10px;border-radius:5px;background:#E5484D;transform:rotate(-7deg) scaleX(0);transform-origin:0 50%}}
.ko-urto{{position:absolute;left:50%;top:50%;width:0;height:0;opacity:0}}
.ko-urto i{{position:absolute;width:6px;height:28px;border-radius:3px;background:#fff;transform-origin:50% 50%}}
.cl{{position:absolute;left:110px;right:110px;z-index:31;opacity:0;background:rgba(18,18,22,.9);border-radius:28px;padding:20px;
 font-family:"Inter Tight";box-shadow:0 22px 50px rgba(0,0,0,.45)}}
.cl-t{{color:#fff;font-size:34px;font-weight:800;margin:0 0 14px 6px}}
.cl-r{{display:flex;gap:10px;margin-top:8px;height:86px}}.cl-r i{{width:86px;border-radius:14px;display:flex;align-items:center;justify-content:center;
 font-style:normal;font-size:46px;font-weight:900;color:#1a1a1a}}
.cl-v{{flex:1;display:flex;gap:8px;align-items:center;background:rgba(255,255,255,.07);border-radius:14px;padding:0 10px;overflow:hidden}}
.cl-v span{{background:#2c2c33;color:#ddd;font-size:24px;font-weight:700;padding:10px 14px;border-radius:12px;white-space:nowrap}}
.cl-vola{{position:absolute;left:136px;top:80px;background:#fff;color:#111;font-size:28px;font-weight:800;padding:14px 18px;border-radius:12px;
 white-space:nowrap;opacity:0;box-shadow:0 10px 26px rgba(0,0,0,.5)}}
@font-face{{font-family:'Playfair Display';src:url('assets/PlayfairDisplay.ttf');font-weight:400 900}}
.pd{{position:absolute;inset:0;opacity:0;z-index:4;pointer-events:none;font-family:"Inter Tight"}}
.pd-v{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;clip-path:inset(0 calc(1080px - var(--x)) 0 0)}}
.pd-spento{{filter:saturate(.12) contrast(.82) brightness(1.08)}}
.pd-l{{position:absolute;top:0;bottom:0;left:var(--x);width:5px;margin-left:-2px;background:#fff;box-shadow:0 0 12px rgba(0,0,0,.35)}}
.pd-m{{position:absolute;left:var(--x);top:1480px;width:96px;height:96px;margin:-48px 0 0 -48px;border-radius:50%;background:#fff;color:#222;
 font-size:40px;font-weight:800;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(0,0,0,.3)}}
.pd-t1,.pd-t2{{position:absolute;top:260px;font-size:46px;font-weight:800;padding:10px 28px;border-radius:40px;box-shadow:0 6px 18px rgba(0,0,0,.25)}}
.pd-t1{{right:max(calc(1080px - var(--x) + 22px),80px);background:rgba(30,30,30,.85);color:#fff}}
.pd-t2{{left:max(calc(var(--x) + 22px),80px);background:#F6E46A;color:#222}}
.gf{{position:absolute;inset:0;opacity:0;z-index:2;pointer-events:none}}.gf svg{{position:absolute;inset:0}}
.gf-gr line{{stroke:rgba(255,255,255,.24);stroke-width:2}}
.gf-le text{{fill:#fff;font:700 40px "Inter Tight";text-anchor:middle;letter-spacing:2px}}
.gf-a{{fill:none;stroke:#fff;stroke-width:9;stroke-linejoin:round;filter:drop-shadow(0 0 6px rgba(255,255,255,.6))}}
.gf-b{{fill:none;stroke:#F6E46A;stroke-width:13;stroke-linejoin:round;filter:drop-shadow(0 0 14px #F6E46A)}}
.gf-d{{stroke:#F6E46A;stroke-width:3;stroke-dasharray:8 8}}
.gf-pb{{fill:#fff;stroke:#111;stroke-width:3;opacity:0}}.gf-pg{{fill:#F6E46A;stroke:#fff;stroke-width:3;opacity:0;filter:drop-shadow(0 0 10px #F6E46A)}}
.gf-et{{position:absolute;transform:translateX(-50%);background:#F6E46A;color:#111;font:800 44px "Inter Tight";padding:10px 26px;border-radius:40px;
 opacity:0;white-space:nowrap;box-shadow:0 0 30px rgba(246,228,106,.55)}}
.mu{{position:absolute;inset:0;opacity:0;z-index:2;pointer-events:none}}
.mu-p{{position:absolute;width:230px;padding:14px 16px;background:#F1ECE1;color:#222;font:700 26px/1.15 "Playfair Display";border-radius:6px;
 transform:rotate(var(--g));filter:blur(1.4px) brightness(.8);box-shadow:0 6px 14px rgba(0,0,0,.35);opacity:0}}
.mu-s{{background:#151515;color:#eee;font-family:"Inter Tight";font-weight:800}}
.mu em{{font-style:normal;background:#F6E46A;color:#111;padding:0 4px;border-radius:4px}}
.mu-f{{position:absolute;transform:rotate(var(--g));transform-origin:0 0;opacity:0}}
.mu-buio{{position:absolute;inset:0;background:rgba(30,30,32,.58);backdrop-filter:grayscale(.85);opacity:0}}
.mu-g{{width:400px;padding:22px 26px;border-radius:14px;box-shadow:0 18px 40px rgba(0,0,0,.45)}}
.mu-g small{{display:block;font:700 18px "Inter Tight";letter-spacing:3px;opacity:.6;margin-bottom:8px}}
.mu-gn{{background:#F7F3EA;color:#111}}.mu-gn b{{font:800 48px/1.08 "Playfair Display"}}
.mu-gc{{background:#141414;color:#fff}}.mu-gc b{{font:800 46px/1.08 "Inter Tight"}}
.mu-gp{{background:#fff;color:#111}}.mu-gp b{{display:block;font:600 36px/1.2 "Inter Tight";margin:10px 0}}
.mu-a{{display:flex;align-items:center;gap:12px;font:700 26px "Inter Tight"}}.mu-a i{{width:40px;height:40px;border-radius:50%;background:#ccc}}
.mu-ic{{display:flex;gap:18px}}.mu-ic i{{width:24px;height:24px;border:3px solid #999;border-radius:50%}}
.mu-gv{{width:330px;background:#fff;color:#111}}.mu-gv b{{font:600 32px/1.2 "Inter Tight"}}
.mu-play{{margin-top:12px;height:120px;border-radius:10px;background:#d8d8dc;display:flex;align-items:center;justify-content:center}}
.mu-play i{{width:60px;height:60px;border-radius:50%;background:#fff;box-shadow:0 4px 10px rgba(0,0,0,.2)}}
.mu-cerca{{display:flex;align-items:center;gap:12px;background:#fff;color:#111;font:600 32px "Inter Tight";padding:16px 28px;border-radius:40px;
 box-shadow:0 12px 30px rgba(0,0,0,.4);white-space:nowrap}}.mu-cerca i{{font-style:normal;font-size:38px;opacity:.6}}
.mu-car{{width:3px;height:34px;background:#111}}
.et2{{position:absolute;left:0;top:0;z-index:6;opacity:0;pointer-events:none;font-family:"Inter Tight";display:flex;flex-direction:column;align-items:flex-start}}
.et2-c{{display:inline-block;background:#F6E46A;color:#111;font-weight:900;font-size:84px;line-height:.95;padding:12px 22px 14px;border-radius:12px;
 box-shadow:0 10px 26px rgba(0,0,0,.35);letter-spacing:-1px}}.et2-c small{{display:block;font-size:22px;letter-spacing:6px;font-weight:800;margin-bottom:2px}}
.et2-s{{margin-top:8px;display:inline-block;background:#1b1b1b;color:#fff;font-weight:700;font-size:28px;padding:8px 16px;border-radius:10px;opacity:0}}
.et2-petto .et2-c{{font-size:46px;padding:10px 20px;border:4px solid #111}}
.et2-fr{{display:block;width:70px;height:80px;margin:0 0 8px 150px}}.et2-fr path{{fill:none;stroke:#fff;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}}
.finale{{position:absolute;left:80px;right:110px;top:640px;text-align:center;z-index:36;opacity:0}}
.fin-g{{{W};font-size:120px;color:#fff;margin-top:30px}}
.fin-m{{position:absolute;left:62%;top:330px;width:120px;height:120px;opacity:0;transform-origin:20% 10%;filter:drop-shadow(0 6px 10px rgba(0,0,0,.45))}}
.bottone{{display:inline-block;margin-top:24px;background:{acc};color:#fff;{W};font-size:150px;padding:10px 60px 18px;border-radius:30px;
 box-shadow:0 0 60px rgba({rgb},.6)}}
.freccia{{margin:30px auto 0;width:110px;height:110px;border-radius:50%;background:{acc};color:#fff;font-size:70px;font-weight:900;
 display:flex;align-items:center;justify-content:center}}
.zona{{position:absolute;background:rgba(255,0,0,.35);z-index:50}}
.rit{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;opacity:0;z-index:3}}
.resp{{position:absolute;left:0;top:0;width:1080px;height:1920px;pointer-events:none}}
.pdietro{{position:absolute;left:0;right:0;text-align:center;font-family:'Inter Tight';font-weight:900;letter-spacing:-0.05em;line-height:1;white-space:nowrap;opacity:0;z-index:2;
 transform-origin:50% 60%}}
.buio{{position:absolute;inset:0;z-index:7;opacity:0;pointer-events:none;
 background:radial-gradient(900px 1100px at 540px 900px,rgba(2,4,10,0) 45%,rgba(2,4,10,.35) 78%,rgba(2,4,10,.6) 100%)}}
.lampo{{position:absolute;inset:0;z-index:60;opacity:0;pointer-events:none}}
.schermo{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;opacity:0;z-index:2}}
.sc-com{{position:absolute;left:90px;right:90px;top:330px;padding:26px 32px;border-radius:22px;background:rgba(18,18,22,.78);color:#fff;font:600 34px/1.32 'Inter Tight',sans-serif;box-shadow:0 14px 40px rgba(0,0,0,.35);opacity:0;z-index:30}}
.pozza{{position:absolute;inset:0;z-index:2;opacity:0;mix-blend-mode:screen}}
.lbuio{{position:absolute;inset:0;z-index:7;opacity:0;pointer-events:none;
 background:radial-gradient(640px 860px at 540px 820px,rgba(0,0,0,0) 35%,rgba(0,0,8,.75) 100%)}}
.lparola{{position:absolute;left:30px;right:30px;text-align:center;z-index:31;font-family:'Inter Tight';font-weight:900;
 letter-spacing:-0.045em;line-height:1;color:#fff;opacity:0;white-space:nowrap;text-shadow:0 10px 40px rgba(0,0,0,.5)}}
@font-face{{font-family:'Caveat';src:url('assets/Caveat.ttf');font-weight:400 700}}
.pagina{{position:absolute;inset:0;z-index:36;opacity:0;overflow:hidden}}
.raggi{{position:absolute;left:-600px;top:-500px;width:2280px;height:2920px;
 background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,255,255,.10) 0deg 7deg,rgba(255,255,255,0) 7deg 18deg);
 -webkit-mask:radial-gradient(circle at 50% 50%,#000 20%,rgba(0,0,0,.35) 60%);mask:radial-gradient(circle at 50% 50%,#000 20%,rgba(0,0,0,.35) 60%)}}
.segni{{position:absolute;width:70px;height:120px}}
.segni i{{position:absolute;left:0;width:64px;height:9px;border-radius:5px;background:#fff;transform-origin:100% 50%}}
.timbro{{position:absolute;left:90px;top:200px;font-family:'Archivo';font-weight:900;font-stretch:110%;font-size:54px;letter-spacing:2px;
 padding:6px 20px;border:6px solid;border-radius:12px;opacity:0;background:rgba(255,255,255,.06)}}
.adesivo{{position:absolute;filter:drop-shadow(0 18px 30px rgba(0,0,0,.45))}}
.frc{{position:absolute;left:0;top:0;pointer-events:none}}.frc path{{fill:none;stroke:#fff;stroke-width:6;stroke-linecap:round;stroke-linejoin:round;
 stroke-dasharray:1;stroke-dashoffset:1}}
.nota{{position:absolute;left:90px;right:120px;text-align:center;font-family:'Caveat';font-weight:700;font-size:118px;line-height:1;
 color:#fff;opacity:0;text-shadow:0 3px 0 rgba(0,0,0,.25)}}
@font-face{{font-family:'Indie Flower';src:url('assets/IndieFlower.ttf')}}
.neon{{position:absolute;font-family:'Indie Flower';line-height:1.02;white-space:nowrap;opacity:0;z-index:2;transform:rotate(-3deg)}}
.ne-spento{{color:rgba(240,236,224,.34);text-shadow:0 1px 2px rgba(0,0,0,.3)}}
.ne-acceso{{position:absolute;left:0;top:0;opacity:0}}
.ne-r2{{position:relative;display:inline-block;margin-left:0.55em}}
.ne-sott{{position:absolute;left:-0.1em;right:-0.25em;bottom:0.02em;height:0.055em;border-radius:1em;background:currentColor;
 box-shadow:inherit;transform:rotate(-2deg)}}
.ne-acceso .ne-sott{{background:#FFF6CF;box-shadow:0 0 6px #FFF6CF,0 0 18px #FFD84A,0 0 40px #FFD84A}}
.ne-alone{{position:absolute;width:840px;height:760px;opacity:0;z-index:1;mix-blend-mode:screen}}
@font-face{{font-family:'Inter Tight';src:url('assets/InterTight.ttf');font-weight:100 900}}
@font-face{{font-family:'Instrument Serif';src:url('assets/InstrumentSerif-Italic.ttf');font-style:italic}}
.cm{{position:absolute;left:90px;right:90px;z-index:33;opacity:0;font-family:'Inter Tight'}}
.cm-campo{{position:relative;display:flex;align-items:center;gap:22px;height:120px;padding:0 18px;border-radius:60px;
 background:rgba(22,22,24,.8);border:3px solid rgba(255,255,255,.12);box-shadow:0 10px 30px rgba(0,0,0,.35)}}
.cm-av{{position:relative;width:80px;height:80px;border-radius:50%;background:#C9CBD0;flex:none;overflow:hidden;object-fit:cover}}
.cm-av i{{position:absolute;left:50%;top:13px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:#F4F5F7;
 box-shadow:0 30px 0 10px #F4F5F7}}
.cm-av.piccolo{{width:54px;height:54px;border:3px solid rgba(255,255,255,.85)}}
.cm-ph{{color:rgba(255,255,255,.45);font-weight:500;font-size:40px}}
.cm-tx{{color:#fff;font-weight:800;font-size:60px;letter-spacing:-1px}}
.cm-car{{width:5px;height:62px;background:#F4E06D;margin-left:-14px}}
.cm-in{{margin-left:auto;width:74px;height:74px;border-radius:50%;background:rgba(255,255,255,.18);color:#fff;font-weight:900;font-size:36px;
 display:flex;align-items:center;justify-content:center}}
.cm-riga{{position:absolute;left:0;top:0;display:flex;align-items:center;gap:16px;opacity:0;transform-origin:0 50%}}
.cm-bol{{position:relative;display:flex;align-items:baseline;gap:14px;padding:14px 34px 16px;border-radius:44px;background:#F4EFE6;color:#151515;
 box-shadow:0 10px 30px rgba(0,0,0,.3)}}
.cm-bol small{{font-size:30px;color:#8C8780;font-weight:500}}
.cm-bol b{{font-weight:800;font-size:56px;letter-spacing:-1.5px}}
.cm-cuore{{position:absolute;right:-18px;top:-20px;width:50px;height:50px;border-radius:50%;background:#fff;color:#EE4E6E;font-style:normal;
 font-size:30px;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 12px rgba(0,0,0,.25)}}
.cm-filo{{position:absolute;left:38px;top:94px;width:40px;height:64px;border-left:3px solid rgba(255,255,255,.6);border-bottom:3px solid rgba(255,255,255,.6);
 border-bottom-left-radius:16px;opacity:0;transform-origin:0 0}}
.cm-r{{top:140px;left:88px}}
.cm-scura{{display:flex;align-items:center;gap:18px;min-height:64px;padding:10px 12px 10px 26px;border-radius:36px;background:rgba(22,22,24,.86);color:#fff}}
.cm-attesa{{display:block;width:200px;height:34px;border-radius:18px;background:rgba(255,255,255,.22);margin-right:14px}}
.cm-rt{{display:none;font-weight:600;font-size:34px}}
.cm-chip{{display:inline-flex;align-items:center;gap:8px;background:#F4E06D;color:#141414;font-weight:800;font-size:28px;padding:8px 20px;
 border-radius:24px;white-space:nowrap}}
.cm-chip b{{font-size:24px}}
.nm{{position:absolute;left:0;right:0;text-align:center;z-index:33;opacity:0;font-family:'Inter Tight';transform-origin:50% 40%}}
.nm-n{{font-weight:800;line-height:0.9;letter-spacing:-0.055em;text-shadow:0 0 2px rgba(0,0,0,.55),0 4px 14px rgba(0,0,0,.6),0 10px 40px rgba(0,0,0,.45)}}
.nm-s{{font-weight:700;font-size:36px;letter-spacing:0.16em;color:#fff;opacity:0;margin-bottom:8px;text-shadow:0 0 2px rgba(0,0,0,.6),0 2px 10px rgba(0,0,0,.7)}}
.nm-r{{position:absolute;left:0;right:0;margin-top:12px;font-weight:800;font-size:46px;letter-spacing:0.5px;color:#fff;opacity:0;
 text-shadow:0 2px 10px rgba(0,0,0,.55)}}
.fermo{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;opacity:0;z-index:4}}
.fe-buio{{position:absolute;inset:0;z-index:5;opacity:0;pointer-events:none;
 background:radial-gradient(ellipse 75% 60% at 50% 48%,rgba(10,10,14,.32) 0%,rgba(10,10,14,.5) 60%,rgba(6,6,10,.78) 100%)}}
.fe{{position:absolute;inset:0;z-index:33;opacity:0}}
.fe-svg{{position:absolute;inset:0}}
.fe-svg line{{stroke:rgba(255,255,255,.9);stroke-width:3}}
.fe-svg .anello{{fill:none;stroke:#fff;stroke-width:4}}
.fe-svg .punto{{fill:#F4E06D;stroke:#1a1a1a;stroke-width:3}}
.et{{position:absolute;display:flex;align-items:center;gap:8px;height:96px;padding:0 30px 0 18px;border-radius:22px;background:#F6F1E7;color:#151515;
 font-family:'Inter Tight';font-weight:800;font-size:50px;letter-spacing:-1.5px;white-space:nowrap;box-shadow:0 10px 30px rgba(0,0,0,.35);opacity:0}}
.et-n{{font-family:'{fm["famiglia"]}';font-weight:500;font-size:24px;letter-spacing:0;background:#F4E06D;color:#3a3420;border-radius:10px;
 width:56px;height:56px;display:flex;align-items:center;justify-content:center;margin-right:12px}}
.et-p{{opacity:0;color:#151515}}
.pc{{position:absolute;inset:0;z-index:36;opacity:0;background:#0E1A1A}}
.pc-lab{{position:absolute;left:0;right:0;text-align:center;font-family:'Inter Tight';font-weight:800;font-size:26px;letter-spacing:0.5px;color:#EDE4D6}}
.pc-tit{{position:absolute;left:60px;right:60px;text-align:center;font-family:'Instrument Serif';font-style:italic;font-size:100px;line-height:1;color:#EDE4D6}}
.pc-l{{display:inline-block;opacity:0}}
.pc-filo{{position:absolute;left:539px;width:2px;height:66px;background:rgba(237,228,214,.55);transform-origin:50% 0}}
.pc-passo{{position:absolute;left:0;right:0;text-align:center;font-family:'Inter Tight';font-weight:800;font-size:66px;line-height:1;
 letter-spacing:-2px;color:#EDE4D6}}
.pc-passo.serif{{font-family:'Instrument Serif';font-style:italic;font-weight:400;font-size:78px;letter-spacing:0}}
.ck-posto{{position:absolute;left:105px;width:870px;z-index:33;transform-origin:50% 0}}
.ck{{position:relative;opacity:0;padding:28px 34px 28px;border-radius:34px;font-family:'Inter Tight';
 background:rgba(20,20,24,.88);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border:2px solid rgba(255,255,255,.12);
 box-shadow:0 20px 60px rgba(0,0,0,.45)}}
.ck-testa{{display:flex;align-items:center;justify-content:space-between;height:40px;margin-bottom:18px}}
.ck-lab{{display:flex;align-items:center;gap:14px;font-weight:600;font-size:24px;letter-spacing:5px;color:rgba(255,255,255,.66)}}
.ck-lab i{{width:10px;height:10px;border-radius:50%}}
.ck-conta{{font-weight:800;font-size:26px;padding:6px 18px;border-radius:20px;background:rgba(255,255,255,.12);color:#fff}}
.ck-barra{{display:flex;gap:10px;margin-bottom:16px}}
.ck-barra i{{flex:1;height:7px;border-radius:4px;background:rgba(255,255,255,.12);overflow:hidden}}
.ck-barra b{{display:block;height:100%;transform:scaleX(0);transform-origin:0 50%}}
.ck-riga{{display:flex;align-items:center;gap:22px;height:84px;padding:0 16px;margin:0 -16px 8px;border-radius:20px}}
.ck-riga:last-child{{margin-bottom:0}}
.ck-tondo{{flex:none;width:54px;height:54px;border-radius:50%;border:3px solid rgba(255,255,255,.35);display:flex;align-items:center;justify-content:center;box-sizing:border-box}}
.ck-tondo svg{{width:32px;height:32px;fill:none;stroke:#141414;stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round;opacity:0}}
.ck-vuoto{{flex:1;height:20px;border-radius:10px;background:rgba(255,255,255,.1);max-width:400px}}
.ck-tx{{font-weight:800;letter-spacing:-1.5px;color:#fff;opacity:0;white-space:nowrap}}
.ck-stella{{position:absolute;right:-14px;top:-18px;font-style:normal;font-size:40px;opacity:0}}
.ck-stella.b{{right:auto;left:-16px;top:auto;bottom:40%;font-size:26px}}
.ods{{position:absolute;right:40px;top:150px;z-index:33;opacity:0;font-family:'Inter Tight'}}
.od{{position:absolute;right:0;top:0;opacity:0;transform-origin:100% 0;text-align:right}}
.od-pann{{display:inline-flex;align-items:center;gap:10px;padding:14px;border-radius:26px;background:linear-gradient(#232831,#151920);
 box-shadow:0 18px 50px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.08)}}
.od-cella{{position:relative;width:150px;height:200px;border-radius:14px;overflow:hidden;
 background:linear-gradient(#2c323c 0%,#1a1e25 48%,#0f1217 52%,#20252d 100%);box-shadow:inset 0 2px 6px rgba(0,0,0,.6)}}
.od-cella:after{{content:"";position:absolute;left:0;right:0;top:50%;height:2px;background:rgba(0,0,0,.55)}}
.od-str{{position:absolute;left:0;right:0;top:0;display:flex;flex-direction:column}}
.od-str b{{height:200px;line-height:200px;text-align:center;font-weight:800;font-size:160px;color:#F2EADB;letter-spacing:-3px}}
.od-segno{{font-weight:800;font-size:160px;line-height:200px;color:#F4E06D;padding:0 4px}}
.od-lab{{margin-top:12px;border-top:4px solid #F4E06D;padding-top:8px}}
.od-lab span{{font-weight:800;font-size:46px;letter-spacing:1px;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.5)}}
.od-sotto{{font-weight:800;font-size:30px;letter-spacing:2px;color:#fff;opacity:0;text-shadow:0 2px 10px rgba(0,0,0,.6)}}
.pl{{position:absolute;left:40px;right:40px;display:flex;flex-wrap:wrap;justify-content:center;gap:16px;z-index:32;opacity:0;font-family:'Inter Tight'}}
.pl-p{{padding:14px 34px 16px;border-radius:44px;border:3px solid rgba(255,255,255,.85);background:rgba(0,0,0,.38);color:#fff;
 font-weight:700;font-size:44px;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);white-space:nowrap;opacity:0;text-shadow:0 2px 8px rgba(0,0,0,.4)}}
.pr2{{position:absolute;left:100px;right:100px;z-index:33;opacity:0;font-family:'Inter Tight';padding:40px 40px 34px;border-radius:30px;
 border:2.5px solid rgba(255,255,255,.55);background:rgba(10,10,12,.22);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}}
.pr2-lab{{position:absolute;left:50%;top:-24px;transform:translateX(-50%);padding:0 22px;font-weight:500;font-size:32px;color:#fff;
 text-shadow:0 2px 8px rgba(0,0,0,.6)}}
.pr2-tx{{font-weight:800;letter-spacing:-1.5px;color:#F2EADB;line-height:1.12;text-shadow:0 2px 12px rgba(0,0,0,.35);min-height:60px}}
.pr2-car{{display:inline-block;width:4px;height:1em;background:#fff;vertical-align:-0.12em;margin-left:4px}}
@font-face{{font-family:'Instrument Serif Italic';src:url('assets/InstrumentSerif-Italic.ttf')}}
.tg{{position:absolute;left:0;right:0;margin:0 auto;width:max-content;max-width:900px;z-index:34;opacity:0;
 padding:20px 46px 22px;border-radius:24px;text-align:center;color:#fff;box-shadow:0 10px 30px rgba(0,0,0,.28)}}
.tg b{{display:block;font-family:'Inter Tight';font-weight:800;font-size:64px;line-height:1.05;letter-spacing:-.5px}}
.tg i{{display:block;font-family:'Instrument Serif Italic';font-style:normal;font-size:80px;line-height:1}}
.pop{{position:absolute;left:0;right:0;margin:0 auto;width:820px;z-index:36;opacity:0;display:flex;align-items:center;gap:22px;
 padding:20px 26px;border-radius:30px;background:rgba(250,246,242,.93);box-shadow:0 14px 40px rgba(0,0,0,.3);font-family:'Inter Tight'}}
.pop-ad{{position:absolute;left:0;right:0;margin:0 auto;width:640px;z-index:36;opacity:0;border-radius:34px;overflow:hidden;background:#fff;
 box-shadow:0 18px 50px rgba(0,0,0,.35);font-family:'Inter Tight';text-align:center}}
.pop-ad-t{{padding:34px 30px;background:linear-gradient(90deg,#833AB4,#E1306C 55%,#F77737);color:#fff;font-weight:800;font-size:44px;line-height:1.1;
 text-transform:uppercase}}
.pop-ad-c{{padding:30px;font-weight:600;font-size:34px;color:#9A918A}}
.pop-ico{{flex:none;width:76px;height:76px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;
 font-style:normal;font-weight:900;font-size:40px}}
.pop-ico svg{{width:46px;height:46px}}
.pop-tx{{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}}
.pop-tx b{{font-weight:800;font-size:34px;color:#151515}}
.pop-tx span{{font-weight:500;font-size:29px;color:#333;line-height:1.2}}
.pop em{{align-self:flex-start;font-style:normal;font-weight:600;font-size:26px;color:#8a8580}}
.br{{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:44px;z-index:33;opacity:0}}
.br-i{{position:relative;width:210px;height:210px}}
.br-p{{position:absolute;inset:0;border-radius:36px;display:flex;align-items:center;justify-content:center;
 box-shadow:0 10px 26px rgba(0,0,0,.35)}}
.br-p svg{{width:100px;height:100px}}
.br-x{{position:absolute;left:-36px;top:-36px;width:282px;height:282px;overflow:visible}}
.br-x path{{fill:none;stroke-width:9;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;opacity:.92}}
.tf-scena{{position:absolute;width:400px;height:820px;z-index:31;perspective:1600px}}
.tf{{position:absolute;inset:0;border-radius:64px;background:#0B0B0D;padding:16px;opacity:0;font-family:'Inter Tight';
 box-shadow:0 0 0 3px #2a2a2e,0 0 0 5px #0a0a0a,0 40px 80px rgba(0,0,0,.55);overflow:hidden}}
.tf:before{{content:"";position:absolute;inset:16px;border-radius:50px;background:linear-gradient(#17181c,#111215)}}
.tf>*{{position:relative}}
.tf-isola{{position:absolute;left:50%;top:28px;width:116px;height:34px;margin-left:-58px;border-radius:20px;background:#000;z-index:3}}
.tf-stato{{display:flex;justify-content:space-between;padding:16px 30px 0;color:#fff;font-size:22px}}
.tf-stato span{{font-size:14px;letter-spacing:2px;padding-top:4px}}
.tf-testa{{display:flex;align-items:center;gap:14px;padding:26px 24px 16px;color:#fff}}
.tf-testa b{{display:block;font-size:26px;font-weight:700}}
.tf-testa small{{display:flex;align-items:center;gap:6px;font-size:18px;color:rgba(255,255,255,.55)}}
.tf-testa small i{{width:8px;height:8px;border-radius:50%;background:#4CD964}}
.tf-av{{width:52px;height:52px;border-radius:50%;background:#F4E06D;color:#141414;font-size:26px;display:flex;align-items:center;justify-content:center}}
.tf-chat{{padding:6px 18px;display:flex;flex-direction:column;gap:12px}}
.tf-m{{max-width:86%;padding:14px 18px;border-radius:20px;font-size:23px;line-height:1.25;opacity:0}}
.tf-m.app{{align-self:flex-start;background:#26282e;color:#fff}}
.tf-m.io{{align-self:flex-end;background:#F4E06D;color:#141414;font-weight:600}}
.tf-sch{{position:relative;padding:20px;border-radius:22px;background:#202228;color:#fff;opacity:0}}
.tf-sl{{font-size:16px;letter-spacing:3px;color:#F4E06D;font-weight:700;margin-bottom:10px}}
.tf-st{{font-size:34px;font-weight:800;line-height:1.1;letter-spacing:-1px;margin-bottom:18px}}
.tf-bot{{height:62px;border-radius:31px;background:#fff;color:#151515;font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center}}
.tf-onda{{position:absolute;left:50%;bottom:30px;width:80px;height:80px;margin-left:-40px;border-radius:50%;border:3px solid #F4E06D;opacity:0}}
.tf-scrivi{{position:absolute;left:30px;right:30px;bottom:34px;height:58px;border-radius:30px;background:#1f2126;color:rgba(255,255,255,.4);
 font-size:20px;display:flex;align-items:center;justify-content:space-between;padding:0 8px 0 22px}}
.tf-scrivi span{{width:42px;height:42px;border-radius:50%;background:#2c2e34;color:#fff;display:flex;align-items:center;justify-content:center}}
.tf-riflesso{{position:absolute;inset:0;border-radius:64px;background:linear-gradient(115deg,rgba(255,255,255,.10) 0%,rgba(255,255,255,0) 35%);pointer-events:none}}
.ob{{position:absolute;inset:0;opacity:0;pointer-events:none}}
.ob-c{{position:absolute;left:0;top:0;width:300px;height:534px;border-radius:24px;object-fit:cover;border:3px solid rgba(255,255,255,.9);
 box-shadow:0 20px 50px rgba(0,0,0,.45)}}
.sfu{{position:absolute;inset:0;z-index:45;opacity:0;pointer-events:none;overflow:hidden}}
.sfu-calda{{position:absolute;inset:-20%;opacity:0;mix-blend-mode:screen;
 background:radial-gradient(ellipse 70% 60% at 25% 75%,#FFC266 0%,#FF8A3D 40%,rgba(255,110,50,.35) 70%,rgba(255,110,50,.18) 100%),
 radial-gradient(ellipse 55% 50% at 80% 25%,#FFF0C8 0%,rgba(255,190,110,0) 70%)}}
.sfu-bianca{{position:absolute;inset:0;opacity:0;background:#FFFBF4}}
.tbox{{position:absolute;left:0;right:0;text-align:center;z-index:34;opacity:0}}
.tbox span{{display:inline-block;max-width:820px;padding:16px 30px 18px;background:#fff;color:#111;border-radius:6px;
 font-family:'{ft["famiglia"]}';font-weight:800;font-size:48px;line-height:1.15;box-shadow:0 8px 24px rgba(0,0,0,.25)}}
{css_scene(stile)}
.fc-marchio{{position:absolute;left:90px;top:300px;display:flex;align-items:center;gap:18px;{W};font-size:40px;font-stretch:100%}}
.fc-marchio i{{font-style:normal;{M};font-size:24px;background:#fff;color:{scuro};border-radius:10px;padding:10px 12px}}
.fc-tit{{position:absolute;left:90px;right:60px;top:430px}}
.fc-r{{{W};line-height:1.08;white-space:nowrap}}
.fc-acc{{color:{acc}}}
.fc-barrata{{position:relative;display:inline-block;--b:0}}
.fc-barrata:after{{content:"";position:absolute;left:-6px;right:-6px;top:52%;height:12px;background:{acc};transform:scaleX(var(--b));transform-origin:0 50%}}
.fc-barre{{display:flex;gap:18px;margin-top:40px}}
.fc-sc{{position:absolute;left:0;right:0;top:1150px;text-align:center;{M};font-size:24px;letter-spacing:4px;color:rgba(255,255,255,.75)}}
.fc-freccia{{position:absolute;left:50%;top:1210px;width:110px;height:110px;margin-left:-55px;border-radius:50%;background:{acc};color:#fff;
 font-size:64px;font-weight:900;display:flex;align-items:center;justify-content:center}}
.pan{{position:absolute;left:0;right:0;top:0;height:1000px;z-index:8;overflow:hidden;
 background:radial-gradient(ellipse 70% 55% at 50% 0%,rgba({P['viola_rgb']},.35),rgba({P['viola_rgb']},0) 70%),linear-gradient({P['fondo_alto']},{P['fondo']});
 background-image:radial-gradient(ellipse 70% 55% at 50% 0%,rgba({P['viola_rgb']},.35),rgba({P['viola_rgb']},0) 70%),
 linear-gradient(rgba(255,255,255,.045) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.045) 2px,transparent 2px),
 linear-gradient({P['fondo_alto']},{P['fondo']});background-size:100% 100%,72px 72px,72px 72px,100% 100%;
 box-shadow:0 30px 60px rgba(0,0,0,.85)}}
.pan:after{{content:"";position:absolute;left:0;right:0;bottom:0;height:140px;background:linear-gradient(rgba({P['fondo_rgb']},0),{P['fondo']})}}
.pan-el{{position:absolute;left:0;right:0;top:0;height:1000px;z-index:9;opacity:0;font-family:'Plus Jakarta Sans'}}
.pan-el.pieno{{height:1920px;z-index:29}}
.pan-fondo{{position:absolute;inset:0;overflow:hidden;background:
 radial-gradient(circle at 18% 22%,rgba({P['acc_rgb']},.7) 0 3px,transparent 4px),radial-gradient(circle at 82% 35%,rgba({P['viola_rgb']},.8) 0 3px,transparent 4px),
 radial-gradient(circle at 70% 70%,rgba({P['acc_rgb']},.6) 0 3px,transparent 4px),radial-gradient(circle at 25% 80%,rgba({P['blu_rgb']},.7) 0 3px,transparent 4px),
 radial-gradient(ellipse 85% 55% at 50% 35%,{P['fondo_pieno']},{P['fondo']} 72%)}}
.pan-fondo.chiaro{{background:radial-gradient(circle at 20% 30%,rgba({P['acc_rgb']},.5) 0 3px,transparent 4px),
 radial-gradient(circle at 80% 22%,rgba({P['viola_rgb']},.5) 0 3px,transparent 4px),linear-gradient({P['chiaro1']},{P['chiaro2']} 55%,{P['chiaro3']})}}
.pan-fondo.chiaro:after{{content:"";position:absolute;left:-60%;right:-60%;top:1180px;height:1300px;transform:perspective(600px) rotateX(64deg);
 transform-origin:50% 0;background-image:linear-gradient(rgba({P['griglia_rgb']},.45) 2px,transparent 2px),linear-gradient(90deg,rgba({P['griglia_rgb']},.45) 2px,transparent 2px);
 background-size:110px 110px;-webkit-mask:linear-gradient(rgba(0,0,0,.2),#000 40%);mask:linear-gradient(rgba(0,0,0,.2),#000 40%)}}
.pan-el.pieno.chiaro .pi,.pan-el.pieno.chiaro .pt-r.forte,.pan-el.pieno.chiaro .pt-r.corsivo,.pan-el.pieno.chiaro .pn,.pan-el.pieno.chiaro .pn-sopra{{color:{P['testo_chiaro']}}}
.pan-el.pieno.chiaro .pi svg{{color:{P['testo_chiaro']}}}
.pt-r{{position:absolute;left:60px;right:60px;text-align:center;color:#fff;opacity:0;line-height:1}}
.pt-r.corsivo{{font-family:'Instrument Serif';font-style:italic;font-size:118px}}
.pt-r.forte{{font-weight:800;font-size:100px;letter-spacing:-2px}}
.pt-r.accento{{font-weight:800;font-size:100px;letter-spacing:-2px;color:{P['acc']};text-shadow:0 0 40px rgba({P['acc_rgb']},.45)}}
.ps{{position:absolute;width:200px;height:330px;border-radius:30px;opacity:0;box-shadow:0 18px 40px rgba(0,0,0,.4);transform-origin:50% 60%}}
.ps-num{{position:absolute;left:0;right:0;top:70px;text-align:center;font-family:'Inter Tight';font-weight:900;font-size:150px;line-height:1;color:#fff;
 text-shadow:0 6px 20px rgba(0,0,0,.25)}}
.ps-play{{position:absolute;left:78px;top:110px;border-left:52px solid #fff;border-top:32px solid transparent;border-bottom:32px solid transparent}}
.ps b{{position:absolute;left:26px;right:26px;bottom:72px;height:14px;border-radius:7px;background:rgba(255,255,255,.75)}}
.ps b.corta{{right:80px;bottom:44px;background:rgba(255,255,255,.5)}}
.ps-nome{{position:absolute;left:-20px;right:-20px;top:350px;text-align:center;font-weight:700;font-size:32px;color:#fff}}
.ps-lab{{position:absolute;left:50%;top:-62px;transform:translateX(-50%);white-space:nowrap;font-style:normal;font-weight:700;font-size:30px;
 background:{P['acc']};color:#fff;padding:6px 22px;border-radius:24px;opacity:0}}
.pi{{position:absolute;width:220px;text-align:center;color:#fff;opacity:0}}
.pi svg{{width:180px;height:180px;color:#fff}}
.pi span{{display:block;margin-top:14px;font-weight:700;font-size:34px}}
.pi-x{{position:absolute;left:10px;right:10px;top:80px;height:14px;border-radius:7px;background:{P['x']};transform:rotate(-30deg) scaleX(0)}}
.pl2{{position:absolute;left:150px;right:150px;border-radius:30px;background:rgba({P['vetro_rgb']},.88);border:2px solid rgba(255,255,255,.12);
 padding:22px 26px;opacity:0;box-shadow:0 20px 50px rgba(0,0,0,.4)}}
.pl2-t{{font-weight:700;font-size:28px;color:rgba(255,255,255,.75);margin-bottom:14px}}
.pl2-r{{height:62px;border-radius:14px;margin-bottom:16px;padding-left:22px;display:flex;align-items:center;font-weight:700;font-size:30px;
 color:#fff;transform-origin:0 50%;opacity:0}}
.pl2-fine{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:{P['verde']};color:{P['fondo']};font-weight:800;font-size:40px;
 padding:14px 34px;border-radius:40px;opacity:0;box-shadow:0 0 40px rgba({P['verde_rgb']},.5)}}
.pf{{position:absolute;width:160px;height:160px;border-radius:28px;background:rgba({P['vetro_rgb']},.9);border:3px solid rgba(255,255,255,.18);
 color:rgba(255,255,255,.55);display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0}}
.pf svg{{width:80px;height:80px;color:currentColor}}
.pf span{{margin-top:8px;font-weight:700;font-size:22px;text-transform:uppercase;letter-spacing:1px}}
.pf-l{{position:absolute;height:4px;background:{P['acc']};border-radius:2px;transform-origin:0 50%;box-shadow:0 0 12px {P['acc']}}}
.pn-sopra{{position:absolute;left:0;right:0;text-align:center;font-family:'Instrument Serif';font-style:italic;font-size:70px;color:#fff}}
.pn{{position:absolute;left:0;right:0;text-align:center;font-weight:800;font-size:190px;letter-spacing:-6px;color:#fff;
 text-shadow:0 0 40px rgba({P['acc_rgb']},.45)}}
.pn-lab{{position:absolute;left:0;right:0;text-align:center;font-weight:700;font-size:38px;color:{P['acc']}}}
.pn-barre{{position:absolute;left:0;right:0;display:flex;justify-content:center;align-items:flex-end;gap:14px;height:170px}}
.pn-barre i{{width:44px;border-radius:8px 8px 0 0;background:linear-gradient({P['acc']},rgb({P['viola_rgb']}));transform-origin:50% 100%}}
.pc2{{position:absolute;left:150px;right:150px;height:340px;border-radius:34px;background:rgba({P['cta_rgb']},.92);border:3px solid {P['verde']};
 box-shadow:0 0 50px rgba({P['verde_rgb']},.25);padding:34px;opacity:0;text-align:center}}
.pc2-t{{font-family:'Instrument Serif';font-size:72px;color:#fff}}
.pc2-r{{font-size:26px;color:rgba(255,255,255,.6);margin:8px 0 26px;opacity:0}}
.pc2-b{{height:100px;border-radius:20px;background:{P['verde']};color:{P['fondo']};font-weight:800;font-size:40px;display:flex;align-items:center;
 justify-content:center;opacity:0}}
.pc2-m{{position:absolute;right:120px;bottom:30px;width:64px;height:64px;opacity:0}}
{css_sott}
</style>
<script src="{GSAP}"></script>
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D:.3f}" data-width="1080" data-height="1920">
<audio id="voce" src="assets/tagliato.mp4" data-start="0" data-media-start="0" data-duration="{D:.3f}" data-volume="1"></audio>
{chr(10).join(r.audio)}
{'<div class="pan"><i class="pan-luce"></i></div>' if diviso else ''}
{f'<div id="riq" style="left:{riq["left"]}px;top:{riq["top"]}px;width:{riq["w"]}px">' if riq else ''}<div id="cam" class="cam"{f' style="inset:auto;left:0;top:0;width:{riq["w"]}px;height:{1980 - riq["top"]}px"' if riq else ''}><video id="bg" src="assets/tagliato.mp4" style="{f'top:{riq["y"]}px;width:{riq["w"]}px;height:{round(1920 * riq["s"])}px' if riq else f'top:{sposta}px'}" muted playsinline data-start="0" data-media-start="0" data-duration="{D:.3f}"></video>
{chr(10).join(r.camera)}</div>{'</div>' if riq else ''}
<div class="mirino" id="mir"{'' if stile.get('mirino', True) else ' style="display:none"'}><i class="a"></i><i class="b"></i><i class="c"></i><i class="d"></i>
<div class="mir-lab" style="left:150px"><span class="rosso">●</span> REC <span id="tc">00:00:00</span></div>
<div class="mir-lab" style="right:200px">4K · 30FPS</div></div>
{chr(10).join(r.corpo)}
{zone_html}
</div>
<script>
const tl = gsap.timeline({{paused: true}});
const SEGNI = "#%&@$<>*+=?/_01XZ";
{sottotitoli.JS}
function decodifica(sel, testo, da, dur) {{
  const el = document.querySelector(sel); const o = {{p: 0}};
  tl.set(el, {{textContent: ""}}, Math.max(0, da - 0.001));
  tl.to(o, {{p: 1, duration: dur, ease: "none", onUpdate: () => {{
    const n = Math.floor(o.p * testo.length * 1.4); let s = "";
    for (let i = 0; i < testo.length; i++) {{
      const c = testo[i];
      if (c === " " || i < n - testo.length * 0.4) s += c;
      else if (i < n) s += SEGNI[(i * 7 + Math.floor(o.p * 30)) % SEGNI.length];
    }}
    el.textContent = o.p >= 1 ? testo : s;
  }}}}, da);
}}
function scrivi(sel, testo, da, a) {{
  const el = document.querySelector(sel); const o = {{p: 0}};
  tl.to(o, {{p: 1, duration: a - da, ease: "none", onUpdate: () => {{ el.textContent = testo.slice(0, Math.round(o.p * testo.length)); }}}}, da);
}}
function conta(sel, da_n, a_n, da, dur) {{
  const el = document.querySelector(sel); const o = {{v: da_n}};
  tl.to(o, {{v: a_n, duration: dur, ease: "power1.out", onUpdate: () => {{ el.textContent = Math.round(o.v); }}}}, da);
}}
function cronometro(sel, da, a) {{
  const el = document.querySelector(sel); const o = {{t: 0}};
  tl.to(o, {{t: a - da, duration: a - da, ease: "none", onUpdate: () => {{
    const s = Math.floor(o.t), f = Math.floor((o.t % 1) * 30);
    el.textContent = "00:" + String(s).padStart(2, "0") + ":" + String(f).padStart(2, "0"); }}}}, da);
}}
function orbita(sel, cx, cy, da, a, giri) {{
  // le copertine su un'ellisse attorno alla persona: davanti (z alto, grandi) o dietro il ritaglio (z basso, piccole)
  const carte = [...document.querySelectorAll(sel + " .ob-c")]; const o = {{t: 0}};
  const posa = () => {{
    const entra = Math.min(o.t / 0.6, 1), esce = Math.min(Math.max((a - da - o.t) / 0.5, 0), 1), f = entra * esce;
    carte.forEach((c, i) => {{
      const ang = (i / carte.length) * Math.PI * 2 + (o.t / (a - da)) * Math.PI * 2 * giri;
      const z = Math.cos(ang), x = cx + Math.sin(ang) * 430 * f, y = cy - 120 + z * 120 * f - Math.sin(ang) * 210 * f;
      const s = (0.55 + 0.4 * (z + 1) / 2) * (0.3 + 0.7 * f);
      c.style.transform = `translate(${{x - 150}}px, ${{y - 267}}px) scale(${{s}}) rotateY(${{Math.sin(ang) * -25}}deg)`;
      c.style.zIndex = z > 0 ? 6 : 1; c.style.filter = `brightness(${{0.75 + 0.25 * (z + 1) / 2}})`; c.style.opacity = f;
    }});
  }};
  posa();
  tl.to(o, {{t: a - da, duration: a - da, ease: "none", onUpdate: posa}}, da);
}}
{JS_CONTA}
{scena_libera.JS if getattr(r, "usa_libera", False) else ""}
cronometro("#tc", 0, {D:.3f});
tl.to("#mir", {{opacity: 0, duration: 0.25}}, {MIRINO_FINO if stile.get("mirino", True) else 0});
{chr(10).join(r.tl)}
tl.set({{}}, {{}}, {D:.3f});
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body></html>
"""
    if getattr(r, "usa_nuovi", False):   # gli effetti nuovi: il colore del brand come variabile
        pagina = pagina.replace("</style>", f":root{{--acc:{stile['colori']['accento']}}}" + effetti_nuovi.CSS + "</style>", 1)
    if getattr(r, "usa_libera", False):
        pagina = pagina.replace("</style>", scena_libera.CSS + "</style>", 1)
    if getattr(r, "usa_app", False):
        pagina = pagina.replace("</style>", CSS_APP + "</style>", 1)
    if riq:   # fondo chiaro, scritte scure: come lo Show and Tell
        pagina = pagina.replace("</style>", css_riquadro(r.P) + "</style>", 1)
        if stile.get("forte"):
            r.font_extra("Poppins-Bold.ttf")   # i titoli usano il font dei titoli dello stile (Anton, o quello scelto nella pagina)
            pagina = pagina.replace("</style>", "@font-face{font-family:'Poppins Bold';src:url('assets/Poppins-Bold.ttf')}"
                                    + css_forte(r.P, ft["famiglia"]) + "</style>", 1)
    pagina = font_degli_effetti(pagina, stile.get("sottotitoli_scelti") or propri)
    pagina = colore_degli_effetti(pagina, stile.get("accento_brand"))
    pagina = ritocchi.titoli(pagina, ft["famiglia"], stile.get("ritocchi_titoli"), stile["colori"]["accento"])
    pagina = ritocchi.testo_fisso(pagina, stile.get("testo_fisso"), stile.get("fisso"), ft["famiglia"], stile["colori"]["accento"])
    with open(os.path.join(reel, "index.html"), "w", encoding="utf-8") as f:
        f.write(pagina)
    with open(os.path.join(reel, "hyperframes.json"), "w", encoding="utf-8") as f:
        json.dump({"paths": {"assets": "assets"}}, f)
    print(f"Reel costruito (motore grafica): {len(piano.get('elementi', []))} elementi, {len(r.audio)} suoni, "
          f"finale da {finale_da:.1f} s, durata {D:.1f} s")
