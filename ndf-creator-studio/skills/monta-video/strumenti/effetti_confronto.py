"""Il format Confronto (Michael, 2026-11-30): lo schermo diviso in due metà verticali per tutto il video, una linea in
mezzo, i nomi dei lati in alto con il "VS" sulla linea, la persona scontornata al centro a cavallo della linea e i
sottotitoli sopra la testa. Le righe mettono ogni frase nella sua metà, con la ✓ o la ✗ che si disegna; quando un lato
vince una riga (✓ contro ✗) la sua metà si allarga e l'altra si spegne. Al massimo 4 righe.

Il metodo viene dal Confronto di Editing AI (letto nel suo codice, mai copiato); colori, grafica e codice sono nostri.
Colori: il lato che vince prende il colore del brand; l'altro è il blu #197797, o la tinta opposta del brand se il
brand è già un blu o un verde-azzurro (piano privato stili-e-format, 2026-11-30).

Nel piano (elementi, oltre a quelli di sempre):
  {"tipo": "confronto", "da": 0.05, "colonne": ["PRIMA", "CON CLAUDE"]}     i nomi dei lati (il gancio: dal secondo 0)
  {"tipo": "riga", "voce": "TEMPO", "sx": {"testo": "Un sacco di tempo", "segno": "no", "t": 7.0},
                                    "dx": {"testo": "10 minuti", "segno": "si", "t": 38.68}}
  sx = lato sinistro (il primo delle colonne), dx = lato destro; uno dei due può mancare; "t" = il secondo in cui la
  persona lo dice (la cella entra lì); "segno": "si" (✓), "no" (✗) o niente. Il testo è quello detto nel video.
"""
import colorsys
import html
import os
import shutil

import comune

BLU = "#197797"
VERDE, ROSSO = "#2FBF71", "#E5484D"
TESTA_Y = 950          # dove cade la cima della testa scontornata
SCALA = 0.85           # la persona un po' più piccola: sopra c'è posto per nomi e righe
Y0, PASSO = 330, 116   # le righe
NOMI_Y = 236
LARGO = 640            # la metà che vince


def _rgb(c):
    return [int(c.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]


def _hex(v):
    return "#" + "".join(f"{max(0, min(255, round(x))):02X}" for x in v)


def mescola(a, b, q):
    """a verso b di q (0 = a, 1 = b)"""
    return _hex([x + (y - x) * q for x, y in zip(_rgb(a), _rgb(b))])


def altro_colore(brand):
    """Il colore del lato che non vince: il blu NDF, o la tinta opposta del brand se il brand è già vicino al blu."""
    h1 = colorsys.rgb_to_hls(*[x / 255 for x in _rgb(brand)])[0] * 360
    h2 = colorsys.rgb_to_hls(*[x / 255 for x in _rgb(BLU)])[0] * 360
    if min(abs(h1 - h2), 360 - abs(h1 - h2)) >= 40:
        return BLU
    h, l, s = colorsys.rgb_to_hls(*[x / 255 for x in _rgb(brand)])
    return _hex([x * 255 for x in colorsys.hls_to_rgb((h + 0.5) % 1, min(max(l, 0.35), 0.5), max(s, 0.6))])


def fondo(c):
    """una metà: il colore pieno in alto, scuro in basso (lì c'è la persona)"""
    return f"linear-gradient(180deg,{c} 0%,{mescola(c, '#000000', .45)} 45%,{mescola(c, '#000000', .85)} 100%)"


def vincitore(piano):
    """Il lato con più ✓ (di serie il destro: di solito "dopo" o "con")."""
    si = {"sx": 0, "dx": 0}
    for e in piano.get("elementi", []):
        if e.get("tipo") == "riga":
            for lato in si:
                if (e.get(lato) or {}).get("segno") == "si":
                    si[lato] += 1
    return "sx" if si["sx"] > si["dx"] else "dx"


def prepara(r, cart, piano, stile, faccia, D):
    """Il fondo del format (per tutto il video): le due metà, la linea, la persona scontornata. Ritorna y dei
    sottotitoli (sopra la testa)."""
    import ritaglio as rit
    for e in piano.get("elementi", []):   # le righe in ordine di quando la persona le dice
        if e.get("tipo") == "riga" and "da" not in e:
            tt = [float(c["t"]) for c in (e.get("sx"), e.get("dx")) if c and "t" in c]
            e["da"] = (min(tt) - 0.12) if tt else 0.0
    brand = stile["colori"]["accento"]
    vince = vincitore(piano)
    c_v, c_p = brand, altro_colore(brand)
    col = {"sx": c_v if vince == "sx" else c_p, "dx": c_v if vince == "dx" else c_p}
    r.cf = {"vince": None, "righe": 0, "celle": {"sx": [], "dx": []}, "col": col}
    # quando un lato vince una riga (✓ contro ✗) la sua metà si allarga: in ordine di tempo, non di riga
    vittorie = []
    for e in piano.get("elementi", []):
        if e.get("tipo") != "riga":
            continue
        sg = {l: (e.get(l) or {}).get("segno") for l in ("sx", "dx")}
        v = "sx" if sg["sx"] == "si" and sg["dx"] != "si" else "dx" if sg["dx"] == "si" and sg["sx"] != "si" else None
        tt = [float(c["t"]) for c in (e.get("sx"), e.get("dx")) if c and "t" in c]
        if v and tt:
            vittorie.append((max(tt) + 0.35, v))
    r.cf_vittorie = sorted(vittorie)
    sec = (D * 30 * rit.SEC_FOT) / 60
    print(f"CONFRONTO: scontorno tutto il video ({D:.0f} s): circa {max(1, round(sec))} minuti su un Mac M1 "
          f"(dillo al cliente prima, se non l'hai già fatto)", flush=True)
    p = rit.ritaglia(os.path.dirname(r.reel), 0, D, "confronto-persona")
    dest = os.path.join(r.assets, "persona.webm")
    if os.path.exists(dest):
        os.remove(dest)
    shutil.copy2(p, dest)
    cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
    w, h = round(1080 * SCALA), round(1920 * SCALA)
    top = max(round(TESTA_Y - cima * SCALA), 1920 - h)   # il video arriva sempre fino in fondo
    maschera = "linear-gradient(90deg,transparent 0,#000 96px,#000 calc(100% - 96px),transparent 100%)"
    r.camera.append(f'<video id="cfp" src="assets/persona.webm" muted playsinline data-start="0" data-media-start="0" '
                    f'data-duration="{D:.3f}" style="position:absolute;left:{(1080 - w) // 2}px;top:{top}px;width:{w}px;'
                    f'height:{h}px;z-index:2;filter:drop-shadow(0 28px 48px rgba(0,0,0,.5));'
                    f'-webkit-mask-image:{maschera};mask-image:{maschera}"></video>')
    # dentro l'inquadratura, sopra il video originale (che così non si vede) e sotto la persona scontornata
    r.camera.insert(0,
        "<style>.cf-meta{position:absolute;top:0;height:1920px;z-index:1}"
        "#cf-filo{position:absolute;left:539px;top:0;width:2px;height:1920px;z-index:1;"
        "background:linear-gradient(180deg,rgba(255,255,255,0) 4%,rgba(255,255,255,.5) 14%,rgba(255,255,255,.5) 80%,rgba(255,255,255,0) 100%)}"
        "</style>"
        f'<div class="cf-meta" id="cf-a" style="left:0;width:540px;background:{fondo(col["sx"])}"></div>'
        f'<div class="cf-meta" id="cf-b" style="left:540px;width:540px;background:{fondo(col["dx"])}"></div>'
        '<div id="cf-filo"></div>')
    cap = TESTA_Y - 40
    return cap - 70


def _segno(s, cid):
    if s == "si":
        return (f'<svg class="cf-seg" id="{cid}" viewBox="0 0 64 64"><circle cx="32" cy="32" r="29" fill="{VERDE}"/>'
                '<path class="cf-tr" d="M18 33 L28 43 L46 22" fill="none" stroke="#fff" stroke-width="7" '
                'stroke-linecap="round" stroke-linejoin="round" pathLength="1"/></svg>')
    return (f'<svg class="cf-seg" id="{cid}" viewBox="0 0 64 64"><circle cx="32" cy="32" r="29" fill="{ROSSO}"/>'
            '<path class="cf-tr" d="M21 21 L43 43 M43 21 L21 43" fill="none" stroke="#fff" stroke-width="7" '
            'stroke-linecap="round" pathLength="1"/></svg>')


def _css(r):
    if getattr(r, "cf_css", False):
        return ""
    r.cf_css = True
    ft = r.stile["font"]["titoli"]
    fm = r.stile["font"]["mono"]
    r.font_extra("InterTight.ttf")
    return ("<style>@font-face{font-family:'CF Testo';src:url('assets/InterTight.ttf');font-weight:100 900}"
            f".cf-nome{{position:absolute;top:{NOMI_Y}px;text-align:center;z-index:21;font-family:'{ft['famiglia']}';"
            f"font-weight:{ft.get('peso', 900)};font-size:54px;line-height:1;color:#F9F7F4;white-space:nowrap;"
            "text-transform:uppercase;text-shadow:0 4px 18px rgba(0,0,0,.5);opacity:0}"
            f"#cf-vs{{position:absolute;left:494px;top:{NOMI_Y - 18}px;width:92px;height:92px;border-radius:50%;"
            f"background:#130D09;border:3px solid {r.stile['colori']['accento']};box-sizing:border-box;z-index:22;"
            f"font-family:'{fm['famiglia']}';font-weight:800;font-size:32px;line-height:86px;text-align:center;color:#fff;opacity:0}}"
            f".cf-voce{{position:absolute;left:0;width:1080px;text-align:center;z-index:21;font-family:'{fm['famiglia']}';"
            "font-weight:700;font-size:28px;letter-spacing:.16em;color:rgba(249,247,244,.8);opacity:0}"
            ".cf-cella{position:absolute;width:460px;z-index:20}"
            ".cf-in{display:flex;align-items:center;justify-content:center;gap:16px;opacity:0}"
            ".cf-seg{width:62px;height:62px;flex:none}"
            ".cf-tr{stroke-dasharray:1;stroke-dashoffset:1}"
            ".cf-txt{font-family:'CF Testo';font-weight:800;font-size:44px;line-height:1.06;color:#F9F7F4;"
            "text-shadow:0 3px 12px rgba(0,0,0,.45);max-width:370px}"
            # la parola chiave dei sottotitoli su un'etichetta chiara: nel colore del brand spariva sulla sua metà
            ".st .k{color:#130D09!important;background:#F9F7F4;border-radius:10px;padding:0 10px;text-shadow:none}"
            "</style>")


def confronto(r, e, faccia):
    """I nomi dei due lati e il VS: entrano dal loro lato."""
    a, b = (list(e.get("colonne") or []) + ["", ""])[:2]
    t = float(e.get("da", 0.05))
    r.corpo.append(_css(r) + f'<div class="cf-nome" id="cf-na" style="left:0;width:540px">{html.escape(a)}</div>'
                   f'<div class="cf-nome" id="cf-nb" style="left:540px;width:540px">{html.escape(b)}</div><div id="cf-vs">VS</div>')
    r.tl.append(f'tl.fromTo("#cf-na",{{x:-90,opacity:0}},{{x:0,opacity:1,duration:.45,ease:"expo.out"}},{t:.3f});'
                f'tl.fromTo("#cf-nb",{{x:90,opacity:0}},{{x:0,opacity:1,duration:.45,ease:"expo.out"}},{t + 0.07:.3f});'
                f'tl.fromTo("#cf-vs",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2)"}},{t + 0.25:.3f});')
    r.suono("pop", t, 0.22)


def _allarga(r, lato, t):
    """La metà del lato che ha vinto la riga si allarga a 640 px, l'altra si spegne (metodo Editing AI)."""
    if r.cf["vince"] == lato:
        return
    r.cf["vince"] = lato
    sx_w = LARGO if lato == "sx" else 1080 - LARGO
    ease = 'duration:.5,ease:"power3.inOut"'
    r.tl.append(f'tl.to("#cf-a",{{width:{sx_w},{ease}}},{t:.3f});tl.to("#cf-b",{{left:{sx_w},width:{1080 - sx_w},{ease}}},{t:.3f});'
                f'tl.to("#cf-filo",{{left:{sx_w - 1},{ease}}},{t:.3f});tl.to("#cf-vs",{{left:{sx_w - 46},{ease}}},{t:.3f});'
                f'tl.to("#cf-na",{{width:{sx_w},opacity:{1 if lato == "sx" else .45},{ease}}},{t:.3f});'
                f'tl.to("#cf-nb",{{left:{sx_w},width:{1080 - sx_w},opacity:{1 if lato == "dx" else .45},{ease}}},{t:.3f});')
    stretto, largo = ("dx", "sx") if lato == "sx" else ("sx", "dx")
    orig = "100% 50%" if stretto == "dx" else "0% 50%"
    dx_str = 9 if stretto == "dx" else -8   # la cella rimpicciolita resta al centro della sua metà stretta
    dx_lar = 50 if largo == "sx" else -50
    r.tl.append(f'tl.to(".cf-cella.{stretto}",{{scale:.82,x:{dx_str},transformOrigin:"{orig}",{ease}}},{t:.3f});'
                f'tl.to(".cf-cella.{largo}",{{scale:1,x:{dx_lar},{ease}}},{t:.3f});')


def allarga_tutto(r):
    """Le metà si allargano al momento giusto (chiamato una volta, dopo le righe: le celle devono esserci)."""
    for t, v in getattr(r, "cf_vittorie", []):
        _allarga(r, v, t)


def riga(r, e, faccia):
    """Una riga del confronto: la voce al centro, una cella per lato che entra quando la persona la dice."""
    k = r.cf["righe"]
    if k >= 4:
        print(f'NOTA: il Confronto tiene al massimo 4 righe, salto "{e.get("voce", "")}"')
        return
    r.cf["righe"] += 1
    y = Y0 + k * PASSO
    celle = {l: e.get(l) for l in ("sx", "dx") if e.get(l)}
    if not celle:
        return
    tempi = [float(c.get("t", e.get("da", 0))) for c in celle.values()]
    h = [_css(r), f'<div class="cf-voce" id="cf-v{k}" style="top:{y}px">{html.escape(str(e.get("voce", "")).upper())}</div>']
    r.tl.append(f'tl.fromTo("#cf-v{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.3,ease:"power2.out"}},{min(tempi) - 0.12:.3f});')
    for lato, c in celle.items():
        cx, dx = (270, -80) if lato == "sx" else (810, 80)
        cid = f"cf-c{k}{lato}"
        t = float(c.get("t", e.get("da", 0)))
        seg = _segno(c["segno"], cid + "s") if c.get("segno") in ("si", "no") else ""
        # fuori: si sposta quando una metà si allarga; dentro: entra dal suo lato (così le due cose non si pestano)
        h.append(f'<div class="cf-cella {lato}" id="{cid}" style="left:{cx - 230}px;top:{y + 38}px"><div class="cf-in" id="{cid}i">{seg}'
                 f'<span class="cf-txt">{html.escape(str(c.get("testo", "")))}</span></div></div>')
        r.tl.append(f'tl.fromTo("#{cid}i",{{x:{dx},opacity:0}},{{x:0,opacity:1,duration:.4,ease:"expo.out"}},{t - 0.07:.3f});')
        if seg:
            r.tl.append(f'tl.to("#{cid}s .cf-tr",{{strokeDashoffset:0,duration:.25,ease:"power3.out"}},{t + 0.1:.3f});')
        r.suono("pop", t - 0.07, 0.18)
    r.corpo.append("".join(h))
    segni = {l: (c or {}).get("segno") for l, c in (("sx", e.get("sx")), ("dx", e.get("dx")))}
    vince = "sx" if segni["sx"] == "si" and segni["dx"] != "si" else "dx" if segni["dx"] == "si" and segni["sx"] != "si" else None
    if vince:
        quando = max(tempi) + 0.35
        perde = "dx" if vince == "sx" else "sx"
        if perde in celle:
            r.tl.append(f'tl.to("#cf-c{k}{perde}",{{opacity:.4,duration:.4,ease:"power2.out"}},{quando:.3f});')


TIPI = {"confronto": confronto, "riga": riga}
