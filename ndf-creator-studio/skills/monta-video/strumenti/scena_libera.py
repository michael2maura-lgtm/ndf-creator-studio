"""Scena libera del motore grafica (05/12/2026): la scena si crea sul momento dal testo del cliente.

Non è una scena pronta. Lo stile dà solo la FORMA: colori, font, come le cose entrano ed escono.
Claude decide ogni volta COSA si vede, leggendo quello che dice la persona, e lo compone con i mattoncini qui sotto.
Così due clienti con lo stesso stile hanno video della stessa famiglia, ma con scene diverse (Michael, 02/12 e 05/12/2026).

Nel piano (tempi del video TAGLIATO, misure in px su 1080x1920, x e y sono il CENTRO del pezzo):
 {"tipo": "libera", "da": 12.0, "a": 16.4,
  "fondo": "no" | "scuro" | "chiaro" | "sfocato",
       no = i pezzi sopra la persona; scuro/chiaro = inserto a tutto schermo (entra e esce con un taglio netto);
       sfocato = la persona resta dietro, sfocata e più scura
  "sottotitoli": true,            false = spariscono mentre c'è la scena (quando un pezzo scrive già le parole dette)
  "pezzi": [
    {"cosa": "testo", "testo": "80%", "x": 540, "y": 640, "misura": 220, "font": "titoli" | "corsivo" | "testo" | "mono" | "File.ttf" (con "peso", "corsivo"),
     "colore": "chiaro" | "scuro" | "accento" | "#RRGGBB", "fondo": null | "accento" | "vetro" | "carta" | "scuro" | "pillola" | "#RRGGBB",
     "maiuscolo": false, "ruota": -3, "largo": 900, "quando": 12.2, "esce": 16.0, "entra": "sale",
     "conta": {"da": 0, "a": 80, "prima": "", "dopo": "%"}},           il numero che sale fino al valore detto
    {"cosa": "scheda", "x", "y", "w", "h", "stile": "vetro" | "carta" | "accento" | "scuro", "ruota", "quando", "entra",
     "testo": "facoltativo", "sotto": "riga piccola facoltativa", "misura": 60},
    {"cosa": "svg", "svg": "<path d='M20 40 C 200 10, 420 10, 600 35'/>", "x", "y", "w": 620, "h": 70, "quando",
     "entra": "disegna", "colore": "accento", "spessore": 6, "pieno": false},  un disegno fatto apposta per la frase
       (le coordinate del disegno sono in px dentro il suo riquadro w x h; con "viewbox" se ne sceglie un altro)
    {"cosa": "immagine", "file": "logo.png", "x", "y", "w", "h", "forma": "arrotondata" | "tonda" | "piena", "quando", "entra"},
       file: percorso intero, o nome di un file nella cartella del video (un logo vero, una schermata vera, una foto del cliente)
    {"cosa": "barra", "x", "y", "w", "h": 28, "valore": 0.8, "quando", "riempi": 12.8}
  ]}
Ogni pezzo può avere anche "suono": un suono dello stile ("pop", "impatto", "click", "ding", "livello", "tastiera") o
della libreria ("ndf-effetti/...", "kit/..."), "vol" (di serie 0.3) e "suono_a" (il secondo in cui parte: la fine della
parola detta, di serie quando entra il pezzo). Più suoni: "suoni": [[nome, secondo, vol], ...]. Nessun suono se non lo scrivi.

Entrate ("entra"): "taglio", "sale", "pop", "scala", "da_sinistra", "da_destra", "scrivi" (testo lettera per lettera),
"disegna" (svg tracciato), "sfuma" (da sfocato a nitido, come nella VSL di Michael). Di serie "sale".
Solo per i testi (VSL stile 2, 07/12/2026), tutti facoltativi:
 "ricco": true   dentro il testo: *parola* nel colore del brand, _parola_ in corsivo elegante del brand,
                 ==parola== con l'evidenziatore del brand sotto (si stende dopo l'entrata), ~~parola~~ grigia e barrata
 "allinea": "sinistra"   il testo allineato a sinistra: x è il bordo SINISTRO (y resta il centro)
 "bagliore": true        una luce calda del brand dietro al testo (per i numeri grandi) Un pezzo che resta più di 1,5 s respira piano (non sta mai fermo).
Il programma avvisa se un pezzo esce dalla zona sicura di Instagram o copre la faccia: si sposta e si rifà.
"""
import html
import json
import os
import re
import shutil

E = html.escape
ZONA = (40, 220, 1040, 1520)      # sinistra, alto, destra, basso: dove Instagram non copre niente
COLORE_SPENTO = "rgba(255,255,255,.14)"


def _colore(r, nome, di_serie="chiaro"):
    c = r.stile["colori"]
    nome = nome or di_serie
    if nome.startswith("#"):
        return nome
    return {"chiaro": c.get("testo", "#F9F7F4"), "scuro": c.get("scuro", "#140E0A"),
            "accento": c["accento"], "luce": c.get("accento_luce", c["accento"])}.get(nome, c.get("testo", "#F9F7F4"))


def _font(r, nome, peso=None, corsivo=False):
    """Uno dei 4 font dello stile, oppure un file della cartella font dello studio (es. "BodoniModa.ttf"),
    per avere il carattere che la referenza usa davvero. "peso" e "corsivo" valgono per i file."""
    if isinstance(nome, str) and nome.lower().endswith((".ttf", ".otf")):
        r.font_extra(nome)
        fam = "SL-" + os.path.splitext(nome)[0]
        if fam not in r.__dict__.setdefault("libera_font", set()):
            r.libera_font.add(fam)
            r.corpo.append(f"<style>@font-face{{font-family:'{fam}';src:url('assets/{nome}');font-weight:100 900}}</style>")
        stile = ";font-style:italic" if corsivo and "Italic" not in nome else ""
        return f"font-family:'{fam}';font-weight:{peso or 700}{stile}"
    ft, fm = r.stile["font"]["titoli"], r.stile["font"]["mono"]
    if nome == "corsivo":
        r.font_extra("InstrumentSerif-Italic.ttf")
        return "font-family:'Instrument Serif';font-style:italic;font-weight:400"
    if nome == "mono":
        return f"font-family:'{fm['famiglia']}';font-weight:700"
    if nome == "testo":
        r.font_extra("InterTight.ttf")
        return "font-family:'Inter Tight';font-weight:700"
    return f"font-family:'{ft['famiglia']}';font-weight:{ft.get('peso', 900)};font-stretch:{ft.get('larghezza', 100)}%"


def _fondo_box(r, stile):
    acc = r.stile["colori"]["accento"]
    if isinstance(stile, str) and stile.startswith(("#", "rgb")):   # un colore preciso, misurato sulla referenza
        return (f"background:{stile};border:1.5px solid rgba(255,255,255,.22);"
                "backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);box-shadow:0 14px 36px rgba(0,0,0,.28)")
    return {"vetro": "background:rgba(18,18,20,.55);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);"
                     "border:2px solid rgba(255,255,255,.16);box-shadow:0 18px 50px rgba(0,0,0,.35)",
            "carta": "background:#F6F2EA;box-shadow:0 18px 44px rgba(0,0,0,.22)",
            "pillola": "background:rgba(12,12,12,.92);box-shadow:0 12px 30px rgba(0,0,0,.3)",   # la pillola nera con la parola chiave
            "accento": f"background:{acc};box-shadow:0 16px 40px rgba(0,0,0,.3)",
            "scuro": f"background:{r.stile['colori'].get('scuro', '#140E0A')};box-shadow:0 16px 40px rgba(0,0,0,.35)"}.get(stile or "", "")


SEGNI = re.compile(r"(\*[^*\n]+\*|_[^_\n]+_|==[^=\n]+==|~~[^~\n]+~~)")


def _pulito(p):
    """Il testo senza i segni del testo ricco (per misurarlo)."""
    t = str(p.get("testo", ""))
    return SEGNI.sub(lambda m: m.group(0).strip("*_=~"), t) if p.get("ricco") else t


def _ricco(r, testo):
    """*brand* _corsivo_ ==evidenziato== ~~barrato~~ → html."""
    acc = r.stile["colori"]["accento"]
    out = []
    for pezzo in SEGNI.split(testo):
        if not pezzo:
            continue
        if pezzo.startswith("*") and pezzo.endswith("*") and len(pezzo) > 2:
            out.append(f'<span style="color:{acc}">{E(pezzo[1:-1])}</span>')
        elif pezzo.startswith("_") and pezzo.endswith("_") and len(pezzo) > 2:
            out.append(f'<span style="font-family:\'Instrument Serif\';font-style:italic;font-weight:400;font-size:1.12em;'
                       f'letter-spacing:-.01em;color:{acc}">{E(pezzo[1:-1])}</span>')
        elif pezzo.startswith("==") and pezzo.endswith("==") and len(pezzo) > 4:
            out.append(f'<span class="sl-ev" style="background-image:linear-gradient({acc},{acc});background-repeat:no-repeat;'
                       f'background-position:0 88%;background-size:0% 34%;padding:0 .06em">{E(pezzo[2:-2])}</span>')
        elif pezzo.startswith("~~") and pezzo.endswith("~~") and len(pezzo) > 4:
            out.append(f'<span style="opacity:.5;text-decoration:line-through;text-decoration-thickness:.08em">{E(pezzo[2:-2])}</span>')
        else:
            out.append(E(pezzo))
    return "".join(out)


def _misure(p):
    """Larghezza e altezza del pezzo (stimate per i testi), per i controlli di zona e faccia."""
    if p.get("w") and p.get("h"):
        return p["w"], p["h"]
    if p["cosa"] == "testo":
        m = p.get("misura", 90)
        righe = _pulito(p).split("\n")
        lungo = max(len(x) for x in righe) if righe else 1
        w = min(p.get("largo", 960), lungo * m * {"corsivo": 0.42, "testo": 0.52, "mono": 0.6}.get(p.get("font"), 0.72) + (60 if p.get("fondo") else 0))
        return w, m * 1.12 * len(righe) + (40 if p.get("fondo") else 0)
    return p.get("w", 400), p.get("h", 200)


def _controlla(i, p, faccia, sopra_persona):
    w, h = _misure(p)
    cx = p["x"] + w / 2 if p.get("allinea") == "sinistra" else p["x"]
    x0, y0, x1, y1 = cx - w / 2, p["y"] - h / 2, cx + w / 2, p["y"] + h / 2
    s, a, d, b = ZONA
    if x0 < s or x1 > d or y0 < a or y1 > b:
        print(f'NOTA ZONA: pezzo {i} ({p["cosa"]}) esce dalla zona sicura ({x0:.0f},{y0:.0f})-({x1:.0f},{y1:.0f}): spostalo dentro')
    if sopra_persona and faccia:
        fy0 = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 1.1
        fx0, fx1, fy1 = faccia.get("sinistra", 300), faccia.get("destra", 780), faccia["mento"]
        if x0 < fx1 and x1 > fx0 and y0 < fy1 and y1 > fy0:
            print(f'NOTA FACCIA: pezzo {i} ({p["cosa"]}) copre la faccia: mettilo nello spazio libero (sopra la testa, '
                  f'sul petto o di lato)')


def _in(pid, p, rot, inner):
    """Il pezzo dentro un contenitore che lo mette al suo posto (centro in x, y, inclinato): le animazioni muovono
    solo il pezzo dentro, così non cancellano la posizione."""
    tx = "0" if p.get("allinea") == "sinistra" else "-50%"
    return (f'<div class="sl-w" style="left:{p["x"]}px;top:{p["y"]}px;transform:translate({tx},-50%) {rot}">'
            + inner.replace("__ID__", pid) + '</div>')


def _entra(r, sel, modo, t, testo_len=0):
    if modo == "taglio":
        r.tl.append(f'tl.set("{sel}",{{opacity:1}},{t:.3f});')
    elif modo == "pop":
        r.tl.append(f'tl.fromTo("{sel}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.32,ease:"back.out(2.2)",immediateRender:false}},{t:.3f});')
    elif modo == "scala":
        r.tl.append(f'tl.fromTo("{sel}",{{opacity:0,scale:1.18}},{{opacity:1,scale:1,duration:.24,ease:"power3.out",immediateRender:false}},{t:.3f});')
    elif modo == "sfuma":
        r.tl.append(f'tl.fromTo("{sel}",{{opacity:0,filter:"blur(16px)",y:10}},{{opacity:1,filter:"blur(0px)",y:0,duration:.42,ease:"power2.out",immediateRender:false}},{t:.3f});')
    elif modo in ("da_sinistra", "da_destra"):
        dx = -140 if modo == "da_sinistra" else 140
        r.tl.append(f'tl.fromTo("{sel}",{{opacity:0,x:{dx}}},{{opacity:1,x:0,duration:.38,ease:"power3.out",immediateRender:false}},{t:.3f});')
    else:   # "sale" e tutto il resto
        r.tl.append(f'tl.fromTo("{sel}",{{opacity:0,y:46}},{{opacity:1,y:0,duration:.34,ease:"power3.out",immediateRender:false}},{t:.3f});')


def _respira(r, sel, da, a):
    if a - da > 1.5:
        r.tl.append(f'tl.fromTo("{sel}",{{scale:1}},{{scale:1.035,duration:{a - da - 0.4:.3f},ease:"sine.inOut",immediateRender:false}},{da + 0.4:.3f});')


def _file(r, nome, cart):
    """Un'immagine per la scena: percorso intero o file nella cartella del video. Si copia in assets."""
    for p in (nome, os.path.join(cart or "", nome)):
        if p and os.path.isfile(p):
            dest = os.path.join(r.assets, "sl-" + re.sub(r"[^\w.-]", "_", os.path.basename(p)))
            if not os.path.exists(dest):
                shutil.copy2(p, dest)
            return "assets/" + os.path.basename(dest)
    print(f'NOTA: immagine "{nome}" non trovata, la salto')
    return None


def libera(r, e, faccia):
    da, a = e["da"], e["a"]
    fondo = e.get("fondo", "no")
    n = len(r.corpo)
    sid = f"sl{n}"
    r.usa_libera = True
    sopra_persona = fondo == "no"   # sullo sfocato la persona è solo uno sfondo
    out = []
    for i, p in enumerate(e.get("pezzi", [])):
        pid = f"{sid}p{i}"
        t = p.get("quando", da)
        fine = min(p.get("esce", a), a)
        cosa = p.get("cosa", "testo")
        _controlla(i, p, faccia, sopra_persona)
        rot = f"rotate({p['ruota']}deg)" if p.get("ruota") else ""
        if cosa == "testo":
            w, _ = _misure(p)
            box = _fondo_box(r, p.get("fondo"))
            pad = "padding:10px 30px 16px;border-radius:22px;" if box else ""
            col = _colore(r, p.get("colore"), "scuro" if (fondo == "chiaro" and not p.get("fondo")) or p.get("fondo") == "carta" else "chiaro")
            testo = str(p.get("testo", ""))
            if p.get("maiuscolo"):
                testo = testo.upper()
            ombra = "text-shadow:0 4px 22px rgba(0,0,0,.45);" if fondo in ("no", "sfocato") and not box else ""
            dentro = _ricco(r, testo) if p.get("ricco") else E(testo)
            righe = _pulito(dict(p, testo=testo)).split("\n")
            if p.get("bagliore"):
                ombra = f"text-shadow:0 0 40px {r.stile['colori']['accento']}88,0 0 110px {r.stile['colori']['accento']}55;"
            allinea = "left" if p.get("allinea") == "sinistra" else "center"
            fattore = p.get("fattore") or {"corsivo": 0.44, "testo": 0.56, "mono": 0.62}.get(p.get("font"), 0.78 if not str(p.get("font", "")).endswith(".ttf") else 0.6)
            p["misura"] = min(p.get("misura", 90), int((p.get("largo", 960) - (60 if box else 0)) / max(1, max(len(x) for x in righe) * fattore)))
            if p.get("conta"):
                c = p["conta"]
                dentro = E(f'{c.get("prima", "")}{c.get("da", 0)}{c.get("dopo", "")}')
            out.append(_in(pid, p, rot, f'<div class="sl-p sl-fit" id="__ID__" style="'
                       f'{_font(r, p.get("font", "titoli"), p.get("peso"), p.get("corsivo"))};font-size:{p.get("misura", 90)}px;'
                       f'line-height:{p.get("interlinea", 1.05)};color:{col};{ombra}{box};{pad}text-align:{allinea};white-space:pre" data-largo="{p.get("largo", 960)}">'
                       f'<span id="{pid}t">{dentro}</span></div>'))
            if p.get("entra") == "scrivi":
                r.tl.append(f'tl.set("#{pid}",{{opacity:1}},{t:.3f});'
                            f'(()=>{{const el=document.querySelector("#{pid}t"),s={json.dumps(testo)},o={{v:0}};el.textContent="";'
                            f'tl.to(o,{{v:s.length,duration:{max(0.25, len(testo) * 0.04):.2f},ease:"none",onUpdate:()=>{{el.textContent=s.slice(0,Math.round(o.v));}}}},{t:.3f});}})();')
            else:
                _entra(r, f"#{pid}", p.get("entra", "sale"), t)
            if p.get("ricco") and "==" in testo:   # l'evidenziatore si stende da sinistra dopo l'entrata
                r.tl.append(f'tl.to("#{pid} .sl-ev",{{backgroundSize:"100% 34%",duration:.45,ease:"power2.out",stagger:.12}},{p.get("evidenzia", t + 0.35):.3f});')
            if p.get("conta"):
                c = p["conta"]
                dec = 1 if isinstance(c.get("a"), float) and not float(c["a"]).is_integer() else 0
                r.tl.append(f'(()=>{{const el=document.querySelector("#{pid}t"),o={{v:{c.get("da", 0)}}};'
                            f'tl.to(o,{{v:{c["a"]},duration:{c.get("durata", 0.9)},ease:"power2.out",onUpdate:()=>{{'
                            f'el.textContent={json.dumps(c.get("prima", ""))}+o.v.toFixed({dec}).replace(".",",").replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,".")+{json.dumps(c.get("dopo", ""))};}}}},{t + 0.1:.3f});}})();')
        elif cosa == "scheda":
            w, h = p.get("w", 600), p.get("h", 260)
            col = _colore(r, p.get("colore"), "scuro" if p.get("stile") == "carta" else "chiaro")
            testo = (f'<div style="{_font(r, p.get("font", "titoli"), p.get("peso"), p.get("corsivo"))};font-size:{p.get("misura", 60)}px;line-height:1.05;color:{col}">'
                     f'{E(str(p["testo"]))}</div>') if p.get("testo") else ""
            sotto = (f'<div style="{_font(r, "testo")};font-size:{max(26, p.get("misura", 60) * 0.45):.0f}px;margin-top:12px;'
                     f'color:{col};opacity:.75">{E(str(p["sotto"]))}</div>') if p.get("sotto") else ""
            out.append(_in(pid, p, rot, f'<div class="sl-p" id="__ID__" style="width:{w}px;height:{h}px;'
                       f'border-radius:{p.get("raggio", 30)}px;{_fondo_box(r, p.get("stile", "vetro"))};'
                       f'display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-sizing:border-box;padding:24px">'
                       f'{testo}{sotto}</div>'))
            _entra(r, f"#{pid}", p.get("entra", "sale"), t)
        elif cosa == "svg":
            w, h = p.get("w", 300), p.get("h", 300)
            col = _colore(r, p.get("colore"), "accento")
            disegna = p.get("entra") == "disegna"
            corpo = str(p.get("svg", ""))
            if disegna:   # ogni tratto si disegna da 0 a 1 (pathLength="1")
                corpo = re.sub(r"<(path|line|polyline|polygon|circle|rect|ellipse)\b", r'<\1 pathLength="1"', corpo)
            stile_svg = (f"fill:{col if p.get('pieno') else 'none'};stroke:{col};stroke-width:{p.get('spessore', 6)};"
                         f"stroke-linecap:round;stroke-linejoin:round" + (";stroke-dasharray:1;stroke-dashoffset:1" if disegna else ""))
            out.append(_in(pid, p, rot, f'<svg class="sl-p" id="__ID__" viewBox="{p.get("viewbox", f"0 0 {w} {h}")}" preserveAspectRatio="{"none" if p.get("stira") else "xMidYMid meet"}" style="'
                       f'width:{w}px;height:{h}px;overflow:visible;display:block">'
                       f'<g style="{stile_svg}">{corpo}</g></svg>'))
            if disegna:
                r.tl.append(f'tl.set("#{pid}",{{opacity:1}},{t:.3f});'
                            f'tl.to("#{pid} [pathLength]",{{strokeDashoffset:0,duration:{p.get("durata", 0.6)},ease:"power2.inOut",stagger:.08}},{t:.3f});')
            else:
                _entra(r, f"#{pid}", p.get("entra", "pop"), t)
        elif cosa == "immagine":
            src = _file(r, p.get("file", ""), getattr(r, "cart_video", None))
            if not src:
                continue
            w, h = p.get("w", 420), p.get("h", 420)
            forma = {"tonda": "border-radius:50%", "piena": "border-radius:0"}.get(p.get("forma"), "border-radius:28px")
            out.append(_in(pid, p, rot, f'<img class="sl-p" id="__ID__" src="{src}" style="width:{w}px;height:{h}px;display:block;'
                       f'object-fit:{p.get("adatta", "cover")};{forma};box-shadow:0 20px 50px rgba(0,0,0,.4)">'))
            _entra(r, f"#{pid}", p.get("entra", "pop"), t)
        elif cosa == "barra":
            w, h = p.get("w", 760), p.get("h", 28)
            out.append(_in(pid, p, rot, f'<div class="sl-p" id="__ID__" style="width:{w}px;height:{h}px;'
                       f'border-radius:{h / 2:.0f}px;background:{COLORE_SPENTO if fondo != "chiaro" else "rgba(0,0,0,.1)"};overflow:hidden">'
                       f'<i id="{pid}b" style="display:block;height:100%;width:100%;background:{_colore(r, p.get("colore"), "accento")};'
                       f'transform:scaleX(0);transform-origin:0 50%;border-radius:inherit"></i></div>'))
            _entra(r, f"#{pid}", p.get("entra", "sale"), t)
            r.tl.append(f'tl.to("#{pid}b",{{scaleX:{max(0, min(1, p.get("valore", 1))):.3f},duration:{p.get("durata", 0.9)},ease:"power2.out"}},{p.get("riempi", t + 0.25):.3f});')
        else:
            print(f'NOTA: pezzo "{cosa}" sconosciuto, lo salto')
            continue
        if cosa in ("testo", "scheda", "immagine") and p.get("entra") != "scrivi":
            _respira(r, f"#{pid}", t, fine)
        if fine < a - 0.05:
            r.tl.append(f'tl.to("#{pid}",{{opacity:0,duration:.12}},{fine - 0.12:.3f});')
        suoni = p.get("suoni") or ([[p["suono"], p.get("suono_a", t), p.get("vol", 0.3)]] if p.get("suono") else [])
        for nome, quando, vol in suoni:   # il suono parte a fine parola ("suono_a"), non sull'inizio
            if nome in r.stile.get("suoni", {}):
                r.suono(nome, quando, vol)
            else:
                r.suono_libreria(nome, quando, vol)
    if fondo in ("scuro", "chiaro"):
        c = r.stile["colori"]
        bg = (f"radial-gradient(ellipse 90% 70% at 50% 40%,{c.get('banda', '#2A2622')} 0%,{c.get('scuro', '#140E0A')} 78%)"
              if fondo == "scuro" else "linear-gradient(#F7F4EE,#EEE9E1)")
        r.corpo.append(f'<div class="sl" id="{sid}" style="z-index:29;background:{bg}">{"".join(out)}</div>')
        r.tl.append(f'tl.set("#{sid}",{{opacity:1}},{da:.3f});tl.set("#{sid}",{{opacity:0}},{a:.3f});')
        if fondo == "chiaro" and e.get("sottotitoli", True):   # sul chiaro i sottotitoli diventano scuri, poi tornano bianchi
            r.tl.append(f'tl.set(".st",{{color:"{c.get("scuro", "#141414")}",textShadow:"none"}},{da:.3f});'
                        f'tl.set(".st",{{color:"#FFFFFF",textShadow:"0 3px 14px rgba(0,0,0,.6)"}},{a:.3f});')
    else:
        sfoca = '<div class="sl-sfoca"></div>' if fondo == "sfocato" else ""
        r.corpo.append(f'<div class="sl" id="{sid}" style="z-index:28">{sfoca}{"".join(out)}</div>')
        r.tl.append(f'tl.set("#{sid}",{{opacity:1}},{da:.3f});tl.to("#{sid}",{{opacity:0,duration:.12}},{a - 0.12:.3f});')
    if e.get("sottotitoli") is False:
        r.nascondi.append((da, a))


CSS = """@font-face{font-family:'Instrument Serif';src:url('assets/InstrumentSerif-Italic.ttf');font-style:italic}
@font-face{font-family:'Inter Tight';src:url('assets/InterTight.ttf');font-weight:100 900}
.sl{position:absolute;inset:0;opacity:0;overflow:hidden;pointer-events:none}
.sl-w{position:absolute}
.sl-sfoca{position:absolute;inset:0;backdrop-filter:blur(18px) brightness(.5);-webkit-backdrop-filter:blur(18px) brightness(.5)}
.sl-p{position:relative;opacity:0;will-change:transform,opacity}
"""

JS = """const slFit = () => document.querySelectorAll('.sl-fit').forEach(el => {
  const max = +el.dataset.largo || 960; let fs = parseFloat(getComputedStyle(el).fontSize);
  while (el.scrollWidth > max && fs > 20) { fs *= 0.95; el.style.fontSize = fs + 'px'; }
});
slFit(); document.fonts.ready.then(slFit);"""

TIPI = {"libera": libera}
