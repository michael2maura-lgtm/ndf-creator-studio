"""VSL orizzontale: la scena libera (07/12/2026). La scena si crea ogni volta dal testo della VSL, come nei reel di
«lui»: lo studio non ha più solo le 8 grafiche fisse, che restano per le cose di sempre (lampo, barra, chiusura...).
L'aspetto resta quello della VSL di sempre (Poppins, il colore del brand, il fondo scuro tinto, la persona nel
riquadro): cambia COSA si vede, che nasce ogni volta da quello che dice la persona (Michael, 07/12/2026).

In vsl.json (tempi in secondi del video tagliato, misure in px su 1920x1080, x e y sono il CENTRO del pezzo):
 {"tipo": "scena", "da": 40.2, "a": 46.0,
  "fondo": "no" | "scuro" | "chiaro" | "nero" | "brand" | "sfocato",
       no = i pezzi sopra la persona (nello spazio libero accanto a lei); scuro/chiaro = schermo pieno nel fondo del
       brand (stile 1, con la griglia leggera); nero = il colore del brand molto scuro con la sua luce in basso, senza
       griglia (stile 2; il nome è rimasto «nero», ma il fondo è del brand: scuro_brand()); brand = tutto nel colore del brand (stile 2, per la frase più forte); sfocato = la persona resta
       dietro, sfocata e più scura
  "persona": "grande" | "media" | "piccola" | "bolla",   solo a schermo pieno: la persona nel riquadro a destra,
       o nel cerchio in basso a destra (stile 2)
  "sottotitoli": true,                          false = spariscono mentre c'è la scena
  "pezzi": [...]}                               gli stessi mattoncini della scena libera dei reel (strumenti/scena_libera.py):
       testo, scheda, svg (un disegno fatto per la frase: una lancetta, una freccia, una curva), immagine (un logo,
       una schermata, una foto vera del cliente: file nella cartella del lavoro o percorso intero), barra.
       "font": "titoli" = Poppins Bold come le altre grafiche della VSL; "corsivo" = la riga piccola elegante.
       Suoni: "suono": "pop" | "click" | "whoosh" | "impatto" | "livello" | "tastiera" | "ding" | "carta" | "<file del kit>.wav"
       ("carta" = il foglio appoggiato: il suono delle scritte della VSL 2, scelto da Michael il 07/12/2026)

Tutte le scene di una VSL si disegnano in UN solo passaggio (una pagina sola, una scena dopo l'altra), poi si
tagliano: una VSL di 15 minuti con 40 scene apre il browser una volta, non 40.
"""
import copy
import json
import re
import os
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comune import FFMPEG, HYPERFRAMES, NPX, STUDIO, env_node  # noqa: E402
import scena_libera as sl  # noqa: E402
import vsl_grafica as vg  # noqa: E402

LARGO, ALTO = vg.LARGO, vg.ALTO
ZONA_VSL = (60, 50, 1860, 1030)    # tutto lo schermo, con un piccolo margine
GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"
# i suoni con il nome dello stile → i file del kit
SUONI = {"pop": "pop.wav", "click": "click.wav", "whoosh": "whoosh.wav", "impatto": "impact.wav", "colpo": "boom.wav",
         "livello": "livello.wav", "tastiera": "tastiera.wav", "ding": "notifica.wav", "soldi": "cassa.wav",
         "monete": "monete.wav", "swish": "swish.wav", "carta": "carta.wav"}
TEMPI = ("da", "a", "quando", "esce", "suono_a", "riempi", "evidenzia")
PIENI = ("scuro", "chiaro", "nero", "brand")   # i fondi a schermo pieno


def _hex(c):
    return "#%02X%02X%02X" % tuple(int(v) for v in c[:3])


class _Pagina:
    """Quello che scena_libera.py si aspetta dal motore dei reel, con i colori e il carattere della VSL."""

    def __init__(self, acc, assets, cart_lavoro):
        a = vg.rgb(acc)
        self.stile = {"colori": {"testo": "#FFFFFF", "scuro": "#0E0E12", "accento": acc, "accento_luce": _hex(vg.luce(a)),
                                 "banda": _hex(vg.mescola((10, 11, 16), a, 0.30))},
                      "font": {"titoli": {"famiglia": "Poppins VSL", "peso": 700}, "mono": {"famiglia": "Poppins VSL"}},
                      "suoni": dict(SUONI)}
        self.corpo, self.tl, self.nascondi, self.colpi = [], [], [], []
        self.assets, self.cart_video = assets, cart_lavoro

    def font_extra(self, nome):
        dest = os.path.join(self.assets, nome)
        if not os.path.exists(dest) and os.path.exists(os.path.join(STUDIO, "font", nome)):
            shutil.copy2(os.path.join(STUDIO, "font", nome), dest)

    def suono(self, nome, da, vol=0.3, *_, **__):
        self.colpi.append((da, SUONI.get(nome, nome if nome.endswith((".wav", ".mp3")) else nome + ".wav")))

    def suono_libreria(self, rel, da, vol=0.3):
        self.suono(rel, da, vol)


def scuro_brand(acc, luce=0.10):
    """Il fondo della VSL 2: il colore del brand molto scuro (stessa tinta, luce 10%, saturazione al massimo 50%), così
    le scritte bianche si leggono e il fondo resta del cliente: viola notte, marrone caldo, verde bosco, blu notte.
    Michael, 07/12/2026: «il fondo deve essere inerente al brand della persona», non quasi nero per tutti."""
    import colorsys
    r, g, b = (x / 255 for x in vg.rgb(acc))
    h, _, sat = colorsys.rgb_to_hls(r, g, b)
    return "#%02X%02X%02X" % tuple(round(x * 255) for x in colorsys.hls_to_rgb(h, luce, min(sat, 0.5)))


def _faccia_vsl(faccia):
    """La faccia della VSL (centro e altezza) nel formato dei controlli della scena libera."""
    if not faccia:
        return None
    x, y, h = faccia["x"], faccia["y"], faccia["h"]
    return {"occhi": y - h * 0.12, "mento": y + h * 0.55, "sinistra": x - h * 0.6, "destra": x + h * 0.6}


def _sposta(g, dt):
    """La scena con i tempi spostati di dt (dentro la pagina ogni scena ha il suo posto)."""
    e = copy.deepcopy(g)
    for k in TEMPI:
        if k in e:
            e[k] = round(e[k] + dt, 3)
    for p in e.get("pezzi", []):
        for k in TEMPI:
            if k in p:
                p[k] = round(p[k] + dt, 3)
        if p.get("suoni"):
            p["suoni"] = [[n, round(t + dt, 3), v] for n, t, v in p["suoni"]]
    return e


class Scena(vg.Grafica):
    """Per vsl_monta.py: durata, buco della persona, se copre i sottotitoli, i suoni. Il disegno lo fa disegna_tutte()."""

    def __init__(self, g, acc):
        self.g = g
        self.dur = g["a"] - g["da"]
        pieno = g.get("fondo", "no") in PIENI
        self.buco = vg.PERSONA.get(g.get("persona")) if pieno and g.get("persona") else None
        self.copre = pieno or g.get("sottotitoli") is False
        # il riquadro della persona c'è da subito (la scena entra con un taglio) e finisce con l'ultimo fotogramma
        # della scena (n fotogrammi interi; dopo l'ultimo ffmpeg la toglie): se finisse prima si vedrebbe il fondo nel
        # buco, dopo la persona quadrata senza cornice
        self.ritardo_buco = (0.0, max(0.0, self.dur - (round(self.dur * vg.FPS) - 1) / vg.FPS - 0.001))

    def suoni(self, g):
        r = _Pagina("#E86530", tempfile.gettempdir(), None)
        for p in g.get("pezzi", []):
            for nome, quando, _ in p.get("suoni") or ([[p["suono"], p.get("suono_a", p.get("quando", g["da"])), 0.3]]
                                                      if p.get("suono") else []):
                r.suono(nome, quando)
        return r.colpi


def _buco_html(e, acc):
    """Il riquadro della persona nella scena a schermo pieno: un buco nel fondo, con la cornice nel colore del brand."""
    x, y, w, h = vg.PERSONA[e["persona"]]
    R = vg.raggio_di((x, y, w, h))
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{LARGO}' height='{ALTO}'><path fill-rule='evenodd' fill='white' "
           f"d='M0 0H{LARGO}V{ALTO}H0Z M{x + R} {y}H{x + w - R}A{R} {R} 0 0 1 {x + w} {y + R}V{y + h - R}A{R} {R} 0 0 1 "
           f"{x + w - R} {y + h}H{x + R}A{R} {R} 0 0 1 {x} {y + h - R}V{y + R}A{R} {R} 0 0 1 {x + R} {y}Z'/></svg>")
    maschera = "url(\"data:image/svg+xml," + svg.replace("<", "%3C").replace(">", "%3E").replace("#", "%23") + "\")"
    cornice = (f'<i style="position:absolute;left:{x - 5}px;top:{y - 5}px;width:{w + 10}px;height:{h + 10}px;'
               f'border-radius:{R + 5}px;box-sizing:border-box;border:5px solid {acc};'
               f'box-shadow:8px 16px 36px rgba(0,0,0,.55)"></i>')
    return maschera, cornice


def disegna_tutte(lavori, acc, cart_lavoro, faccia, fps, fps_testo):
    """lavori = [(scena, file .mov da creare)]. Una pagina sola, una scena dopo l'altra, un render solo; poi ogni scena
    si taglia nel suo file trasparente (qtrle, come le altre grafiche della VSL)."""
    if not lavori:
        return
    base = tempfile.mkdtemp(prefix="vsl-scene-", dir=cart_lavoro)
    assets = os.path.join(base, "assets")
    os.makedirs(assets)
    shutil.copy2(os.path.join(STUDIO, "font", "Poppins-Bold.ttf"), assets)
    shutil.copy2(os.path.join(STUDIO, "font", "Poppins-SemiBold.ttf"), assets)
    r = _Pagina(acc, assets, cart_lavoro)
    f = _faccia_vsl(faccia)
    vecchia_zona, sl.ZONA = sl.ZONA, ZONA_VSL
    posti, t0 = [], 0.0
    try:
        for g, dest in lavori:
            n = round((g["a"] - g["da"]) * fps)
            e = _sposta(g, t0 - g["da"])
            fondo = e.get("fondo", "no")
            if fondo in ("nero", "brand"):   # si disegna come lo scuro, poi si cambia il fondo
                e["fondo"] = "scuro"
            pezzi = len(r.corpo)
            print(f"Scena {g['da']:.1f}-{g['a']:.1f} s:")
            sl.libera(r, e, f if fondo == "no" else None)
            if len(r.corpo) > pezzi and fondo in ("nero", "brand"):
                a = vg.rgb(acc)
                bg = (f"radial-gradient(ellipse 55% 65% at 12% 100%,rgba({a[0]},{a[1]},{a[2]},.26),transparent 70%),{scuro_brand(acc)}"
                      if fondo == "nero" else acc)
                corpo = re.sub(r"background:radial-gradient\([^)]*\)", "background:" + bg, r.corpo[-1], count=1)
                if fondo == "nero":   # le schede scure nella stessa tinta, un po' più chiare del fondo
                    corpo = corpo.replace(f"background:{r.stile['colori']['scuro']};box-shadow",
                                          f"background:{scuro_brand(acc, 0.15)};border:1px solid rgba(255,255,255,.07);box-shadow")
                r.corpo[-1] = f"<style>#sl{pezzi}:before{{display:none}}</style>" + corpo
            if len(r.corpo) > pezzi and e.get("persona") and fondo in PIENI:
                maschera, cornice = _buco_html(e, acc)
                # la maschera in un foglio di stile (dentro style="..." le virgolette del disegno romperebbero la pagina)
                r.corpo[-1] = (f'<style>#sl{pezzi}{{-webkit-mask-image:{maschera};mask-image:{maschera}}}</style>'
                               + r.corpo[-1][:-len("</div>")] + cornice + "</div>")   # la cornice resta fuori dal buco
            posti.append((t0, n, dest))
            t0 += (n + 1) / fps   # un fotogramma vuoto tra una scena e l'altra
    finally:
        sl.ZONA = vecchia_zona
    D = t0
    pagina = f"""<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:'Poppins VSL';src:url('assets/Poppins-SemiBold.ttf');font-weight:100 650}}
@font-face{{font-family:'Poppins VSL';src:url('assets/Poppins-Bold.ttf');font-weight:651 900}}
html,body{{margin:0;background:transparent}}
#root{{position:relative;width:{LARGO}px;height:{ALTO}px;overflow:hidden;background:transparent}}
.sl[style*="z-index:29"]:before{{content:"";position:absolute;inset:0;pointer-events:none;
 background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);
 background-size:80px 80px}}
{sl.CSS}
</style>
<script src="{GSAP}"></script>
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D:.3f}" data-width="{LARGO}" data-height="{ALTO}">
{chr(10).join(r.corpo)}
</div>
<script>
const tl = gsap.timeline({{paused: true}});
{sl.JS}
{chr(10).join(r.tl)}
tl.set({{}}, {{}}, {D:.3f});
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body></html>
"""
    with open(os.path.join(base, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(pagina)
    with open(os.path.join(base, "hyperframes.json"), "w", encoding="utf-8") as fh:
        json.dump({"paths": {"assets": "assets"}}, fh)
    tutte = os.path.join(base, "scene.mov")
    print(f"Disegno {len(lavori)} scene ({D:.0f} s in tutto)...")
    p = subprocess.run([NPX, "--yes", HYPERFRAMES, "render", base, "-o", tutte, "--format", "mov", "-f", fps_testo,
                        "--quiet"], env=env_node(), capture_output=True, text=True)
    if p.returncode != 0 or not os.path.exists(tutte):
        sys.exit("Errore nel disegnare le scene:\n" + (p.stderr or p.stdout)[-3000:])
    for inizio, n, dest in posti:
        q = subprocess.run([FFMPEG, "-v", "error", "-y", "-i", tutte, "-vf", f"trim=start_frame={round(inizio * fps)}:"
                            f"end_frame={round(inizio * fps) + n},setpts=PTS-STARTPTS", "-c:v", "qtrle", "-pix_fmt", "argb",
                            "-r", fps_testo, dest], capture_output=True, text=True)
        if q.returncode != 0:
            sys.exit(f"Errore nel tagliare la scena {dest}:\n{q.stderr[-2000:]}")
    shutil.rmtree(base, ignore_errors=True)
