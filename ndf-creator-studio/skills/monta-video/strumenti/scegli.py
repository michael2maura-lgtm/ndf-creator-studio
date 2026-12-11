"""Pagina "Scegli il tuo look": l'utente sceglie uno stile pronto, oppure parte da uno stile e cambia suoni e musica,
e salva. Le scelte finiscono in DATI/scelte.json e costruisci.py le usa da sole (comune.con_le_scelte).

    PY scegli.py              apre la pagina nel browser
    PY scegli.py --non-aprire non apre il browser (scrive solo l'indirizzo)
    PY scegli.py --resta      non si spegne quando si chiude la pagina e resta legata a chi la lancia (prove)

La pagina vive in un programma staccato da Claude (--server, lanciato da --ponte): se il cliente chiude la chat o
l'app, la pagina resta attaccata. Questo processo scrive l'indirizzo e poi ripete le righe del server (dal file
CASA/pagina.log) finché il server è acceso. Se il server di questa versione è già acceso si riusa; quello di una
versione vecchia si spegne, così la pagina nuova prende il suo indirizzo.

Righe che scrive:  PAGINA PRONTA <indirizzo>  /  SCELTE SALVATE <riassunto>  /  PAGINA CHIUSA
Il brand (colore, logo, nome, parole) non è qui: si fa in chat con brand.py.
Risponde solo da questo computer (127.0.0.1) e manda solo i file della pagina, dei suoni e delle anteprime.
Si spegne da sola 2 ore dopo che la pagina è stata chiusa (o mai aperta).
"""
import datetime
import json
import os
import subprocess
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comune import CASA, DATI, SCELTE, STUDIO, leggi, scrivi  # noqa: E402
import libreria_suoni  # noqa: E402
import anteprime  # noqa: E402


def video_anteprima(file, chiave, p):
    """Un'anteprima video: nel programma, nella copia del progetto o da GitHub (anteprime.py). True se la pagina
    può mostrarla. Il file vero si cerca (e se serve si scarica) solo quando la pagina lo chiede."""
    if os.path.exists(p) and not p.startswith(STUDIO):   # quelle degli stili del cliente, in DATI
        file[chiave] = p
        return True
    rel = os.path.relpath(p, STUDIO).replace(os.sep, "/")
    if anteprime.c_e(rel):
        file[chiave] = "anteprima:" + rel
        return True
    return False
import colore  # noqa: E402
import effetti  # noqa: E402
import sottotitoli  # noqa: E402
import ritocchi  # noqa: E402

PAGINA = os.path.join(STUDIO, "pagina", "scegli.html")
# Senza notizie dalla pagina per tanto si spegne. Prima erano 40 secondi, ma Chrome rallenta i timer delle schede in
# secondo piano (un ping al minuto o meno): il server si spegneva con la pagina ancora aperta e il telefono restava nero.
SPEGNI_DOPO = 2 * 60 * 60
PAGINA_EFFETTI = os.path.join(STUDIO, "pagina", "effetti.html")   # gli effetti: il cliente accende quelli che gli piacciono
PAGINA_VSL = os.path.join(STUDIO, "pagina", "vsl.html")   # la VSL: un reparto a sé, si copia la frase e si incolla in chat
FILE_VSL = ("vsl-1.mp4", "vsl-1.jpg", "vsl-2.mp4", "vsl-2.jpg")   # le anteprime della pagina VSL (testi d'esempio, nessun cliente)
TIPI = {".mp3": "audio/mpeg", ".wav": "audio/wav", ".m4a": "audio/mp4", ".mp4": "video/mp4", ".ttf": "font/ttf",
        ".jpg": "image/jpeg", ".png": "image/png"}

# i momenti del video in cui suona qualcosa: (chiave, titolo, quando, categorie della libreria da proporre)
MOMENTI = {
    "apertura": ("Apertura", "appena parte il video", ["Meme", "Colpi", "Transizioni"]),
    "transizione": ("Transizione", "quando cambia la scena e negli zoom", ["Transizioni"]),
    "impatto": ("Colpo", "sulla parola gigante", ["Colpi", "Meme"]),
    "colpo": ("Colpo", "nei momenti forti", ["Colpi", "Meme"]),
}
# i momenti che l'utente sceglie: solo quelli che cambiano il carattere del video. Gli altri (tastiera, click, pop,
# spunta, contatore...) li mette lo studio da solo quando servono, con i suoni dello stile. Lo zoom suona la transizione.
MOMENTI_MOTORE = {
    "grafica": ["transizione", "impatto", "apertura"],
    "": ["transizione", "colpo"],
}


def raccogli():
    """Tutto quello che serve alla pagina, e l'elenco dei file che si possono mandare (id -> percorso)."""
    file = {}
    suoni, visti = [], {}
    for cat, nome, gruppo, p, h in libreria_suoni.trova():
        file[h] = p
        visti[h] = len(suoni)
        suoni.append({"id": h, "nome": nome, "da": gruppo, "cat": cat})

    stili = []
    for base in (DATI, STUDIO):
        cart = os.path.join(base, "stili")
        for k in sorted(os.listdir(cart)) if os.path.isdir(cart) else []:
            j = os.path.join(cart, k, "stile.json")
            if not os.path.exists(j) or any(s["chiave"] == k for s in stili):
                continue
            st = leggi(j)
            if st.get("nascosto"):   # gli stili del cliente nascosti (Michael, 14/11: "ripartiamo da 0") non si mostrano
                continue
            motore = st.get("motore", "")
            di_serie = {}
            for mom, rel in st.get("suoni", {}).items():
                p = os.path.join(cart, k, rel)
                if not os.path.exists(p):
                    continue
                h = libreria_suoni.impronta(p)
                file[h] = p
                if h not in visti:  # suono che sta solo nello stile: entra nella libreria del suo momento
                    visti[h] = len(suoni)
                    cat = "Musiche" if mom == "musica" else MOMENTI.get(mom, ("", "", ["Oggetti e ambienti"]))[2][0]
                    suoni.append({"id": h, "nome": os.path.splitext(os.path.basename(rel))[0], "da": st.get("nome", k), "cat": cat})
                di_serie[mom] = h
            anteprima = os.path.join(cart, k, "anteprima.mp4")
            ha_anteprima = video_anteprima(file, "anteprima-" + k, anteprima)
            if os.path.exists(anteprima[:-4] + ".jpg"):  # la copertina: il browser non salta a un secondo preciso
                file["anteprima-" + k + "-jpg"] = anteprima[:-4] + ".jpg"
            tel_m = os.path.join(cart, k, "telefono.mp4")   # il reel montato del modello senza sottotitoli (la pagina li disegna)
            ha_telefono = video_anteprima(file, "telefono-" + k, tel_m)
            if st.get("sottotitoli_nome") in sottotitoli.CATALOGO:
                di_serie["sottotitoli"] = st["sottotitoli_nome"]
            momenti = [m for m in MOMENTI_MOTORE.get(motore, MOMENTI_MOTORE[""])]
            stili.append({"chiave": k, "modello": bool(st.get("modello")), "nome": st.get("nome", k), "descrizione": st.get("descrizione", ""), "mio": base == DATI and not os.path.isdir(os.path.join(STUDIO, "stili", k)),   # una copia di uno stile pronto non è "tuo"
                          "effetti": st.get("effetti"), "transizione": st.get("transizione", "bande" if motore == "grafica" else None),
                          "grafiche": motore == "grafica", "anteprima": ha_anteprima, "telefono": ha_telefono, "ordine": st.get("ordine", 50),
                          "pieno": bool(st.get("telefono_pieno")),   # Confronto, Domanda e risposta: il reel montato com'è
                          "diviso": st.get("layout") == "diviso",
                          "di_serie": di_serie,
                          "momenti": [{"chiave": m, "titolo": MOMENTI[m][0], "quando": MOMENTI[m][1],
                                       "categorie": MOMENTI[m][2]} for m in momenti]})
            font = os.path.join(cart, k, "font", "Archivo.ttf")
            if not os.path.exists(font):   # gli stili pronti usano la copia unica in STUDIO/font (ci/una_copia.py)
                font = os.path.join(STUDIO, "font", "Archivo.ttf") if "font/Archivo.ttf" in json.dumps(st) else ""
            if font and os.path.exists(font):
                file.setdefault("font-titoli", font)

    # i sottotitoli a tempo con la voce del video di esempio (pagina/telefono.json: parole dette e parole chiave).
    # Ogni pezzo = quello che il reel vero mostra in quel momento; la pagina lo accende seguendo il video.
    tj = os.path.join(STUDIO, "pagina", "telefono.json")
    tel_parole = leggi(tj) if os.path.exists(tj) else None

    def a_tempo(k, s):
        if not tel_parole:
            return None
        par, chi = tel_parole["parole"], set(tel_parole.get("chiave", []))
        _, corpo, tl, _ = sottotitoli.parti(k, par, chi, 1180, [], {"accento": "#A1C0E5", "accento_luce": "#A1C0E6"}, {"maiuscolo": "no"})
        tempi = "".join(tl)
        pezzi = []
        for c in corpo:
            m = re.match(r'<div class="st" id="u(\d+)"', c)
            if not m:
                continue
            i = m.group(1)
            da = re.search(r'tl\.set\("#u%s",\{opacity:1\},([\d.]+)\)' % i, tempi)
            fine = re.search(r'tl\.set\("#u%s",\{opacity:0\},([\d.]+)\)' % i, tempi)
            if not (da and fine):
                continue
            # ogni parola con il secondo in cui si dice (karaoke e parole che entrano una alla volta)
            def con_tempo(mw):
                j = mw.group(1)
                t = re.search(r'tl\.set\("#u%sw%s",\{(?:opacity:1|attr:\{"data-on":1\})\},([\d.]+)\)' % (i, j), tempi)
                return mw.group(0) + (f' data-t="{t.group(1)}"' if t else "")
            h = re.sub(r'id="u%s"' % i, f'id="v{i}"', c)
            h = re.sub(r'id="u%sw(\d+)"' % i, con_tempo, h)
            pezzi.append({"da": float(da.group(1)), "a": float(fine.group(1)), "html": h.replace("top:1180px", "top:1270px")})
        return pezzi

    # i sottotitoli disegnati dal vivo sul telefono della pagina: css e la riga di esempio, come nel reel vero.
    # Il colore del brand è un segnaposto che la pagina sostituisce con quello scelto.
    campione = [{"testo": t, "da": i * 0.4, "a": i * 0.4 + 0.35} for i, t in enumerate("ti faccio vedere come cambia".split())]
    sott = []
    for k, s in sottotitoli.CATALOGO.items():
        try:
            # le parole come le dici: il maiuscolo lo mette la pagina (così si può cambiare dal vivo)
            css, corpo, _, fonti = sottotitoli.parti(k, campione, {"vedere"} if s.get("base") else {"cambia"}, 1180, [], {"accento": "#A1C0E5", "accento_luce": "#A1C0E6"},
                                                     {"maiuscolo": "no"})
            css = css.replace(".st{text-transform:none}", "")
            for f in fonti:
                file["font/" + f] = os.path.join(STUDIO, "font", f)
            # due righe come in un reel vero: il primo pezzo della frase e quello con la parola chiave, una sotto l'altra
            prima = corpo[0] if corpo else ""
            chiave = next((c for c in corpo if 'class="w k"' in c), "")
            # sul petto, sotto la bocca: un pezzo solo a 1270, due pezzi uno sopra l'altro intorno a 1270
            if s.get("base"):   # gli stili base: un pezzo solo, quello con la parola importante
                riga = (chiave or prima).replace("top:1180px", "top:1270px")
            elif chiave and chiave != prima:
                riga = prima.replace("top:1180px", "top:1205px") + chiave.replace("top:1180px", "top:1345px")
            else:
                riga = prima.replace("top:1180px", "top:1270px")
            vivo = {"css": css.replace("url('assets/", "url('/file/font/"), "html": riga, "pezzi": a_tempo(k, s)}
        except Exception:   # uno stile che non si disegna: resta solo l'anteprima video
            vivo = None
        p = os.path.join(STUDIO, "sottotitoli", "anteprime", k + ".mp4")
        c_e = video_anteprima(file, "sott-" + k, p)
        if os.path.exists(p[:-4] + ".jpg"):
            file["sott-" + k + "-jpg"] = p[:-4] + ".jpg"
        sott.append({"chiave": k, "nome": s["nome"], "per": s["per"], "descrizione": s["descrizione"],
                     "anteprima": c_e, "vivo": vivo, "maiuscolo": bool(s.get("maiuscolo")), "modo": s["modo"],
                     "riquadro": "background:rgba(10,10,12" in s["css"] or "/*riq*/" in s["css"],
                     "base": bool(s.get("base")), "due": s.get("due_righe") == "sotto",
                     "k_fondo": bool(re.search(r"\.st \.k\{[^}]*background", s["css"]))})
    rit = ritocchi.per_la_pagina()
    for f in rit["font"]:
        file["font/" + f["file"]] = os.path.join(STUDIO, "font", f["file"])
    try:
        profilo = leggi(os.path.join(DATI, "profilo.json"))
    except (OSError, ValueError):
        profilo = {}

    eff = []
    for k, e in effetti.CATALOGO.items():
        if k in effetti.NASCOSTI:   # doppioni: nella pagina c'è solo la versione uguale al Creator Studio
            continue
        p = os.path.join(STUDIO, "effetti", "anteprime", k + ".mp4")
        c_e = video_anteprima(file, "eff-" + k, p)
        if os.path.exists(p[:-4] + ".jpg"):
            file["eff-" + k + "-jpg"] = p[:-4] + ".jpg"
        eff.append(dict(e, chiave=k, anteprima=c_e))

    ganci = []   # il passo «Il gancio»: le carte con l'anteprima di ognuno
    for g in effetti.GANCI:
        a = g.get("anteprima", g["effetto"])
        p = os.path.join(STUDIO, "effetti", "anteprime", a + ".mp4")
        c_e = video_anteprima(file, "gancio-" + g["k"], p)
        if os.path.exists(p[:-4] + ".jpg"):
            file["gancio-" + g["k"] + "-jpg"] = p[:-4] + ".jpg"
        ganci.append({"k": g["k"], "nome": g["nome"], "gruppo": g["gruppo"], "per": g["per"], "anteprima": c_e})

    looks = []
    for k, (nome, per, _, _, _) in colore.LOOK.items():
        p = os.path.join(STUDIO, "colore", "anteprime", k + ".jpg")
        if os.path.exists(p):
            file["look-" + k] = p
        looks.append({"chiave": k, "nome": nome, "per": per, "anteprima": os.path.exists(p)})

    # le scelte salvate l'ultima volta, rimesse come id
    per_percorso = {os.path.realpath(p): h for h, p in file.items()}
    scelte = None
    try:
        sc = leggi(SCELTE)
        scelte = {"strada": sc.get("strada", "pronto"), "reparto": sc.get("reparto"), "stile": sc.get("stile"),
                  "suoni": {m: ("" if v == "" else per_percorso.get(os.path.realpath(v)))
                            for m, v in sc.get("suoni", {}).items()},
                  "sottotitoli": sc.get("sottotitoli"), "effetti": sc.get("effetti"), "colore": sc.get("colore"), "velocita": sc.get("velocita"),
                  "transizione": sc.get("transizione"), "diviso": sc.get("diviso"),
                  **{k: sc[k] for k in ("modello", "grafica", "gancio", "accento", "chiusura", "parola", "ricevi", "durata", "punti", "testo_fisso", "note",
                                         "titoli", "sott", "fisso") if k in sc},
                  "musica": sc.get("musica") if sc.get("musica") in ("nessuna", "modello") else
                  per_percorso.get(os.path.realpath(sc["musica"])) if sc.get("musica") else None}
    except (OSError, ValueError):
        pass
    transizioni = {}
    for k in ("sfumatura", "bande", "taglio"):
        p = os.path.join(STUDIO, "transizioni", "anteprime", k + ".mp4")
        transizioni[k] = video_anteprima(file, "tr-" + k, p)
        if transizioni[k] and os.path.exists(p[:-4] + ".jpg"):
            file["tr-" + k + "-jpg"] = p[:-4] + ".jpg"
    stili.sort(key=lambda x: x.get("ordine", 50))   # i modelli dal più semplice al più movimentato
    tel = os.path.join(STUDIO, "pagina", "telefono.mp4")   # il video di esempio del telefono, uguale per tutti
    if os.path.exists(tel):
        file["telefono"] = tel
        if os.path.exists(tel[:-4] + ".jpg"):
            file["telefono-jpg"] = tel[:-4] + ".jpg"
    return {"ritocchi": rit, "brand": profilo.get("colore"), "parola_brand": profilo.get("parola"), "telefono": os.path.exists(tel), "gruppi": effetti.GRUPPI, "stili": stili, "suoni": suoni, "sottotitoli": sott, "effetti": eff, "ganci": ganci, "colori": looks, "transizioni": transizioni,
            "scelte": scelte, "slot": leggi(SLOT) if os.path.exists(SLOT) else [None, None, None]}, file


import re  # noqa: E402

SLOT = os.path.join(DATI, "stili-salvati.json")
CHIUSURE = ("commenta", "segui", "clicca", "niente")


def extra(corpo):
    """Le scelte in più della pagina (come le usa Claude nel piano): colore del brand, chiusura, durata, effetti in punti
    precisi ("quando dico"), testo fisso e note. Solo valori puliti."""
    out = {}
    if corpo.get("modello") in ("pulito", "ads", "animato"):
        out["modello"] = corpo["modello"]
    if corpo.get("grafica") in ("poca", "la giusta", "tanta"):   # quanto spesso mettere gli effetti scelti (Talking head)
        out["grafica"] = corpo["grafica"]
    if corpo.get("gancio") in [g["k"] for g in effetti.GANCI] + list(effetti.GANCI_ALTRI):   # il passo «Il gancio»
        out["gancio"] = corpo["gancio"]
    acc = str(corpo.get("accento") or "").strip()
    if re.fullmatch(r"#?[0-9A-Fa-f]{6}", acc):
        out["accento"] = "#" + acc.lstrip("#").upper()
    if corpo.get("chiusura") in CHIUSURE:
        out["chiusura"] = corpo["chiusura"]
        parola = re.sub(r"[^A-Za-zÀ-ÿ0-9]", "", str(corpo.get("parola") or ""))[:20]
        if parola:
            out["parola"] = parola.upper()
        ricevi = re.sub(r"\s+", " ", str(corpo.get("ricevi") or "")).strip()[:40]
        if ricevi and corpo["chiusura"] == "commenta":
            out["ricevi"] = ricevi
    try:
        d = int(corpo.get("durata") or 0)
        if 15 <= d <= 180:
            out["durata"] = d
    except (TypeError, ValueError):
        pass
    punti = []
    for r in (corpo.get("punti") or [])[:12]:
        quando, eff = str(r.get("quando") or "").strip()[:120], str(r.get("effetto") or "").strip()
        if quando and eff in effetti.CATALOGO:
            punti.append({"quando": quando, "effetto": eff, "testo": str(r.get("testo") or "").strip()[:60]})
    if punti:
        out["punti"] = punti
    fisso = str(corpo.get("testo_fisso") or "").strip()[:60]
    if fisso:
        out["testo_fisso"] = fisso
    note = str(corpo.get("note") or "").strip()[:1500]
    if note:
        out["note"] = note
    # font e lettere di titoli e sottotitoli (ritocchi.py), colori del testo fisso: solo valori conosciuti
    col = lambda v: "#" + v.lstrip("#").upper() if isinstance(v, str) and re.fullmatch(r"#?[0-9A-Fa-f]{6}", v) else None
    t = corpo.get("titoli") or {}
    titoli = {"font": t.get("font") if t.get("font") in ritocchi.FONT else None,
              "grassetto": t.get("grassetto") if t.get("grassetto") in (True, False) else None,
              "corsivo": t.get("corsivo") is True,
              "maiuscolo": t.get("maiuscolo") if t.get("maiuscolo") in ("su", "giu") else None,
              "ombra": t.get("ombra") if t.get("ombra") in ritocchi.OMBRE else None}
    try:
        g = int(t.get("grandezza") or 100)
        titoli["grandezza"] = max(70, min(140, g))
    except (TypeError, ValueError):
        titoli["grandezza"] = 100
    titoli = {k: v for k, v in titoli.items() if v not in (None, False) and not (k == "grandezza" and v == 100)}
    if titoli:
        out["titoli"] = titoli
    v = corpo.get("sott") or {}
    sott = {"font": v.get("font") if v.get("font") in ritocchi.FONT else None,
            "font_k": v.get("font_k") if v.get("font_k") in ritocchi.FONT else None,
            "grassetto": v.get("grassetto") if v.get("grassetto") in (True, False) else None,
            "corsivo": v.get("corsivo") is True,
            "maiuscolo": v.get("maiuscolo") if v.get("maiuscolo") in ("su", "giu", "no") else None,
            "ombra": v.get("ombra") if v.get("ombra") in ritocchi.OMBRE else None,
            "testo": col(v.get("testo")), "evidenza": col(v.get("evidenza")), "riquadro": col(v.get("riquadro"))}
    sott = {k: x for k, x in sott.items() if x not in (None, False)}
    if sott:
        out["sott"] = sott
    f = corpo.get("fisso") or {}
    fisso = {"testo": col(f.get("testo")), "sfondo": "nessuno" if f.get("sfondo") == "nessuno" else col(f.get("sfondo"))}
    fisso = {k: x for k, x in fisso.items() if x}
    if fisso and out.get("testo_fisso"):
        out["fisso"] = fisso
    return out


VIDEO_PAGINA = os.path.join(DATI, "video-pagina")          # la copia del video caricato nella pagina
VIDEO_SCELTO = os.path.join(DATI, "video-pagina.json")     # {"file", "nome", "quando"}: lo legge monta-video
ESTENSIONI = (".mp4", ".mov", ".m4v", ".webm")


def salva_video(h):
    """Copia nella cartella dello studio il video che l'utente ha caricato nella pagina (a pezzi, anche se è grande)."""
    import urllib.parse
    n = int(h.headers.get("Content-Length") or 0)
    if n <= 0 or n > 8_000_000_000:
        return 400, b"{}"
    nome = urllib.parse.unquote(h.headers.get("X-Nome") or "video.mp4")[:120]
    est = os.path.splitext(nome)[1].lower()
    est = est if est in ESTENSIONI else ".mp4"
    os.makedirs(VIDEO_PAGINA, exist_ok=True)
    dest = os.path.join(VIDEO_PAGINA, "video" + est)
    tmp = dest + ".parte"
    resto = n
    with open(tmp, "wb") as out:
        while resto > 0:
            pezzo = h.rfile.read(min(resto, 1 << 20))
            if not pezzo:
                break
            out.write(pezzo)
            resto -= len(pezzo)
    if resto > 0:
        os.remove(tmp)
        return 400, b"{}"
    for e in ESTENSIONI:   # una copia sola: quella di prima (anche con un'altra estensione) se ne va
        vecchio = os.path.join(VIDEO_PAGINA, "video" + e)
        if vecchio != dest and os.path.exists(vecchio):
            os.remove(vecchio)
    os.replace(tmp, dest)
    scrivi(VIDEO_SCELTO, {"file": dest, "nome": nome, "quando": datetime.datetime.now().isoformat(timespec="seconds")})
    print(f"VIDEO CARICATO {nome}", flush=True)
    return 200, b"{}"


def togli_video():
    """L'utente è tornato all'esempio: niente più video della pagina."""
    if os.path.exists(VIDEO_SCELTO):
        os.remove(VIDEO_SCELTO)
    for e in ESTENSIONI:
        p = os.path.join(VIDEO_PAGINA, "video" + e)
        if os.path.exists(p):
            os.remove(p)


class Pagina(BaseHTTPRequestHandler):
    dati, file, ultimo_ping, server = None, {}, None, None

    def log_message(self, *a):
        pass

    def _manda(self, codice, corpo, tipo="application/json; charset=utf-8"):
        self.send_response(codice)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corpo)

    def _nostro(self):
        return self.headers.get("Host", "").split(":")[0] in ("127.0.0.1", "localhost")

    def do_GET(self):
        if not self._nostro():
            return self._manda(403, b"{}")
        percorso = self.path.split("?")[0]
        if percorso == "/chi":   # quale studio risponde: lo chiede main() prima di lanciarne un altro
            return self._manda(200, json.dumps({"studio": STUDIO}).encode())
        if percorso in ("/", "/effetti", "/vsl"):
            with open({"/": PAGINA, "/effetti": PAGINA_EFFETTI, "/vsl": PAGINA_VSL}[percorso], "rb") as f:
                return self._manda(200, f.read(), "text/html; charset=utf-8")
        if percorso[1:] in FILE_VSL:
            with open(os.path.join(STUDIO, "pagina", percorso[1:]), "rb") as f:
                return self._manda(200, f.read(), TIPI[os.path.splitext(percorso)[1]])
        if percorso == "/dati":
            Pagina.dati, Pagina.file = raccogli()
            return self._manda(200, json.dumps(Pagina.dati, ensure_ascii=False).encode())
        if percorso.startswith("/file/") and percorso[6:] in Pagina.file:
            p = Pagina.file[percorso[6:]]
            if p.startswith("anteprima:"):   # un'anteprima video: si cerca (o si scarica) solo adesso
                p = anteprime.dove(p[len("anteprima:"):])
                if not p:
                    return self._manda(404, b"{}")
            with open(p, "rb") as f:
                return self._manda(200, f.read(), TIPI.get(os.path.splitext(p)[1].lower(), "application/octet-stream"))
        self._manda(404, b"{}")

    def do_POST(self):
        try:
            return self._post()
        except Exception as e:   # mai una risposta vuota: la pagina direbbe "si è staccata" e il cliente non sa perché
            print(f"PAGINA ERRORE {self.path}: {type(e).__name__}: {e}", flush=True)
            try:
                self._manda(500, json.dumps({"errore": "Non sono riuscito a salvare. Scrivi in chat: ripara lo studio"},
                                            ensure_ascii=False).encode())
            except Exception:
                pass

    def _post(self):
        if not self._nostro():
            return self._manda(403, b"{}")
        if self.path == "/video":   # il video caricato nella pagina: "montami il video" monta questo, senza riallegarlo
            return self._manda(*salva_video(self))
        if self.path == "/video-togli":
            togli_video()
            return self._manda(200, b"{}")
        corpo = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
        if self.path == "/ping":
            Pagina.ultimo_ping = time.time()
            return self._manda(200, b"{}")
        if self.path == "/spegni":   # una versione nuova prende il posto di questa
            self._manda(200, b"{}")
            print("PAGINA CHIUSA", flush=True)
            threading.Thread(target=Pagina.server.shutdown, daemon=True).start()
            return
        if self.path == "/salva-effetti":   # solo gli effetti accesi; le altre scelte restano come sono
            accesi = [k for k in (corpo.get("effetti") or []) if k in effetti.CATALOGO]
            sc = leggi(SCELTE) if os.path.exists(SCELTE) else {}
            sc["effetti"] = accesi
            sc["aggiornato"] = datetime.datetime.now().isoformat(timespec="seconds")
            scrivi(SCELTE, sc)
            print(f"EFFETTI SALVATI {len(accesi)}: {', '.join(accesi)}", flush=True)
            return self._manda(200, b"{}")
        if self.path == "/slot":   # i 3 stili salvati: {"n": 0-2, "nome": ..., "scelte": {...}} oppure "scelte": null per svuotare
            slot = leggi(SLOT) if os.path.exists(SLOT) else [None, None, None]
            n = corpo.get("n")
            if n not in (0, 1, 2):
                return self._manda(400, b"{}")
            slot[n] = {"nome": str(corpo.get("nome") or f"Stile {n + 1}")[:30], "scelte": corpo["scelte"]} if corpo.get("scelte") else None
            scrivi(SLOT, slot)
            return self._manda(200, json.dumps(slot).encode())
        if self.path == "/salva":
            stili = {s["chiave"]: s for s in Pagina.dati["stili"]}
            st = stili.get(corpo.get("stile"))   # il modello è facoltativo: il look vale per tutti gli stili
            di_serie = st["di_serie"] if st else {}
            suoni = {}
            for m, h in (corpo.get("suoni") or {}).items() if st else []:
                if h == "":
                    suoni[m] = ""
                elif h in Pagina.file and h != di_serie.get(m):
                    suoni[m] = Pagina.file[h]
            musica = corpo.get("musica")   # None = la sceglie lo studio dal tono del video
            if musica and musica not in ("nessuna", "modello"):
                musica = Pagina.file.get(musica)   # un brano preciso: vale con qualsiasi modello
            sott = corpo.get("sottotitoli")
            if sott not in sottotitoli.CATALOGO or sott == di_serie.get("sottotitoli"):
                sott = None  # quelli dello stile
            look = corpo.get("colore") if corpo.get("colore") in colore.LOOK and corpo.get("colore") != "originale" else None
            vel = corpo.get("velocita") if corpo.get("velocita") in (1, 1.2) else None  # None = di serie (comune.VELOCITA)
            prima = leggi(SCELTE) if os.path.exists(SCELTE) else {}
            # i reparti (Michael, 07/12/2026): si sceglie UNA cosa sola; un formato sta dentro Crea il tuo. Un formato e uno stile pronto si usano
            # com'è: gli effetti della pagina Effetti restano salvati ma valgono solo con «Crea il tuo» (comune.py)
            reparto = corpo.get("reparto") if corpo.get("reparto") in ("formati", "pronti", "crea") else None
            e = extra(corpo)
            if reparto in ("formati", "pronti"):
                e.pop("grafica", None)
                e.pop("gancio", None)
            scrivi(SCELTE, {"strada": "crea", "reparto": reparto, "stile": st["chiave"] if st else None, "colore": look, "velocita": vel,
                            "sottotitoli": sott, "effetti": prima.get("effetti"),   # gli effetti li salva la pagina Effetti
                            "suoni": suoni,
                            "musica": musica, **e,
                            "aggiornato": datetime.datetime.now().isoformat(timespec="seconds")})
            print(f"SCELTE SALVATE reparto={reparto or 'nessuno'} modello={st['chiave'] if st else 'nessuno'} look={look or 'naturale'} sottotitoli={sott or 'dello stile'} "
                  f"gancio={e.get('gancio', '-')} titoli={e.get('titoli', 'dello stile')} ritocchi sottotitoli={e.get('sott', 'nessuno')} "
                  f"musica={'nessuna' if musica == 'nessuna' else ('cambiata' if musica else 'di serie')} velocita={vel or 'di serie'}", flush=True)
            return self._manda(200, b"{}")
        self._manda(404, b"{}")


LOG = os.path.join(CASA, "pagina.log")
PORTE = (4848, 4849, 4850)
WIN = os.name == "nt"


def _chiedi(url, metodo="GET", attesa=2):
    import urllib.request
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=b"{}" if metodo == "POST" else None,
                                                           method=metodo), timeout=attesa) as r:
            return json.loads(r.read() or b"{}")
    except Exception:
        return None


def _gia_acceso():
    """L'indirizzo del server di questa versione se è già acceso; spegne quelli delle versioni vecchie."""
    for porta in PORTE:
        url = f"http://127.0.0.1:{porta}/"
        chi = _chiedi(url + "chi")
        if chi is None:
            continue
        if os.path.normcase(os.path.abspath(chi.get("studio", ""))) == os.path.normcase(os.path.abspath(STUDIO)):
            return url
        _chiedi(url + "spegni", "POST")
        time.sleep(0.5)
    return None


def _staccato(argomenti):
    """Lancia questo file con altri argomenti, staccato da chi lo ha lanciato (Claude, il terminale)."""
    cmd = [sys.executable, *(["-X", "utf8"] if WIN else []), os.path.abspath(__file__), *argomenti]
    extra = {}
    if WIN:
        extra["creationflags"] = 0x00000008 | 0x00000200 | 0x08000000   # DETACHED, NEW_PROCESS_GROUP, NO_WINDOW
    else:
        extra["start_new_session"] = True
    os.makedirs(CASA, exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as log:
        try:
            return subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=log, stderr=log, cwd=STUDIO,
                                    close_fds=True, **extra)
        except OSError:
            return None


def ponte():
    """Fa partire il server e si chiude subito: così il server non risulta figlio di Claude e non si spegne con lui."""
    argomenti = ["--server"] + [a for a in sys.argv[1:] if a not in ("--ponte",)]
    _staccato(argomenti)


def staccata():
    """Il modo normale: il server sta in un programma a parte, qui si scrivono le sue righe."""
    url = _gia_acceso()
    inizio = os.path.getsize(LOG) if os.path.exists(LOG) else 0
    if not url:
        _staccato(["--ponte"] + [a for a in sys.argv[1:]])
        fino = time.time() + 120
        while time.time() < fino and not url:
            time.sleep(0.3)
            for porta in PORTE:
                chi = _chiedi(f"http://127.0.0.1:{porta}/chi", attesa=1)
                if chi and os.path.normcase(os.path.abspath(chi.get("studio", ""))) == os.path.normcase(os.path.abspath(STUDIO)):
                    url = f"http://127.0.0.1:{porta}/"
                    break
        if not url:   # non è partito staccato: si fa come prima, legato a chi lo lancia
            print("PAGINA: non riesco a staccarla da Claude, la apro qui", flush=True)
            return server()
    print("LEGGI: regole/pagina.md", flush=True)
    print(f"PAGINA PRONTA {url}", flush=True)
    if "--non-aprire" not in sys.argv:
        webbrowser.open(url)
    letto, mancate = inizio, 0
    while mancate < 3:   # ripete SCELTE SALVATE e le altre righe finché il server risponde
        time.sleep(2)
        try:
            with open(LOG, encoding="utf-8", errors="replace") as f:
                f.seek(letto)
                nuovo = f.read()
                letto = f.tell()
        except OSError:
            nuovo = ""
        for riga in nuovo.splitlines():
            if riga.startswith(("SCELTE SALVATE", "EFFETTI SALVATI", "PAGINA CHIUSA", "PAGINA ERRORE")):
                print(riga, flush=True)
        if "PAGINA CHIUSA" in nuovo:
            return
        mancate = 0 if _chiedi(url + "chi") is not None else mancate + 1


def main():
    if "--ponte" in sys.argv:
        return ponte()
    if "--server" in sys.argv or "--resta" in sys.argv:
        return server()
    return staccata()


def server():
    Pagina.dati, Pagina.file = raccogli()
    server = None
    for porta in (*PORTE, 0):
        try:
            server = ThreadingHTTPServer(("127.0.0.1", porta), Pagina)
            break
        except OSError:
            continue
    url = f"http://127.0.0.1:{server.server_address[1]}/"
    Pagina.server = server
    if "--server" not in sys.argv:
        print("LEGGI: regole/pagina.md", flush=True)
    print(f"PAGINA PRONTA {url}", flush=True)
    if "--non-aprire" not in sys.argv and "--server" not in sys.argv:
        webbrowser.open(url)
    Pagina.ultimo_ping = Pagina.ultimo_ping or time.time()   # staccata: si spegne anche se la pagina non si apre mai

    def guardiano():  # si spegne quando la pagina è chiusa da 2 ore (un ricaricamento o una scheda dietro non contano)
        while True:
            time.sleep(5)
            if Pagina.ultimo_ping and time.time() - Pagina.ultimo_ping > SPEGNI_DOPO:
                print("PAGINA CHIUSA", flush=True)
                server.shutdown()
                return

    if "--resta" not in sys.argv:
        threading.Thread(target=guardiano, daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
