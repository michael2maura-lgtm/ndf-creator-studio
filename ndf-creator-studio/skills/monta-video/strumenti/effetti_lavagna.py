"""Il format Lavagna (Michael, 2026-11-30): la lavagna scura e calda nella metà alta dello schermo, la persona sotto nel
suo video (niente scontorno). Tutto scritto a mano col gesso mentre la persona parla: le scritte si scrivono da
sinistra a destra, i tratti (sottolineature, frecce, croci, spunte, gradini) si disegnano. Una lavagna spiega una cosa
sola (regola di Linee); tra una e l'altra passa il cancellino. Niente sottotitoli: le parole le porta la lavagna.
Metodo visto nella Lavagna di Editing AI (lavagna sopra, persona sotto, schemi che cambiano con quello che si dice);
colori, grafica e codice nostri.

Nel piano, una lavagna per volta:
  {"tipo": "lavagna", "schema": "gancio", "da": 0, "a": 4.1, "titolo": "Odiavo editare", "sotto": "i video"}
  {"tipo": "lavagna", "schema": "elenco", "da": 4.3, "a": 10, "titolo": "Prima",
   "voci": [{"testo": "Un sacco di tempo", "segno": "no", "t": 6.9}], "chiusa": {"testo": "la svolta!", "t": 11.2}}
  {"tipo": "lavagna", "schema": "causa", "da": 4.3, "a": 13.6, "causa": {"testo": "Editare i video", "t": 4.4},
   "voci": [{"testo": "tempo", "segno": "no", "t": 6.9}, {"testo": "soldi", "segno": "no", "t": 9.2}], "chiusa": {...}}
  {"tipo": "lavagna", "schema": "passi", "da": 13.8, "a": 20.6, "titolo": "Adesso",
   "voci": [{"testo": "giri", "t": 14.1}, {"testo": "Claude monta", "t": 16.2}, {"testo": "reel pronto", "t": 17.2}]}
  {"tipo": "lavagna", "schema": "processo", ...stesse voci...}    in fila con le frecce (al massimo 3)
  "segno": "si" (✓), "no" (✗) o niente; "t" = il secondo in cui la persona lo dice. Le parole sono quelle dette.
"""
import html

LAVAGNA = "#221B17"
GESSO = "#F1EDE6"
VERDE_G, ROSSO_G = "#9FD8A8", "#F09A8E"
ALTA = 940            # dove finisce la lavagna
TESTA_Y = 900         # dove cade la cima della testa, appena sotto la lavagna
LARGO = 900           # quanto spazio c'è per scrivere in larghezza


def gesso_acc(c):
    """l'accento del brand come gesso pastello (mescolato al bianco)"""
    v = [int(c.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{round(x + (255 - x) * 0.35):02X}" for x in v)


def misura(testo, massimo, largo=LARGO):
    """la grandezza della scritta perché stia nella larghezza (il gesso è largo circa 0,45 della grandezza)"""
    return int(max(52, min(massimo, largo / (0.4 * max(len(testo), 1)))))


def prepara(r, cart, piano, stile, faccia, D):
    cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
    top = round(TESTA_Y - cima)
    r.lav = {"n": 0, "acc": gesso_acc(stile["colori"]["accento"])}
    piano["sottotitoli"] = False   # le parole le porta la lavagna
    r.font_extra("Caveat.ttf")
    r.corpo.append(
        "<style>@font-face{font-family:'Gesso';src:url('assets/Caveat.ttf');font-weight:400 700}"
        f"#bg{{top:{top}px!important}}"
        f"#lav{{position:absolute;left:0;top:0;width:1080px;height:{ALTA}px;z-index:15;pointer-events:none;background:"
        "radial-gradient(ellipse 80% 70% at 40% 35%,rgba(255,255,255,.06),rgba(255,255,255,0) 70%),"
        f"radial-gradient(ellipse 60% 40% at 75% 70%,rgba(255,255,255,.035),rgba(255,255,255,0) 70%),{LAVAGNA};"
        "-webkit-mask-image:linear-gradient(#000 88%,transparent 100%);mask-image:linear-gradient(#000 88%,transparent 100%)}"
        "#lav-grana{position:absolute;inset:0;opacity:.25;mix-blend-mode:screen}"
        ".lg{position:absolute;font-family:'Gesso';font-weight:700;line-height:1;white-space:nowrap;filter:url(#gesso);"
        "text-shadow:0 0 1px rgba(255,255,255,.3);z-index:16}"
        f".lt{{position:absolute;left:0;top:0;width:1080px;height:{ALTA}px;z-index:16;overflow:visible}}"
        ".lt path{stroke-dasharray:1;stroke-dashoffset:1;fill:none;stroke-linecap:round;stroke-linejoin:round}"
        "</style>"
        '<svg width="0" height="0" style="position:absolute"><filter id="gesso"><feTurbulence type="fractalNoise" '
        'baseFrequency=".9" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="3"/>'
        '<feComponentTransfer><feFuncA type="table" tableValues="0 .9 1"/></feComponentTransfer></filter>'
        '<filter id="rumore"><feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="3"/>'
        '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 0"/></filter></svg>'
        f'<div id="lav"><svg id="lav-grana" viewBox="0 0 1080 {ALTA}"><rect width="1080" height="{ALTA}" filter="url(#rumore)"/></svg></div>')
    return 1600   # non usati (niente sottotitoli), ma il motore vuole un numero


class Lav:
    """una lavagna: raccoglie scritte e tratti, poi li mette nella pagina e li cancella alla fine"""

    def __init__(self, r, n):
        self.r, self.n, self.k, self.ids = r, n, 0, []

    def _id(self):
        self.k += 1
        i = f"l{self.n}x{self.k}"
        self.ids.append(i)
        return i

    def scrivi(self, testo, x, y, size, t, colore=GESSO):
        i = self._id()
        dur = max(0.35, min(0.9, len(testo) * 0.035))
        self.r.corpo.append(f'<div class="lg" id="{i}" style="left:{x}px;top:{y}px;font-size:{size}px;color:{colore}">'
                            f'{html.escape(testo)}</div>')
        self.r.tl.append(f'tl.fromTo("#{i}",{{clipPath:"inset(-20% 100% -20% -2%)"}},{{clipPath:"inset(-20% -2% -20% -2%)",'
                         f'duration:{dur:.2f},ease:"none"}},{t:.2f});')

    def tratto(self, d, t, colore=GESSO, w=6, dur=0.5):
        i = self._id()
        self.r.corpo.append(f'<svg class="lt" id="{i}" viewBox="0 0 1080 {ALTA}"><path d="{d}" stroke="{colore}" '
                            f'stroke-width="{w}" pathLength="1" filter="url(#gesso)"/></svg>')
        self.r.tl.append(f'tl.fromTo("#{i} path",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:{dur},ease:"power3.inOut"}},{t:.2f});')

    def segno(self, s, x, y, t):
        if s == "no":
            self.tratto(f"M{x} {y} L{x + 40} {y + 40} M{x + 40} {y} L{x} {y + 40}", t, ROSSO_G, 7, 0.3)
        elif s == "si":
            self.tratto(f"M{x} {y + 22} L{x + 15} {y + 38} L{x + 46} {y}", t, VERDE_G, 7, 0.3)
        if s in ("si", "no"):
            self.r.suono("pop", t, 0.12)

    def sottolinea(self, x, y, w, t, colore=GESSO, spessore=6):
        self.tratto(f"M{x} {y} C{x + w * .35:.0f} {y - 8} {x + w * .7:.0f} {y + 4} {x + w} {y - 4}", t, colore, spessore)

    def cancella(self, t):
        sel = ",".join("#" + i for i in self.ids)
        if sel:
            self.r.tl.append(f'tl.to("{sel}",{{opacity:0,filter:"blur(4px)",x:-30,duration:.35,ease:"power2.in"}},{t:.2f});')
            self.r.suono("sfumatura", t, 0.1)


def _t(v, d):
    return float(v.get("t", d)) if isinstance(v, dict) else d


def lavagna(r, e, faccia):
    r.lav["n"] += 1
    L = Lav(r, r.lav["n"])
    acc = r.lav["acc"]
    da, a = float(e.get("da", 0)), float(e.get("a", r.D))
    schema = e.get("schema", "elenco")
    voci = [v if isinstance(v, dict) else {"testo": str(v)} for v in (e.get("voci") or [])][:4]
    tit = str(e.get("titolo") or "")
    if schema == "gancio":
        size = misura(tit, 150)
        L.scrivi(tit, 90, 300, size, da + 0.05, acc)
        if e.get("sotto"):
            sotto = str(e["sotto"])
            L.scrivi(sotto, 360, 300 + size + 30, misura(sotto, 110, 640), da + 0.6)
        L.sottolinea(330, 300 + size * 2 + 40, 490, da + 0.9, acc, 8)
    elif schema == "causa":
        c = e.get("causa") or {"testo": tit}
        L.scrivi(str(c["testo"]), 60, 330, misura(str(c["testo"]), 96, 500), _t(c, da + 0.1))
        ys = {1: [330], 2: [190, 456], 3: [160, 330, 500]}[max(1, min(3, len(voci)))]
        for v, y in zip(voci, ys):
            t = _t(v, da)
            L.tratto(f"M560 380 C610 {(380 + y + 50) / 2:.0f} 640 {y + 60} 690 {y + 55} M668 {y + 40} L692 {y + 55} L670 {y + 76}", t - 0.2)
            L.segno(v.get("segno"), 720, y + 32, t)
            col = ROSSO_G if v.get("segno") == "no" else VERDE_G if v.get("segno") == "si" else GESSO
            L.scrivi(str(v["testo"]), 780, y, misura(str(v["testo"]), 96, 280), t + 0.05, col)
    elif schema in ("passi", "scala"):
        if tit:
            L.scrivi(tit, 80, 200, misura(tit, 96, 600), da + 0.05)
            L.sottolinea(82, 315, 320, da + 0.4)
        n = max(1, len(voci))
        testi = [f"{k + 1} {v['testo']}" for k, v in enumerate(voci)]
        # ogni gradino largo quanto la sua scritta (Michael, 2026-11-30: "Claude monta" usciva dalla scala)
        pesi = [max(len(x), 6) for x in testi]
        larghi = [round(960 * p / sum(pesi)) for p in pesi]
        x0 = 60
        for k, v in enumerate(voci):
            t = _t(v, da)
            w, y0 = larghi[k], 760 - k * 120
            L.tratto(f"M{x0} {y0} L{x0 + w} {y0}" + (f" L{x0 + w} {y0 - 120}" if k < n - 1 else ""), t - 0.05)
            L.scrivi(testi[k], x0 + 14, y0 - 80, misura(testi[k], 72, w - 40), t, acc if k == n // 2 else GESSO)
            if v.get("segno"):
                L.segno(v["segno"], x0 + w - 60, y0 - 160, _t(v, t) + 0.6)
            x0 += w
    elif schema == "processo":
        if tit:
            L.scrivi(tit, 80, 200, misura(tit, 96, 600), da + 0.05)
            L.sottolinea(82, 315, 320, da + 0.4)
        voci = voci[:3]
        n = max(1, len(voci))
        passo = 960 // n
        for k, v in enumerate(voci):
            t = _t(v, da)
            x = 60 + k * passo
            L.scrivi(str(v["testo"]), x, 430, misura(str(v["testo"]), 84, passo - 90), t, acc if k == n // 2 and n > 1 else GESSO)
            if k:
                xa = x - 80
                L.tratto(f"M{xa} 478 C{xa + 20} 470 {xa + 40} 470 {xa + 60} 478 M{xa + 42} 460 L{xa + 62} 478 L{xa + 42} 496", t - 0.3)
            if v.get("segno"):
                L.segno(v["segno"], x, 560, t + 0.4)
    else:   # elenco
        if tit:
            L.scrivi(tit, 80, 220, misura(tit, 104, 600), da + 0.05)
            L.sottolinea(82, 345, 330, da + 0.4)
        for k, v in enumerate(voci):
            t = _t(v, da)
            y = 385 + k * 120
            L.segno(v.get("segno"), 96, y + 33, t - 0.05)
            L.scrivi(str(v["testo"]), 160 if v.get("segno") else 96, y, misura(str(v["testo"]), 84, 820), t)
    ch = e.get("chiusa")
    if ch and schema != "gancio":
        y = 640 if schema in ("elenco", "causa") and len(voci) < 3 else 760
        if schema == "elenco" and len(voci) >= 3:
            y = 385 + len(voci) * 120 + 10
        if y < 800:
            L.scrivi(str(ch["testo"]), 340, y, misura(str(ch["testo"]), 96, 600), _t(ch, a - 2), acc)
            L.sottolinea(330, y + 120, 390, _t(ch, a - 2) + 0.35, acc, 8)
    L.cancella(a)


TIPI = {"lavagna": lavagna}
