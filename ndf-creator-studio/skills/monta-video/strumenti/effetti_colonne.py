"""Il format Colonne (Michael, 2026-11-30): in alto due intestazioni fisse (di serie IL PROBLEMA / LA SOLUZIONE), poi
una riga alla volta: a sinistra il caso in una pillola, una freccia che si disegna, a destra la risposta. La riga nuova
sale da sotto, quella di prima sale e sparisce (come un feed). Il video sta un po' più in basso, con un velo scuro in
alto. Per i consigli "per questo usa questo". Metodo visto nelle Colonne di Editing AI, grafica e codice nostri.

Nel piano (elementi):
  {"tipo": "colonne", "da": 0.05, "intestazioni": ["IL PROBLEMA", "LA SOLUZIONE"], "gancio": ["Odiavo", "editare i video"],
   "gancio_a": 3.9}     intestazioni e gancio (la seconda riga del gancio nell'accento); "gancio" facoltativo
  {"tipo": "coppia", "da": 4.4, "caso": "Ore a montare", "risposta": "10 minuti", "t": 6.95, "come": "numero"}
      "da" = quando si dice il caso, "t" = quando si dice la risposta; "come": vetro (di serie), nuda, filo, numero, app
"""
import html

CREMA = "#F9F7F4"
TESTA_Y = 520
APP = ('<span class="cl-tile"><svg viewBox="0 0 48 48"><path d="M14 34 L24 12 L34 34 M18 26 H30" stroke="#fff" stroke-width="4.5" '
       'fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>')


def prepara(r, cart, piano, stile, faccia, D):
    cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
    giu = int(max(0, min(260, TESTA_Y - cima)))   # il video scende quanto serve perché sopra i capelli ci sia posto
    acc = stile["colori"]["accento"]
    scuro = stile["colori"].get("scuro", "#130D09")
    rgb = ",".join(str(int(scuro.lstrip("#")[i:i + 2], 16)) for i in (0, 2, 4))
    r.col = {"prec": None, "n": 0, "acc": acc}
    r.font_extra("InterTight.ttf")
    r.corpo.append(
        "<style>@font-face{font-family:'CL';src:url('assets/InterTight.ttf');font-weight:100 900}"
        f"#bg{{top:{giu}px!important}}"
        f"#cl-velo{{position:absolute;left:0;right:0;top:0;height:900px;z-index:8;pointer-events:none;background:linear-gradient("
        f"{scuro} 0%,{scuro} 22%,rgba({rgb},.92) 32%,rgba({rgb},.6) 44%,rgba({rgb},.25) 54%,rgba({rgb},0) 64%)}}"
        "#cl-int{position:absolute;left:90px;right:90px;top:240px;display:flex;gap:40px;z-index:20}"
        ".cl-ih{flex:1;font-family:'CL';font-weight:800;font-size:28px;letter-spacing:.14em;color:rgba(249,247,244,.75);"
        "position:relative;padding-bottom:14px;text-transform:uppercase;opacity:0}"
        ".cl-ih i{position:absolute;left:0;bottom:0;height:3px;width:100%;background:rgba(249,247,244,.18);transform-origin:0 50%}"
        f".cl-ih.a{{color:{acc}}}.cl-ih.a i{{background:{acc}}}"
        f"#cl-gan{{position:absolute;left:90px;right:90px;top:330px;z-index:20;font-family:'CL';font-weight:800;font-size:92px;"
        f"line-height:1.02;color:{CREMA};letter-spacing:-.01em}}#cl-gan .acc{{color:{acc}}}#cl-gan div{{opacity:0}}"
        ".cl-riga{position:absolute;left:90px;right:60px;top:340px;z-index:20;display:flex;align-items:center;gap:18px;opacity:0}"
        f".cl-caso{{flex:none;font-family:'CL';font-weight:700;font-size:40px;color:{CREMA};padding:14px 26px;border-radius:999px;"
        "background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.22);white-space:nowrap}"
        ".cl-fr{width:70px;height:30px;flex:none}.cl-fr path{stroke-dasharray:1;stroke-dashoffset:1}"
        ".cl-r{font-family:'CL';font-weight:800;font-size:46px;color:#fff;white-space:nowrap;opacity:0;position:relative}"
        f".cl-r.vetro{{padding:14px 26px;border-radius:28px;background:rgba({rgb},.72);border:2px solid {acc};box-shadow:0 12px 34px rgba(0,0,0,.45)}}"
        ".cl-r.app{display:flex;align-items:center;gap:14px}"
        f".cl-tile{{width:58px;height:58px;border-radius:16px;background:{acc};display:flex;align-items:center;justify-content:center}}"
        ".cl-tile svg{width:40px;height:40px}"
        f".cl-r.filo i{{position:absolute;left:0;right:0;bottom:-10px;height:4px;background:{acc};border-radius:2px;transform-origin:0 50%}}"
        f".cl-r.num{{font-size:84px;font-weight:900;color:{acc};line-height:1}}"
        "</style><div id=\"cl-velo\"></div>")
    mento = giu + faccia["mento"]
    return int(min(max(mento + 120, 1400), 1600))


def colonne(r, e, faccia):
    t = float(e.get("da", 0.05))
    a, b = (list(e.get("intestazioni") or ["IL PROBLEMA", "LA SOLUZIONE"]) + ["", ""])[:2]
    h = f'<div id="cl-int"><div class="cl-ih a">{html.escape(str(a))}<i></i></div><div class="cl-ih b">{html.escape(str(b))}<i></i></div></div>'
    r.tl.append(f'tl.fromTo("#cl-int .cl-ih",{{y:-14,opacity:0}},{{y:0,opacity:1,duration:.4,stagger:.08,ease:"expo.out"}},{t:.2f});'
                f'tl.fromTo("#cl-int .a i",{{scaleX:0}},{{scaleX:1,duration:.5,ease:"power3.out"}},{t + 0.25:.2f});')
    g = e.get("gancio")
    if g:
        g = [g] if isinstance(g, str) else list(g)
        righe = "".join(("<div class='acc'>" if k == len(g) - 1 and len(g) > 1 else "<div>") + html.escape(str(x)) + "</div>"
                        for k, x in enumerate(g))
        h += f'<div id="cl-gan">{righe}</div>'
        r.tl.append(f'tl.fromTo("#cl-gan div",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.4,stagger:.12,ease:"expo.out"}},{t + 0.05:.2f});'
                    f'tl.to("#cl-gan",{{y:-60,opacity:0,duration:.33,ease:"expo.in"}},{float(e.get("gancio_a", t + 3.5)):.2f});')
        r.nascondi.append((t, float(e.get("gancio_a", t + 3.5))))
    r.corpo.append(h)


def coppia(r, e, faccia):
    r.col["n"] += 1
    k = r.col["n"]
    tc, tr = float(e["da"]), float(e.get("t", float(e["da"]) + 1.0))
    come = e.get("come", "vetro")
    risp = html.escape(str(e.get("risposta", "")))
    if come == "numero":
        rr = f'<span class="cl-r num">{risp}</span>'
    elif come == "app":
        rr = f'<span class="cl-r vetro app">{APP}{risp}</span>'
    elif come == "filo":
        rr = f'<span class="cl-r filo">{risp}<i></i></span>'
    elif come == "nuda":
        rr = f'<span class="cl-r">{risp}</span>'
    else:
        rr = f'<span class="cl-r vetro">{risp}</span>'
    acc = r.col["acc"]
    r.corpo.append(f'<div class="cl-riga" id="cl{k}"><span class="cl-caso">{html.escape(str(e.get("caso", "")))}</span>'
                   f'<svg class="cl-fr" viewBox="0 0 80 30"><path d="M4 15 H70 M58 5 L72 15 L58 25" fill="none" stroke="{acc}" '
                   f'stroke-width="4" stroke-linecap="round" stroke-linejoin="round" pathLength="1"/></svg>{rr}</div>')
    if r.col["prec"]:   # la riga di prima sale e sparisce
        r.tl.append(f'tl.to("#{r.col["prec"]}",{{y:-70,opacity:0,duration:.333,ease:"expo.in"}},{tc - 0.05:.2f});')
    r.col["prec"] = f"cl{k}"
    r.tl.append(f'tl.fromTo("#cl{k}",{{y:70,opacity:0}},{{y:0,opacity:1,duration:.333,ease:"expo.out"}},{tc:.2f});'
                f'tl.fromTo("#cl{k} .cl-caso",{{scale:.85}},{{scale:1,duration:.333,ease:"back.out(2)"}},{tc:.2f});'
                f'tl.fromTo("#cl{k} .cl-fr path",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:.35,ease:"power3.out"}},{tr - 0.35:.2f});'
                f'tl.fromTo("#cl{k} .cl-r",{{x:30,opacity:0}},{{x:0,opacity:1,duration:.333,ease:"expo.out"}},{tr:.2f});')
    if come == "filo":
        r.tl.append(f'tl.fromTo("#cl{k} .filo i",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"power3.out"}},{tr + 0.2:.2f});')
    if come == "numero":
        r.tl.append(f'tl.fromTo("#cl{k} .num",{{scale:.6}},{{scale:1,duration:.4,ease:"back.out(2.2)"}},{tr:.2f});')
    r.suono("pop", tr, 0.16)


TIPI = {"colonne": colonne, "coppia": coppia}
