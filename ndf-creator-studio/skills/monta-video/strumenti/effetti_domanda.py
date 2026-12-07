"""Il format Domanda e risposta (Michael, 2026-11-30), con il metodo di un reel di riferimento: si apre con un titolo in alto e
l'adesivo del commento di Instagram (riquadro bianco, foto tonda, nome, la domanda, "Rispondi"), già fermo dal primo
fotogramma finché parte la risposta. Poi la risposta: pannelli scuri sopra la testa, o lo schermo scuro con un
disegno grande e la persona in un cerchio. Serve a educare e spiegare. Grafica e codice nostri.

La persona è un po' più piccola e in basso per tutto il video: sopra la testa c'è il posto dei pannelli.

Nel piano (elementi):
  {"tipo": "domanda", "da": 0, "a": 2.3, "titolo": ["ODIAVO", "EDITARE I VIDEO"], "nome": "Francesco Russo",
   "testo": "Come monti i video se odi editarli?"}
      "a" = quando comincia la risposta; "nome" solo se il cliente lo dà (commento vero), mai inventato: senza, niente nome.
  {"tipo": "risposta", "da": 4.3, "a": 8.2, "schermo": false, "titolo": "EDITARE I VIDEO",
   "voci": [{"testo": "Un sacco di tempo", "segno": "no", "t": 6.9}],
   "flusso": [{"testo": "Il video", "t": 14.1}, {"testo": "Claude", "t": 16.2}],
   "grande": {"testo": "€ € €", "t": 8.6}, "timbro": {"testo": "LA SVOLTA", "t": 11.25}}
      un pannello: "schermo": true = schermo scuro, disegno grande e la persona nel cerchio. Ogni pezzo è facoltativo;
      "segno": "si" (✓), "no" (✗) o niente. Le parole sono quelle dette, accorciate.
"""
import html

ARANCIO, SCURO, CREMA = "#FF6B00", "#130D09", "#F9F7F4"
SCALA = 0.85
TESTA_Y = 560
CERCHIO = 380


def prepara(r, cart, piano, stile, faccia, D):
    """La persona più piccola e in basso (sopra c'è il posto dei pannelli). Ritorna dove vanno i sottotitoli."""
    cima = faccia["occhi"] - (faccia["mento"] - faccia["occhi"]) * 0.95
    w, h = round(1080 * SCALA), round(1920 * SCALA)
    top = max(round(TESTA_Y - cima * SCALA), 1920 - h)
    r.qa = {"top": top, "n": 0, "acc": stile["colori"]["accento"]}
    r.corpo.append(f"<style>#cam{{background:radial-gradient(ellipse at 50% 20%,#2A1A10 0%,{SCURO} 70%)}}"
                   f"#bg{{left:{(1080 - w) // 2}px!important;top:{top}px!important;width:{w}px!important;height:{h}px!important}}"
                   f"#cam:after{{content:'';position:absolute;left:0;right:0;top:{top}px;height:220px;z-index:1;"
                   f"background:linear-gradient({SCURO},rgba(19,13,9,0))}}</style>")
    mento = top + faccia["mento"] * SCALA
    return round(min(mento + 105, 1560))


def _css(r):
    if getattr(r, "qa_css", False):
        return ""
    r.qa_css = True
    ft = r.stile["font"]["titoli"]
    acc = r.qa["acc"]
    r.font_extra("InterTight.ttf")
    r.font_extra("Poppins-Bold.ttf")
    T = f"font-family:'{ft['famiglia']}';font-weight:{ft.get('peso', 900)}"
    return ("<style>@font-face{font-family:'QA App';src:url('assets/InterTight.ttf');font-weight:100 900}"
            "@font-face{font-family:'QA Testo';src:url('assets/Poppins-Bold.ttf')}"
            f".qa-tit{{position:absolute;left:0;right:0;top:250px;text-align:center;z-index:32}}"
            f".qa-tit span{{display:table;margin:0 auto 10px;background:#fff;color:#111;{T};font-size:64px;line-height:1;"
            "padding:12px 22px 14px;border-radius:14px;text-transform:uppercase}"
            ".qa-card{position:absolute;left:150px;width:780px;z-index:32;display:flex;gap:22px;align-items:flex-start;"
            "background:#fff;border-radius:30px;padding:26px 30px;box-sizing:border-box;box-shadow:0 20px 60px rgba(0,0,0,.45)}"
            ".qa-card .av{width:80px;height:80px;border-radius:50%;background:#C9C3BC;flex:none;display:flex;align-items:center;justify-content:center}"
            ".qa-card .av svg{width:54px;height:54px}"
            ".qa-card .who{font-family:'QA App';font-weight:700;font-size:30px;color:#3A3530}"
            ".qa-card .q{font-family:'QA App';font-weight:600;font-size:44px;line-height:1.18;color:#111;margin:6px 0 10px}"
            ".qa-card .rp{font-family:'QA App';font-weight:600;font-size:28px;color:#8A8580}"
            f".qa-pan{{position:absolute;left:90px;right:90px;top:240px;z-index:31;opacity:0;background:rgba(19,13,9,.88);"
            f"border:3px solid {acc}8C;border-radius:30px;padding:30px 36px;box-sizing:border-box;box-shadow:0 20px 60px rgba(0,0,0,.5)}}"
            ".qa-pan.qa-sch{top:260px;padding:40px 40px 46px;text-align:center}"
            f".qa-lab{{{T};font-size:40px;color:{acc};letter-spacing:.04em;margin-bottom:18px;text-transform:uppercase}}"
            f".qa-riga{{display:flex;align-items:center;gap:18px;font-family:'QA Testo';font-size:46px;color:{CREMA};margin:12px 0;opacity:0}}"
            ".qa-pan.qa-sch .qa-riga{justify-content:center}"
            ".qa-ic{width:56px;height:56px;flex:none}"
            f".qa-grande{{{T};font-size:150px;color:{CREMA};line-height:1.1;opacity:0}}"
            f".qa-timbro{{display:inline-block;margin-top:24px;background:{acc};color:#fff;{T};font-size:58px;padding:12px 30px;border-radius:16px;opacity:0;text-transform:uppercase}}"
            ".qa-flusso{display:flex;align-items:center;justify-content:center;gap:10px;margin:4px 0 18px}"
            f".qa-flusso span{{font-family:'QA Testo';font-size:34px;color:{CREMA};background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.2);"
            "padding:8px 16px;border-radius:999px;opacity:0;white-space:nowrap}"
            f".qa-flusso span.acc{{background:{acc};border-color:{acc};color:#fff}}"
            f".qa-flusso i{{font-style:normal;font-family:'QA Testo';font-size:38px;color:{acc};opacity:0}}"
            f".qa-scr{{position:absolute;inset:0;z-index:12;opacity:0;background:radial-gradient(ellipse at 50% 30%,#24170E 0%,{SCURO} 70%)}}"
            f".qa-cer{{position:absolute;left:{540 - CERCHIO // 2}px;top:1010px;width:{CERCHIO}px;height:{CERCHIO}px;border-radius:50%;overflow:hidden;"
            f"border:6px solid {acc};box-shadow:0 18px 50px rgba(0,0,0,.6)}}"
            ".qa-cer video{position:absolute;object-fit:cover}"
            "</style>")


AVATAR = ('<svg viewBox="0 0 48 48"><circle cx="24" cy="18" r="9" fill="#fff"/>'
          '<path d="M7 44c2-10 9-15 17-15s15 5 17 15" fill="#fff"/></svg>')


def domanda(r, e, faccia):
    """Il gancio: titolo in alto e l'adesivo della domanda sotto il mento, fermi dal primo fotogramma."""
    a = float(e.get("a", 2.3))
    titolo = e.get("titolo") or []
    if isinstance(titolo, str):
        titolo = [titolo]
    nome = str(e.get("nome") or "").strip()
    mento = r.qa["top"] + faccia["mento"] * SCALA
    y = round(min(max(mento + 30, 1150), 1440))
    r.corpo.append(_css(r) + '<div class="qa-tit" id="qa-t">' + "".join(f"<span>{html.escape(str(x))}</span>" for x in titolo)
                   + f'</div><div class="qa-card" id="qa-c" style="top:{y}px"><div class="av">{AVATAR}</div><div>'
                   + (f'<div class="who">{html.escape(nome)}</div>' if nome else "")
                   + f'<div class="q">{html.escape(str(e.get("testo", "")))}</div><div class="rp">Rispondi</div></div></div>')
    r.tl.append(f'tl.to("#qa-t,#qa-c",{{opacity:0,y:-20,duration:.25,ease:"power2.in"}},{a:.3f});')
    r.nascondi.append((0.0, a))   # niente sottotitoli sotto l'adesivo


X = ('<svg class="qa-ic" viewBox="0 0 48 48"><circle cx="24" cy="24" r="22" fill="#E5484D"/><path d="M16 16l16 16M32 16L16 32" '
     'stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>')
V = ('<svg class="qa-ic" viewBox="0 0 48 48"><circle cx="24" cy="24" r="22" fill="#2FBF71"/><path d="M14 25l7 7 13-15" '
     'fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def _cerchio(r, faccia, da, a):
    """La persona nel cerchio: la testa intera, centrata dove sta la faccia in quel pezzo di video."""
    c = [x for x in faccia.get("campioni", []) if da <= x.get("t", -1) <= a and "x" in x] or \
        [{"x": faccia.get("sinistra", 300), "y": faccia["occhi"] - 150, "l": faccia.get("destra", 780) - faccia.get("sinistra", 300),
          "h": faccia["mento"] - faccia["occhi"] + 150}]
    cx = sum(x["x"] + x["l"] / 2 for x in c) / len(c)
    cy = sum(x["y"] + x["h"] / 2 for x in c) / len(c)
    lato = sum(x["l"] for x in c) / len(c)
    s = CERCHIO / (lato * 1.55)
    left, top = CERCHIO / 2 - cx * s, CERCHIO / 2 - (cy - lato * 0.08) * s
    return (f'<div class="qa-cer"><video src="assets/tagliato.mp4" muted playsinline data-start="{da:.3f}" '
            f'data-media-start="{da:.3f}" data-duration="{a - da:.3f}" style="left:{left:.0f}px;top:{top:.0f}px;'
            f'width:{1080 * s:.0f}px;height:{1920 * s:.0f}px"></video></div>')


def risposta(r, e, faccia):
    """Un pannello della risposta: sopra la testa, o a tutto schermo con la persona nel cerchio."""
    r.qa["n"] += 1
    n = r.qa["n"]
    da, a = float(e["da"]), float(e["a"])
    schermo = bool(e.get("schermo"))
    pid = f"qa-p{n}"
    h, js = [], []
    if e.get("titolo"):
        h.append(f'<div class="qa-lab">{html.escape(str(e["titolo"]))}</div>')
    g = e.get("grande")
    if g:
        h.append(f'<div class="qa-grande" id="{pid}g">{html.escape(str(g["testo"]))}</div>')
        js.append(f'tl.fromTo("#{pid}g",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2)"}},{float(g.get("t", da)):.3f});')
    fl = e.get("flusso") or []
    if fl:
        pezzi = []
        for k, f in enumerate(fl):
            if k:
                pezzi.append(f'<i id="{pid}a{k}">→</i>')
                js.append(f'tl.fromTo("#{pid}a{k}",{{opacity:0}},{{opacity:1,duration:.25}},{float(f.get("t", da)) - 0.3:.3f});')
            acc = ' class="acc"' if k == len(fl) // 2 and len(fl) > 2 else ""
            pezzi.append(f'<span id="{pid}f{k}"{acc}>{html.escape(str(f["testo"]))}</span>')
            js.append(f'tl.fromTo("#{pid}f{k}",{{y:14,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"expo.out"}},{float(f.get("t", da)):.3f});')
        h.append('<div class="qa-flusso">' + "".join(pezzi) + "</div>")
    for k, v in enumerate(e.get("voci") or []):
        ic = V if v.get("segno") == "si" else X if v.get("segno") == "no" else ""
        h.append(f'<div class="qa-riga" id="{pid}r{k}">{ic}<span>{html.escape(str(v["testo"]))}</span></div>')
        js.append(f'tl.fromTo("#{pid}r{k}",{{x:-40,opacity:0}},{{x:0,opacity:1,duration:.35,ease:"expo.out"}},{float(v.get("t", da)):.3f});')
        r.suono("pop", float(v.get("t", da)), 0.16)
    t_ = e.get("timbro")
    if t_:
        h.append(f'<div class="qa-timbro" id="{pid}t">{html.escape(str(t_["testo"]))}</div>')
        js.append(f'tl.fromTo("#{pid}t",{{scale:0,rotation:-8,opacity:0}},{{scale:1,rotation:-3,opacity:1,duration:.4,ease:"back.out(2.4)"}},{float(t_.get("t", da)):.3f});')
        r.suono("pop", float(t_.get("t", da)), 0.22)
    corpo = _css(r)
    if schermo:
        corpo += f'<div class="qa-scr" id="{pid}s">{_cerchio(r, faccia, da, a)}</div>'
        r.tl.append(f'tl.set("#{pid}s",{{opacity:1}},{da:.3f});tl.set("#{pid}s",{{opacity:0}},{a:.3f});'
                    f'tl.fromTo("#{pid}s .qa-cer",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(1.8)"}},{da:.3f});')
        r.suono("transizione", da, 0.2)
    corpo += f'<div class="qa-pan{" qa-sch" if schermo else ""}" id="{pid}">' + "".join(h) + "</div>"
    r.corpo.append(corpo)
    r.tl.append(f'tl.fromTo("#{pid}",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"expo.out"}},{da:.3f});'
                f'tl.to("#{pid}",{{opacity:0,duration:.2}},{a - 0.2:.3f});')
    r.tl += js


TIPI = {"domanda": domanda, "risposta": risposta}
