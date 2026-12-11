"""Effetti di parole, tasti e cartelli (18/11/2026), rifatti da noi guardando come si muovono gli effetti di
riferimento (mai copiato il codice). Motore grafica, tempi del video TAGLIATO. Mentre ci sono, i sottotitoli si nascondono.

 {"tipo": "colora", "da", "a", "testo": "la parte bella", "testo_da": t, "colora_da": t, "colori": "arcobaleno" (facoltativo)}
     Scritta che si colora: sopra la testa una frase in corsivo compare chiara, poi si accende lettera per lettera
     nei colori dello stile (o in un arcobaleno). Per la parte bella, la parola che piace.
 {"tipo": "carosello", "da", "a", "carte": [["il gancio", t], {"testo": "...", "t": t, "secondo": s}]}
     Carosello: davanti al petto una fila di carte scorre da destra a sinistra; ogni volta che nomini una cosa la sua
     carta va al centro e diventa la più grande. Carte con una scritta, un fotogramma del video ("secondo") o una foto
     di DATI/immagini ("immagine"). Da 2 a 6. Per i lavori, gli esempi, un elenco che si mostra.
 {"tipo": "tasti", "da", "a", "testo": "FIX", "testo_da": t}
     Tasti che piovono: cadono dall'alto tasti di una tastiera, qualcuno passa via, quelli della parola rimbalzano e
     si mettono in fila sul petto. Per una parola da commentare ("commenta FIX"), un codice. Max 8 lettere.
 {"tipo": "fumetto", "da", "a", "testo": "bla bla bla"}
     Fumetto: una nuvoletta bianca accanto alla testa, con la punta verso la bocca; le parole entrano una alla volta.
     Per una frase detta da altri, un pensiero, una battuta.
 {"tipo": "cartello", "da", "a", "sopra": "CON IL MIO METODO", "testo": "è tutto più semplice"}
     Cartello: la frase che chiude un ragionamento in un cartello scuro un po' storto, in maiuscolo, con una piccola
     etichetta colorata sopra. Per una conclusione, una regola, la frase da ricordare.
 {"tipo": "cartello_alto", "da", "a", "testo": "Come trovo i primi clienti?"}
     Cartello in alto (10/12/2026): un titolo grande e fermo in alto, come il titolo di un giornale (serif nero pieno,
     con le maiuscole della frase, al massimo due righe). C'è già dal primo fotogramma, sparisce dopo circa 2,5 s e
     restano i sottotitoli. Silenzioso. Per il gancio: la promessa del video detta in una riga.
     Con "versione": "frase" (Frase che si muove): lettere grosse e dritte, le parole salgono una dopo l'altra un po'
     sfocate e in mezzo secondo la frase è completa; "chiave": "clienti" colora quella parola (colore del brand se si
     legge, sennò giallo). Sparisce salendo appena.
     Con "versione": "fermo" (Fermo immagine): come "frase", ma per il primo secondo ("fermo": 0.9) il video è fermo in
     bianco e nero, un po' scuro, con una cornice sottile da mirino; poi il colore torna e il video riparte.
 {"tipo": "schermo_diviso", "da": 0, "a": 2.6, "testo": "Tre errori che rovinano un reel", "chiave": "tre errori",
     "fondo": "chiaro"|"scuro", "apri": secondo}
     Schermo diviso (11/12/2026), un gancio: sopra, su un fondo color carta (o scuro), il titolo grande che esce
     parola per parola con le parole chiave colorate; sotto tu, dentro una scheda con gli angoli tondi; alla fine
     ("apri", di solito mezzo secondo prima di "a") la scheda si apre dolcemente a tutto schermo e il video continua.
     Diverso dalla Cornice (che resta). Silenzioso.
 {"tipo": "due_tempi", "da", "a", "domanda": "Ti serve un montatore?", "risposta": "No", "risposta_da": secondo}
     Domanda e risposta (10/12/2026): sul petto la domanda in bianco, parola per parola; quando dici la risposta
     arriva sotto in corsivo grande colorato (colore del brand se si legge, sennò giallo) e la domanda si spegne a
     metà. Per i miti e le domande con risposta secca, come gancio o in mezzo al video. Silenziosa.
 {"tipo": "esci_riquadro", "da", "a" (facoltativo: senza, la scheda resta fino alla fine), "nome": "@tuonome"}
     Esci dal riquadro (11/12/2026): sulla parola il video si rimpicciolisce in una scheda tonda come un post, sopra
     la stessa stanza sfocata e scura; la testa (e le mani larghe) escono sopra e ai lati della scheda (ritaglio).
     Sulla scheda solo cuore, fumetto e aeroplanino: mai numeri; il nome solo se lo dà l'utente. Poi la scheda torna
     a tutto schermo. Per il gancio o per il «seguimi» in chiusura. Silenzioso.
 {"tipo": "luce_spenta", "da", "quando", "parola": "MONTAGGI", "a"}
     Luce spenta (11/12/2026): da "da" la stanza scende a metà luce (nitida, un po' fredda, più scura ai bordi) e la
     camera si avvicina piano; tu resti acceso (ritaglio). A "quando" una parola grande dietro la testa, con un lampo
     e un colpetto; ad "a" la luce torna di scatto con un lampo bianco. Diversa da Luce (buio e sfocato, tre parole).
     Silenziosa.
 {"tipo": "vetro_rotto", "da", "colpo", "vetro" (facoltativo: di solito colpo + 0,45)}
     Vetro rotto (11/12/2026): a "da" l'immagine si spezza in piastrelle a profondità diverse (quella della faccia,
     intera, la più vicina) e la camera ci passa in mezzo; esce un primo piano degli occhi con il bordino colorato.
     A "colpo" un colpo secco; a "vetro" l'immagine torna intera, si crepa e va in schegge, e sotto c'è il video
     pulito. Per il gancio o una frase forte. Silenzioso.
 {"tipo": "parola_vetro", "da", "a" (facoltativo: da + 1,6), "parola": "MONTAGGI"}
     Parola di vetro (11/12/2026): sulla parola detta, sopra la testa, una parola grande di vetro trasparente: dentro
     le lettere si vede la stanza vera un po' ingrandita e spostata (piegata dal vetro), con un bordo scuro, una riga
     di luce, un'ombra e un riflesso sul muro. Tu resti davanti (ritaglio). Resta circa 1,3 s e si assottiglia.
     Diversa da «Parola dietro di te» (parola piena). Silenziosa.
"""
import colorsys
import os
import html

from effetti_carte import _cima, _cx, _foto

E = html.escape


def _css(r):
    if getattr(r, "css_parole", False):
        return
    r.css_parole = True
    for f in ("InterTight.ttf", "InstrumentSerif-Italic.ttf", "PlayfairDisplay-Italic.ttf"):
        r.font_extra(f)
    r.corpo.append(
        "<style>"
        "@font-face{font-family:'Inter Tight';src:url('assets/InterTight.ttf');font-weight:100 900}"
        "@font-face{font-family:'ISerifI';src:url('assets/InstrumentSerif-Italic.ttf')}"
        "@font-face{font-family:'PlayI';src:url('assets/PlayfairDisplay-Italic.ttf');font-weight:400 900}"
        ".ep-riga{position:absolute;left:20px;right:20px;text-align:center;white-space:nowrap;z-index:31;line-height:1;"
        "text-shadow:0 0 26px rgba(0,0,0,.6),0 0 8px rgba(0,0,0,.45),0 4px 14px rgba(0,0,0,.55)}"
        ".ep-riga span{display:inline-block}"
        ".ep-fila{position:absolute;left:0;top:0;z-index:31}"
        ".ep-card{position:absolute;border-radius:24px;box-shadow:0 14px 30px rgba(0,0,0,.42);overflow:hidden;display:flex;"
        "align-items:center;justify-content:center;text-align:center;font-family:'Inter Tight';font-weight:800;line-height:1.05;"
        "padding:18px;box-sizing:border-box;border:5px solid #fff}"
        ".ep-card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}"
        ".ep-tasto{position:absolute;border-radius:24px;background:linear-gradient(#FFFFFF,#ECE9E3);display:grid;place-items:center;"
        "font-family:'Inter Tight';font-weight:800;color:#26232A;z-index:31;opacity:0;"
        "box-shadow:inset 0 -6px 0 rgba(0,0,0,.06),0 9px 0 #BEB8AE,0 20px 30px rgba(0,0,0,.42)}"
        ".ep-fum{position:absolute;z-index:31;opacity:0;background:#fff;color:#1D1B20;border-radius:56px;"
        "padding:26px 40px 30px;font:700 54px/1.12 PlayI;box-shadow:0 14px 30px rgba(0,0,0,.35);max-width:440px;box-sizing:border-box}"
        ".ep-fum span{display:inline-block;opacity:0}"
        ".ep-cart{position:absolute;left:130px;width:820px;z-index:31;opacity:0;border-radius:30px;padding:40px 52px 48px;"
        "box-sizing:border-box;box-shadow:0 20px 44px rgba(0,0,0,.45);font-family:'Inter Tight'}"
        ".ep-cart .ep-et{font-weight:800;font-size:28px;letter-spacing:.16em;margin-bottom:16px}"
        ".ep-cart .ep-gr{font-weight:900;letter-spacing:-.01em;line-height:1.02}"
        ".ep-cart .ep-gr span{display:inline-block;opacity:0;margin-right:.24em}"
        "</style>")


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _misto(a, b, u):
    return "#" + "".join(f"{int(x + (y - x) * u):02X}" for x, y in zip(_hex(a), _hex(b)))


# ---------------------------------------------------------------- scritta che si colora
def colora(r, e, faccia):
    _css(r)
    da, a = e["da"], e["a"]
    n = len(r.corpo)
    c = r.stile["colori"]
    testo = e.get("testo", "")
    td = e.get("testo_da", da)
    lettere = list(testo)
    q = max(sum(1 for x in lettere if x != " "), 1)
    cd = max(e.get("colora_da", td + 0.6), td + 0.35)
    dim = max(min(150, int(1000 / (max(len(testo), 3) * 0.42))), 70)
    y = max(_cima(faccia) - dim * 1.05, 210)
    sposta = max(min(_cx(faccia) - 540, 120), -120)
    if e.get("colori") == "arcobaleno":
        tinta = lambda u: "#" + "".join(f"{int(v * 255):02X}" for v in colorsys.hls_to_rgb(0.98 - u * 0.8, 0.62, 0.95))
    else:
        a1, a2 = c.get("accento", "#E86530"), c.get("accento_luce", "#FFB27A")
        tinta = lambda u: _misto(a1, a2, u)
    spans, k = [], 0
    for i, ch in enumerate(lettere):
        if ch == " ":
            spans.append("&nbsp;")
            continue
        spans.append(f'<span id="eo{n}l{k}">{E(ch)}</span>')
        k += 1
    r.corpo.append(f'<div class="ep-riga" id="eo{n}" style="top:{y:.0f}px;transform:translateX({sposta:.0f}px);font-family:PlayI;'
                   f'font-weight:700;font-size:{dim}px;color:#FBF7F0;opacity:0">{"".join(spans)}</div>')
    T = r.tl.append
    T(f'tl.fromTo("#eo{n}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.35,ease:"power2.out",immediateRender:false}},{td:.3f});')
    passo = min(0.07, 0.9 / q)
    for k in range(q):
        u = k / max(q - 1, 1)
        t = cd + k * passo
        T(f'tl.fromTo("#eo{n}l{k}",{{color:"#FBF7F0",scale:1}},{{color:"{tinta(u)}",scale:1.22,duration:.14,ease:"power2.out",immediateRender:false}},{t:.3f});'
          f'tl.to("#eo{n}l{k}",{{scale:1,duration:.2,ease:"power2.inOut"}},{t + 0.14:.3f});')
    T(f'tl.to("#eo{n}",{{opacity:0,y:-20,duration:.3}},{a - 0.3:.3f});')
    r.suono_libreria("hyperframes/sparkle.mp3", cd, 0.3)
    r.nascondi.append((da, a))


# ---------------------------------------------------------------- carosello
def carosello(r, e, faccia):
    _css(r)
    da, a = e["da"], e["a"]
    n = len(r.corpo)
    c = r.stile["colori"]
    carte = [x if isinstance(x, dict) else {"testo": x[0], "t": x[1]} for x in e.get("carte", [])[:6]]
    if not carte:
        return
    W, H, P = 240, 320, 290
    y = min(faccia["mento"] + 230, 1330) - H / 2
    cx = 540 + max(min(_cx(faccia) - 540, 80), -80)
    tinte = [(c.get("accento", "#E86530"), "#fff"), ("#FBF8F2", c.get("scuro", "#141414")),
             (c.get("scuro", "#141414"), c.get("testo", "#fff")), (c.get("accento_luce", "#FFB27A"), c.get("scuro", "#141414"))]
    pezzi = []
    for k, ct in enumerate(carte):
        fondo, ink = tinte[k % len(tinte)]
        dentro = ""
        if ct.get("immagine") or ct.get("secondo") is not None:
            f = _foto(r, f"car-{n}-{k}.jpg", ct.get("secondo"), ct.get("immagine"), W, H, faccia)
            if f:
                dentro = f'<img src="assets/{f}">'
        testo = ct.get("testo", "")
        if testo and dentro:
            dentro += (f'<b style="position:absolute;left:10px;right:10px;bottom:12px;background:{fondo};color:{ink};border-radius:12px;'
                       f'padding:8px 4px;font-size:34px">{E(testo)}</b>')
        elif testo:
            dim = max(min(52, int(200 / (max(max(len(p) for p in testo.split()), 3) * 0.62))), 28)
            dentro = f'<span style="font-size:{dim}px">{E(testo)}</span>'
        pezzi.append(f'<div class="ep-card" id="ek{n}c{k}" style="left:{k * P}px;top:0;width:{W}px;height:{H}px;background:{fondo};color:{ink}">{dentro}</div>')
    r.corpo.append(f'<div class="ep-fila" id="ek{n}" style="top:{y:.0f}px;opacity:0">{"".join(pezzi)}</div>')
    T = r.tl.append
    centro = lambda k: cx - k * P - W / 2
    stato = lambda k, j: (1.15, 1) if k == j else ((0.86, 0.8) if abs(k - j) == 1 else (0.78, 0.62))   # luce, non trasparenza: la felpa non deve passare
    t0 = max(carte[0].get("t", da), da)
    T(f'tl.set("#ek{n}",{{opacity:1}},{da:.3f});'
      f'tl.fromTo("#ek{n}",{{x:{1100:.0f}}},{{x:{centro(0):.0f},duration:.6,ease:"power3.out",immediateRender:false}},{max(t0 - 0.35, da):.3f});')
    for k in range(len(carte)):
        s, o = stato(k, 0)
        T(f'tl.set("#ek{n}c{k}",{{scale:{s},filter:"brightness({o})",zIndex:{10 - abs(k)}}},{da:.3f});')
    r.suono_libreria("hyperframes/whoosh-short.mp3", max(t0 - 0.35, da), 0.25)
    for j in range(1, len(carte)):
        t = max(carte[j].get("t", da + j * 0.6), da + 0.5) - 0.2
        T(f'tl.to("#ek{n}",{{x:{centro(j):.0f},duration:.5,ease:"power3.inOut"}},{t:.3f});')
        for k in range(len(carte)):
            s, o = stato(k, j)
            T(f'tl.to("#ek{n}c{k}",{{scale:{s},filter:"brightness({o})",duration:.5,ease:"power3.inOut"}},{t:.3f});'
              f'tl.set("#ek{n}c{k}",{{zIndex:{10 - abs(k - j)}}},{t + 0.25:.3f});')
        r.suono_libreria("hyperframes/whoosh-short.mp3", t, 0.2)
    T(f'tl.to("#ek{n}",{{x:"-=700",opacity:0,duration:.4,ease:"power2.in"}},{a - 0.4:.3f});')
    r.nascondi.append((da, a))


# ---------------------------------------------------------------- tasti che piovono
def _tasto(id_, ch, lato, x, y):
    return (f'<div class="ep-tasto" id="{id_}" style="left:{x - lato / 2:.0f}px;top:{y - lato / 2:.0f}px;width:{lato}px;height:{lato}px;'
            f'font-size:{lato * 0.42:.0f}px">{E(ch)}</div>')


def tasti(r, e, faccia):
    _css(r)
    da, a = e["da"], e["a"]
    n = len(r.corpo)
    parola = [ch for ch in e.get("testo", "").upper() if ch.strip()][:8]
    if not parola:
        return
    td = max(e.get("testo_da", da + 0.4), da)
    q = len(parola)
    lato = min(130, int(880 / q) - 18)
    passo = lato + 16
    y = min(faccia["mento"] + 240, 1320)
    cx = 540 + max(min(_cx(faccia) - 540, 80), -80)
    pezzi = []
    giri = [-32, 26, -18, 34, -24, 20, -30, 16]
    for i, ch in enumerate(parola):
        pezzi.append(_tasto(f"et{n}k{i}", ch, lato, cx + (i - (q - 1) / 2) * passo, y))
    # tasti che passano e basta
    vie = [(170, "Q", -30), (930, "Z", 28), (380, "M", 16), (760, "K", -22)]
    for j, (x, ch, g) in enumerate(vie):
        pezzi.append(_tasto(f"et{n}v{j}", ch, 104, x, -120))
    r.corpo.append(f'<div id="et{n}">{"".join(pezzi)}</div>')
    T = r.tl.append
    for j, (x, ch, g) in enumerate(vie):
        t = da + j * 0.13
        T(f'tl.fromTo("#et{n}v{j}",{{opacity:1,y:0,rotation:{g}}},{{y:2300,rotation:{g + 200},duration:1.0,ease:"power1.in",immediateRender:false}},{t:.3f});')
    for i in range(q):
        t = td + i * 0.09
        T(f'tl.fromTo("#et{n}k{i}",{{opacity:1,y:-1500,rotation:{giri[i % 8]}}},{{y:0,rotation:{giri[i % 8] // 9},duration:.7,ease:"bounce.out",immediateRender:false}},{t:.3f});')
        r.suono_libreria("hyperframes/key-press.mp3", t + 0.35, 0.45)
    T(f'tl.to("[id^=et{n}k]",{{y:900,rotation:"+=40",duration:.45,ease:"power2.in",stagger:.04}},{a - 0.45:.3f});'
      f'tl.set("#et{n}",{{opacity:0}},{a:.3f});')
    r.nascondi.append((da, a))


# ---------------------------------------------------------------- fumetto
def fumetto(r, e, faccia):
    _css(r)
    da, a = e["da"], e["a"]
    n = len(r.corpo)
    parole = e.get("testo", "").split()
    destra = _cx(faccia) <= 540   # la nuvoletta va dal lato con più spazio
    stacco = 85                    # aria tra la testa e la nuvoletta (Michael, 18/11: era troppo vicina)
    spazio = (1080 - faccia["destra"] if destra else faccia["sinistra"]) - stacco - 36
    stile = ""
    if spazio >= 235:
        # accanto alla testa, all'altezza della tempia, con la punta verso il viso
        y = max(faccia["occhi"] - 270, 210)
        stile = f"max-width:{spazio:.0f}px;font-size:42px;padding:20px 26px 24px;"
        if destra:
            lato = f"left:{faccia['destra'] + stacco:.0f}px"
            punta = ('<svg width="70" height="60" viewBox="0 0 70 60" style="position:absolute;left:-44px;bottom:18px">'
                     '<path d="M70 0 L0 52 L70 34 Z" fill="#fff"/></svg>')
            origine = "0% 80%"
        else:
            lato = f"right:{1080 - faccia['sinistra'] + stacco:.0f}px"
            punta = ('<svg width="70" height="60" viewBox="0 0 70 60" style="position:absolute;right:-44px;bottom:18px">'
                     '<path d="M0 0 L70 52 L0 34 Z" fill="#fff"/></svg>')
            origine = "100% 80%"
    else:
        # niente spazio ai lati: sopra la testa, spostata dal lato libero, ben staccata dai capelli
        y = max(_cima(faccia) - 230, 200)
        if destra:
            lato = "right:60px"
            punta = ('<svg width="90" height="70" viewBox="0 0 90 70" style="position:absolute;left:38px;bottom:-52px">'
                     '<path d="M0 0 L8 66 L66 0 Z" fill="#fff"/></svg>')
            origine = "0% 100%"
        else:
            lato = "left:60px"
            punta = ('<svg width="90" height="70" viewBox="0 0 90 70" style="position:absolute;right:38px;bottom:-52px">'
                     '<path d="M90 0 L82 66 L24 0 Z" fill="#fff"/></svg>')
            origine = "100% 100%"
    spans = " ".join(f'<span id="ef{n}w{k}">{E(p)}</span>' for k, p in enumerate(parole))
    r.corpo.append(f'<div class="ep-fum" id="ef{n}" style="{lato};top:{y:.0f}px;{stile}transform-origin:{origine}">{spans}{punta}</div>')
    T = r.tl.append
    gira = 4 if destra else -4
    T(f'tl.fromTo("#ef{n}",{{opacity:0,scale:.2,rotation:{-gira * 2}}},{{opacity:1,scale:1,rotation:{gira},duration:.4,ease:"back.out(1.5)",immediateRender:false}},{da:.3f});')
    for k in range(len(parole)):
        T(f'tl.fromTo("#ef{n}w{k}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.16,immediateRender:false}},{da + 0.15 + k * 0.12:.3f});')
    T(f'tl.to("#ef{n}",{{opacity:0,scale:.6,duration:.25,ease:"power2.in"}},{a - 0.25:.3f});')
    r.suono("pop", da, 0.3)
    r.nascondi.append((da, a))


# ---------------------------------------------------------------- cartello
def cartello(r, e, faccia):
    _css(r)
    da, a = e["da"], e["a"]
    n = len(r.corpo)
    c = r.stile["colori"]
    testo = e.get("testo", "").upper()
    parole = testo.split()
    dim = 84 if len(testo) <= 22 else (72 if len(testo) <= 40 else 60)
    righe = max(1, int(len(testo) * dim * 0.62 / 716) + 1)
    alto = 40 + 44 + righe * dim * 1.02 + 48
    y = min(faccia["mento"] + 150, 1560 - alto)
    sopra = f'<div class="ep-et" style="color:{c.get("accento_luce", "#FFB27A")}">{E(e["sopra"].upper())}</div>' if e.get("sopra") else ""
    spans = "".join(f'<span id="eg{n}w{k}">{E(p)}</span>' for k, p in enumerate(parole))
    r.corpo.append(f'<div class="ep-cart" id="eg{n}" style="top:{y:.0f}px;background:{c.get("scuro", "#141414")}F2;color:{c.get("testo", "#fff")}">'
                   f'{sopra}<div class="ep-gr" style="font-size:{dim}px">{spans}</div></div>')
    T = r.tl.append
    T(f'tl.fromTo("#eg{n}",{{opacity:0,scale:.85,rotation:-6,y:40}},{{opacity:1,scale:1,rotation:-2,y:0,duration:.4,ease:"back.out(1.8)",immediateRender:false}},{da:.3f});')
    for k in range(len(parole)):
        T(f'tl.fromTo("#eg{n}w{k}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.22,ease:"power2.out",immediateRender:false}},{da + 0.25 + k * 0.1:.3f});')
    T(f'tl.to("#eg{n}",{{opacity:0,y:30,duration:.3,ease:"power2.in"}},{a - 0.3:.3f});')
    r.suono("pop", da, 0.25)
    r.suono_libreria("hyperframes/whoosh-short.mp3", da, 0.15)
    r.nascondi.append((da, a))


# ---------------------------------------------------------------- cartello in alto (gancio)
def cartello_alto(r, e, faccia):
    if e.get("versione") in ("frase", "fermo"):
        return _frase_alto(r, e, faccia)
    r.font_extra("PlayfairDisplay.ttf")
    if not getattr(r, "css_cartello_alto", False):
        r.css_cartello_alto = True
        r.corpo.append(
            "<style>@font-face{font-family:'PlayCa';src:url('assets/PlayfairDisplay.ttf');font-weight:400 900}"
            ".ca-t{position:absolute;left:100px;width:880px;text-align:center;z-index:31;opacity:0;font-family:PlayCa;"
            "font-weight:800;letter-spacing:-0.01em;line-height:1.1;text-wrap:balance;"
            "text-shadow:0 0 2px rgba(0,0,0,.45),0 3px 12px rgba(0,0,0,.55),0 8px 34px rgba(0,0,0,.4)}</style>")
    da = e["da"]
    a = e.get("a", da + 2.5)
    n = len(r.corpo)
    testo = " ".join(e.get("testo", "").split())
    # al massimo due righe larghe 880 px: il carattere scende da 84 a 60 se la frase è lunga (Michael 10/12: più grande)
    dim = 84
    while dim > 60 and len(testo) * dim * 0.5 > 880 * 2 * 0.92:
        dim -= 2
    righe = 1 if len(testo) * dim * 0.5 <= 880 * 0.92 else 2
    alto = righe * dim * 1.1
    # appoggiato sulla testa, in cima alla fronte: la cima della testa nei secondi in cui c'è (il riquadro del viso
    # parte dalla fronte; i capelli arrivano circa un terzo più su); mai fuori dalla zona sicura in alto
    vicini = [c for c in faccia.get("campioni", []) if da - 0.3 <= c["t"] <= a + 0.3 and c.get("h")]
    testa = min(c["y"] - 0.36 * c["h"] for c in vicini) if vicini else _cima(faccia)
    y = max(210, testa - alto)
    col = r.colore_leggibile(da + 0.2, (100, y, 980, y + alto), "#FFFFFF")
    r.corpo.append(f'<div class="ca-t" id="ca{n}" style="top:{y:.0f}px;font-size:{dim}px;color:{col}">{E(testo)}</div>')
    T = r.tl.append
    T(f'tl.set("#ca{n}",{{opacity:1}},{da:.3f});')   # già lì dal primo fotogramma, fermo
    T(f'tl.to("#ca{n}",{{opacity:0,duration:.18,ease:"power1.in"}},{a - 0.18:.3f});')
    # silenzioso e i sottotitoli restano sotto (come nel riferimento)



def _frase_alto(r, e, faccia):
    """Cartello in alto, versione «Frase che si muove»: le parole salgono da sotto una riga invisibile una dopo
    l'altra (70 ms), un po' sfocate; la parola chiave colorata. Silenziosa."""
    r.font_extra("InterTight-Black.ttf")
    if not getattr(r, "css_frase_alto", False):
        r.css_frase_alto = True
        r.corpo.append(
            "<style>@font-face{font-family:'InterNeroFa';src:url('assets/InterTight-Black.ttf');font-weight:900}"
            ".fa-t{position:absolute;left:90px;width:900px;text-align:center;z-index:31;opacity:0;font-family:InterNeroFa;"
            "font-weight:900;letter-spacing:-0.03em;line-height:1.02;text-wrap:balance;"
            "text-shadow:0 0 2px rgba(0,0,0,.35),0 3px 12px rgba(0,0,0,.45),0 8px 30px rgba(0,0,0,.35)}"
            ".fa-m{display:inline-block;overflow:hidden;vertical-align:top;padding:0 .04em .08em}"
            ".fa-w{display:inline-block;opacity:0}</style>")
    da = e["da"]
    a = e.get("a", da + 2.5)
    n = len(r.corpo)
    parole = " ".join(e.get("testo", "").split()).split(" ")
    chiave = {c.lower().strip(".,!?«»") for c in (e.get("chiave", "") or "").split()}
    testo = " ".join(parole)
    # al massimo tre righe larghe 900 px: il carattere scende da 92 a 60 se la frase è lunga
    dim = 92
    while dim > 60 and len(testo) * dim * 0.52 > 900 * 2 * 0.9:
        dim -= 2
    righe = 1 if len(testo) * dim * 0.52 <= 900 * 0.9 else 2
    alto = righe * dim * 1.02
    vicini = [c for c in faccia.get("campioni", []) if da - 0.3 <= c["t"] <= a + 0.3 and c.get("h")]
    testa = min(c["y"] - 0.36 * c["h"] for c in vicini) if vicini else _cima(faccia)
    y = max(210, testa - alto - 20)
    riq = (90, y, 990, y + alto)
    bianco = r.colore_leggibile(da + 0.2, riq, "#FFFFFF")
    col = r.stile.get("colori", {})
    # la parola chiave ha sempre un colore: quello del brand se si legge, sennò il giallo (l'ombra la stacca)
    from grafica import GIALLO, si_legge
    fondo = r.colore_dietro(da + 0.2, *riq)
    acc = next((c for c in (col.get("accento_luce"), col.get("accento")) if c and (fondo is None or si_legge(c, fondo))), GIALLO)
    spans = []
    for k, p in enumerate(parole):
        c = f' style="color:{acc}"' if p.lower().strip(".,!?«»") in chiave else ""
        spans.append(f'<span class="fa-m"><span class="fa-w" id="fa{n}w{k}"{c}>{E(p)}</span></span>')
    r.corpo.append(f'<div class="fa-t" id="fa{n}" style="top:{y:.0f}px;font-size:{dim}px;color:{bianco}">{" ".join(spans)}</div>')
    T = r.tl.append
    T(f'tl.set("#fa{n}",{{opacity:1}},{da:.3f});')
    T(f'tl.fromTo("#fa{n} .fa-w",{{yPercent:62,opacity:0,filter:"blur(6px)"}},{{yPercent:0,opacity:1,filter:"blur(0px)",'
      f'duration:.38,ease:"power3.out",stagger:.07,immediateRender:false}},{da:.3f});')
    T(f'tl.to("#fa{n}",{{opacity:0,y:-8,duration:.22,ease:"power2.in"}},{a - 0.22:.3f});')
    if e.get("versione") == "fermo":
        _fermo_immagine(r, e, da, n)
    # silenziosa; i sottotitoli restano sotto


def _fermo_immagine(r, e, da, n):
    """Il primo attimo fermo in bianco e nero con la cornice da mirino, poi il colore torna e il video riparte."""
    import os
    import subprocess
    from grafica import FFMPEG
    fermo = min(max(float(e.get("fermo", 0.9)), 0.5), 1.4)
    foto = f"fermo-{n}.jpg"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{da + 0.02:.2f}", "-i", os.path.join(r.assets, "tagliato.mp4"),
                    "-frames:v", "1", "-q:v", "3", os.path.join(r.assets, foto)], check=True)
    sposta = getattr(r, "sposta", 0)
    r.corpo.append(
        f'<div id="fz{n}" style="position:absolute;inset:0;z-index:30;opacity:0;pointer-events:none">'
        f'<img src="assets/{foto}" style="position:absolute;left:0;top:{sposta}px;width:1080px;height:1920px;object-fit:cover;'
        f'filter:grayscale(1) brightness(.62) contrast(1.12)">'
        f'<svg width="1080" height="1920" style="position:absolute;inset:0;opacity:.16;mix-blend-mode:overlay">'
        f'<filter id="fz{n}g"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7"/></filter>'
        f'<rect width="1080" height="1920" filter="url(#fz{n}g)"/></svg></div>'
        f'<div id="fz{n}c" style="position:absolute;left:44px;top:190px;width:992px;height:1330px;border:2px solid rgba(255,255,255,.55);'
        f'z-index:31;opacity:0;pointer-events:none;transform-origin:540px 665px"></div>')
    T = r.tl.append
    T(f'tl.set(["#fz{n}","#fz{n}c"],{{opacity:1}},{da:.3f});'
      f'tl.to("#fz{n}",{{opacity:0,duration:.16,ease:"power1.out"}},{da + fermo:.3f});'
      f'tl.to("#fz{n}c",{{scale:1.07,opacity:0,duration:.4,ease:"power2.out"}},{da + fermo:.3f});')

def due_tempi(r, e, faccia):
    """Domanda e risposta: vedi in cima al file."""
    from PIL import ImageFont
    from grafica import GIALLO, si_legge
    r.font_extra("InterTight-SemiBold.ttf")
    r.font_extra("InstrumentSerif-Italic.ttf")
    if not getattr(r, "css_domanda", False):
        r.css_domanda = True
        r.corpo.append(
            "<style>@font-face{font-family:'InterDo';src:url('assets/InterTight-SemiBold.ttf')}"
            "@font-face{font-family:'SerifDo';src:url('assets/InstrumentSerif-Italic.ttf')}"
            ".do{position:absolute;left:90px;width:900px;text-align:center;z-index:31;opacity:0;pointer-events:none;"
            "text-shadow:0 0 2px rgba(0,0,0,.35),0 3px 12px rgba(0,0,0,.45),0 8px 30px rgba(0,0,0,.35)}"
            ".do-q{font-family:InterDo;font-size:52px;line-height:1.08;letter-spacing:-.015em;color:#fff;text-wrap:balance}"
            ".do-q span{display:inline-block;opacity:0}"
            ".do-r{font-family:SerifDo;line-height:.98;letter-spacing:-.01em;margin-top:10px;opacity:0;text-wrap:balance}</style>")
    n, da = len(r.corpo), e["da"]
    a = e.get("a", da + 2.6)
    rd = e.get("risposta_da", da + 1.1)
    risposta = e.get("risposta", "")
    f = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "font", "InstrumentSerif-Italic.ttf"), 100)
    dim = 150
    while dim > 72 and f.getlength(risposta) * dim / 100 > 900 * 1.9:
        dim -= 4
    if f.getlength(risposta) * dim / 100 <= 900:
        dim = min(dim, 150)
    cs = [c for c in (faccia.get("campioni") or []) if da - 0.3 <= c["t"] <= a + 0.3 and c.get("h")]
    mento = max((c["y"] + c["h"] * 1.08 for c in cs), default=faccia.get("mento", 900)) + getattr(r, "sposta", 0)
    y = min(max(mento + 40, 400), 1180)
    col = r.stile.get("colori", {})
    fondo = r.colore_dietro(rd + 0.1, 90, y + 70, 990, y + 70 + dim)
    acc = next((c for c in (col.get("accento_luce"), col.get("accento")) if c and (fondo is None or si_legge(c, fondo))), GIALLO)
    q = " ".join(f"<span>{E(w)}</span>" for w in e.get("domanda", "").split())
    r.corpo.append(f'<div class="do" id="do{n}" style="top:{y:.0f}px"><div class="do-q" id="do{n}q">{q}</div>'
                   f'<div class="do-r" id="do{n}r" style="font-size:{dim}px;color:{acc}">{E(risposta)}</div></div>')
    T = r.tl.append
    T(f'tl.set("#do{n}",{{opacity:1}},{da:.3f});'
      f'tl.fromTo("#do{n}q span",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.3,ease:"power3.out",stagger:.04,immediateRender:false}},{da:.3f});'
      f'tl.fromTo("#do{n}r",{{opacity:0,y:22,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.34,ease:"expo.out",immediateRender:false}},{rd:.3f});'
      f'tl.to("#do{n}q",{{opacity:.45,duration:.3,ease:"power2.out"}},{rd:.3f});'
      f'tl.to("#do{n}",{{opacity:0,y:-8,duration:.25,ease:"power2.in"}},{a - 0.25:.3f});')
    r.nascondi.append((da, a))   # silenziosa; i sottotitoli si nascondono mentre c'è


def schermo_diviso(r, e, faccia):
    """Schermo diviso: vedi in cima al file."""
    from PIL import ImageFont
    from grafica import GIALLO, si_legge, _rgb
    r.font_extra("InterTight-ExtraBold.ttf")
    if not getattr(r, "css_diviso", False):
        r.css_diviso = True
        r.corpo.append(
            "<style>@font-face{font-family:'InterSd';src:url('assets/InterTight-ExtraBold.ttf')}"
            ".sd-f{position:absolute;inset:0;z-index:6;opacity:0}"
            ".sd-t{position:absolute;left:90px;width:900px;top:200px;height:480px;display:flex;flex-direction:column;"
            "justify-content:center;align-items:center;text-align:center;z-index:31;opacity:0;font-family:InterSd;"
            "letter-spacing:-.028em;line-height:1.0}"
            ".sd-t span{display:inline-block;opacity:0;margin:0 .12em}</style>")
    n, da = len(r.corpo), e["da"]
    a = e.get("a", da + 2.6)
    apri = min(max(float(e.get("apri", a - 0.55)), da + 1.0), a - 0.3)
    scuro = e.get("fondo") == "scuro"
    carta = (242, 239, 232) if not scuro else (18, 19, 22)
    fondo_css = ("radial-gradient(120% 70% at 50% 16%,#FBFAF6 0%,#F2EFE8 64%,#E8E4DA 100%)" if not scuro
                 else "radial-gradient(120% 70% at 50% 18%,#1E2026 0%,#121316 72%)")
    ink = "rgba(22,22,22,1)" if not scuro else "#FFFFFF"
    col = r.stile.get("colori", {})
    acc = next((c for c in (col.get("accento"), col.get("accento_luce")) if c and si_legge(c, carta)), None)
    if acc is None:
        if scuro:
            acc = GIALLO
        else:   # il colore del brand scurito finché si legge sulla carta
            base = col.get("accento") or "#2F7FB5"
            c = _rgb(base)
            for k in range(1, 11):
                c2 = tuple(round(x * (1 - 0.08 * k)) for x in _rgb(base))
                if si_legge("#%02X%02X%02X" % c2, carta):
                    c = c2
                    break
            acc = "#%02X%02X%02X" % c
    # titolo: fino a 3 righe in 900 px, da 112 px in giù
    testo = e.get("testo", "")
    f = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "font", "InterTight-ExtraBold.ttf"), 100)
    parole = testo.split()

    def righe(dim):
        rr, riga = [], []
        for w in parole:
            prova = " ".join(riga + [w])
            if riga and f.getlength(prova) * dim / 100 * 0.97 > 900:
                rr.append(riga)
                riga = [w]
            else:
                riga.append(w)
        return rr + ([riga] if riga else [])
    dim = 112
    while dim > 56 and (len(righe(dim)) > 3 or len(righe(dim)) * dim > 460):
        dim -= 4
    chiave = {c.lower().strip(".,!?«»") for c in (e.get("chiave", "") or "").split()}
    pezzi = "".join(f'<span{" style=\"color:" + acc + "\"" if w.lower().strip(".,!?«»") in chiave else ""}>{E(w)}</span>'
                    for w in parole)
    r.corpo.append(f'<div class="sd-f" id="sd{n}f" style="background:{fondo_css}"></div>'
                   f'<div class="sd-t" id="sd{n}t" style="font-size:{dim}px;color:{ink}"><div>{pezzi}</div></div>')
    k = 0.6
    sy = 720 + 1920 * k / 2 - 960   # la scheda (60%) parte a 720 px dall'alto
    raggio = 34 / k
    T = r.tl.append
    T(f'tl.set("#sd{n}f",{{opacity:1}},{da:.3f});tl.set("#sd{n}t",{{opacity:1}},{da:.3f});'
      f'tl.set("#cam",{{transformOrigin:"540px 960px",x:0,scale:{k},y:{sy:.0f},borderRadius:{raggio:.0f},zIndex:7,boxShadow:"0 18px 50px rgba(0,0,0,.18)"}},{da:.3f});'
      f'tl.fromTo("#sd{n}t span",{{opacity:0,y:18,filter:"blur(6px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.3,ease:"power3.out",stagger:.07,immediateRender:false}},{da + 0.05:.3f});'
      f'tl.to("#sd{n}t",{{opacity:0,y:-30,duration:.3,ease:"power2.in"}},{apri:.3f});'
      f'tl.to("#cam",{{scale:1,y:0,borderRadius:0,boxShadow:"0 0 0 rgba(0,0,0,0)",duration:.52,ease:"sine.inOut"}},{apri:.3f});'
      f'tl.set("#sd{n}f",{{opacity:0}},{apri + 0.52:.3f});tl.set("#cam",{{zIndex:5}},{apri + 0.52:.3f});')
    if da < 0.05:   # gancio: già pronto dal primo fotogramma (la linea del tempo, ferma a 0, non lo applicherebbe)
        T(f'gsap.set("#sd{n}f,#sd{n}t",{{opacity:1}});'
          f'gsap.set("#cam",{{transformOrigin:"540px 960px",x:0,scale:{k},y:{sy:.0f},borderRadius:{raggio:.0f},zIndex:7,boxShadow:"0 18px 50px rgba(0,0,0,.18)"}});')
    r.nascondi.append((da, apri + 0.3))


ICONE_POST = (
    '<svg viewBox="0 0 24 24"><path d="M12 20.5s-7.5-4.6-9.3-9.2C1.4 8 3.4 4.5 6.9 4.5c2 0 3.5 1.1 5.1 3 1.6-1.9 3.1-3 5.1-3 '
    '3.5 0 5.5 3.5 4.2 6.8-1.8 4.6-9.3 9.2-9.3 9.2z"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M20.5 11.6a8.4 8.4 0 0 1-12.3 7.5L3.5 20.5l1.4-4.5A8.4 8.4 0 1 1 20.5 11.6z"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M21.5 3.5 2.8 10.4l7 2.8m11.7-9.7L14.6 21l-4.8-7.8m11.7-9.7L9.8 13.2"/></svg>')


def esci_riquadro(r, e, faccia):
    """Esci dal riquadro: vedi in cima al file."""
    import ritaglio as rit
    import shutil
    if getattr(r, "sposta", 0) or getattr(r, "riq", None):
        print("NOTA: Esci dal riquadro va solo con il video a tutto schermo, lo salto")
        return
    n, da = len(r.corpo), e["da"]
    resta = "a" not in e
    a = min(e.get("a", r.D), r.D)
    esce = a - 0.5 if not resta else None
    # la persona ritagliata, fuori dall'inquadratura (che sarà ritagliata a scheda): sopra la scheda escono testa e mani
    p = rit.ritaglia(os.path.dirname(r.reel), max(da - 0.1, 0), a + 0.1, f"rit-{max(da - 0.1, 0):.2f}-{a + 0.1:.2f}")
    dest = os.path.join(r.assets, os.path.basename(p))
    if not os.path.exists(dest):
        shutil.copy2(p, dest)
    occhi, mento = faccia["occhi"], faccia["mento"]
    cima = r.cima_testa(dest, 0.3) or occhi - (mento - occhi) * 0.95
    testa = max(mento - cima, 200)
    T_loc = round(min(cima + testa * 0.5, mento - 40))     # il bordo alto della scheda: a metà testa (gli occhi più o meno)
    L_loc, R_loc, B_loc = 70, 1010, 1920
    # grandezza: la testa sta sotto i 250 px in alto, la scheda finisce sopra i 1460 (zona sicura di Instagram)
    k = min(0.8, (1460 - 250) / (B_loc - cima))
    ty = 250 - 960 - (cima - 960) * k
    sx = lambda x: 540 + (x - 540) * k
    sy = lambda y: 960 + (y - 960) * k + ty
    x0, x1, y0, y1 = sx(L_loc), sx(R_loc), sy(T_loc), sy(B_loc)
    rag = 44 / k
    clip_su = f"inset({T_loc}px {1080 - R_loc}px 0px {L_loc}px round {rag:.0f}px)"
    clip_giu = f"inset(0px 0px 0px 0px round 0px)"
    # sotto il bordo della scheda il ritaglio sfuma: fuori restano testa e mani alzate, non le spalle tagliate dritte
    sfuma = (f"-webkit-mask-image:linear-gradient(#000 {T_loc + 30}px,transparent {T_loc + 170}px);"
             f"mask-image:linear-gradient(#000 {T_loc + 30}px,transparent {T_loc + 170}px)")
    nome = e.get("nome", "").strip()
    icone = "".join(f'<i>{ic}</i>' for ic in ICONE_POST)
    if not getattr(r, "css_esci", False):
        r.css_esci = True
        r.corpo.append(
            "<style>.er-f{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:6;opacity:0;"
            "filter:blur(38px) brightness(.42) saturate(.9);transform:scale(1.12)}"
            ".er-o{position:absolute;z-index:6;opacity:0;box-shadow:0 30px 80px rgba(0,0,0,.55)}"
            ".er-p{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:9;opacity:0;"
            "transform-origin:540px 960px}"
            ".er-b{position:absolute;z-index:8;opacity:0;border:2px solid rgba(255,255,255,.28);pointer-events:none}"
            ".er-i{position:absolute;z-index:10;opacity:0;display:flex;flex-direction:column;gap:34px}"
            ".er-i i{display:block;width:62px;height:62px}"
            ".er-i svg{width:100%;height:100%;fill:none;stroke:#fff;stroke-width:1.9;stroke-linejoin:round;stroke-linecap:round;"
            "filter:drop-shadow(0 2px 6px rgba(0,0,0,.45))}"
            ".er-n{position:absolute;z-index:10;opacity:0;color:#fff;font:600 34px/1 Inter,system-ui,sans-serif;"
            "text-shadow:0 2px 8px rgba(0,0,0,.5)}</style>")
    r.corpo.append(
        f'<video id="er{n}f" class="er-f" src="assets/tagliato.mp4" muted playsinline data-start="{da:.3f}" '
        f'data-media-start="{da:.3f}" data-duration="{a - da:.3f}"></video>'
        f'<div id="er{n}o" class="er-o" style="left:{x0:.0f}px;top:{y0:.0f}px;width:{x1 - x0:.0f}px;height:{y1 - y0:.0f}px;border-radius:44px"></div>'
        f'<div id="er{n}b" class="er-b" style="left:{x0:.0f}px;top:{y0:.0f}px;width:{x1 - x0:.0f}px;height:{y1 - y0:.0f}px;border-radius:44px"></div>'
        f'<video id="er{n}p" class="er-p" src="assets/{os.path.basename(p)}" muted playsinline data-start="{max(da - 0.1, 0):.3f}" '
        f'data-media-start="0" data-duration="{a + 0.1 - max(da - 0.1, 0):.3f}" '
        f'style="{sfuma};transform:translateY({ty:.1f}px) scale({k:.4f})"></video>'
        f'<div id="er{n}i" class="er-i" style="left:{x1 - 96:.0f}px;top:{min(y0 + (y1 - y0) * 0.42, y1 - 330):.0f}px">{icone}</div>'
        + (f'<div id="er{n}n" class="er-n" style="left:{x0 + 40:.0f}px;top:{y1 - 80:.0f}px">{E(nome)}</div>' if nome else ""))
    entra = 0.6
    vai = f'scale:{k:.4f},y:{ty:.1f},clipPath:"{clip_su}"'
    T = r.tl.append
    T(f'tl.set("#cam",{{transformOrigin:"540px 960px",zIndex:7,clipPath:"{clip_giu}"}},{da:.3f});'
      f'tl.set("#er{n}f",{{opacity:1}},{da:.3f});'
      f'tl.fromTo("#cam",{{scale:1,x:0,y:0,clipPath:"{clip_giu}"}},{{{vai},duration:{entra},ease:"power3.inOut",immediateRender:false}},{da:.3f});'
      f'tl.fromTo("#er{n}p",{{scale:1,y:0,opacity:1}},{{scale:{k:.4f},y:{ty:.1f},opacity:1,duration:{entra},ease:"power3.inOut",immediateRender:false}},{da:.3f});'
      f'tl.fromTo(["#er{n}o","#er{n}b"],{{opacity:0}},{{opacity:1,duration:.25,immediateRender:false}},{da + entra - 0.2:.3f});'
      f'tl.fromTo("#er{n}i i",{{opacity:0,x:24}},{{opacity:1,x:0,duration:.3,ease:"power3.out",stagger:.08,immediateRender:false}},{da + entra - 0.1:.3f});'
      f'tl.set("#er{n}i",{{opacity:1}},{da + entra - 0.1:.3f});')
    if nome:
        T(f'tl.fromTo("#er{n}n",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.3,ease:"power3.out",immediateRender:false}},{da + entra:.3f});')
    if da < 0.05:   # gancio: la linea del tempo ferma a 0 non applica i set
        T(f'gsap.set("#er{n}f",{{opacity:1}});gsap.set("#er{n}p",{{opacity:1}});'
          f'gsap.set("#cam",{{transformOrigin:"540px 960px",zIndex:7}});')
    if not resta:
        T(f'tl.to(["#er{n}o","#er{n}b","#er{n}i"' + (f',"#er{n}n"' if nome else "") + f'],{{opacity:0,duration:.18}},{esce:.3f});'
          f'tl.to("#cam",{{scale:1,y:0,clipPath:"{clip_giu}",duration:.5,ease:"power3.inOut"}},{esce:.3f});'
          f'tl.to("#er{n}p",{{scale:1,y:0,duration:.5,ease:"power3.inOut"}},{esce:.3f});'
          f'tl.set(["#er{n}p","#er{n}f"],{{opacity:0}},{a:.3f});'
          f'tl.set("#cam",{{zIndex:5,clipPath:"none"}},{a:.3f});')


def luce_spenta(r, e, faccia):
    """Luce spenta: vedi in cima al file."""
    from PIL import ImageFont
    from grafica import GIALLO, si_legge
    from comune import STUDIO
    da, punto, a = e["da"], e.get("quando", e["da"] + 0.8), e["a"]
    punto = min(max(punto, da + 0.3), a - 0.4)
    sel = r.ritaglio(max(da - 0.1, 0), a + 0.1)
    r.font_extra("Anton-Regular.ttf")
    parola = e.get("parola", "").upper()
    n = len(r.camera)
    # dove va la parola: come in «Parola dietro di te», sopra la testa e la testa ne copre solo il fondo
    f = ImageFont.truetype(os.path.join(STUDIO, "font", "Anton-Regular.ttf"), 1000)
    largo = lambda caps: f.getlength(parola) * (caps / 0.86) / 1000 * 0.99
    cs = sorted((c for c in (faccia.get("campioni") or []) if punto - 0.3 <= c["t"] <= a + 0.3 and c.get("h")), key=lambda c: c["t"])
    if cs:
        m = cs[len(cs) // 2]
        cx, fronte, alt = m["x"] + m["l"] / 2, min(c["y"] for c in cs), m["h"]
    else:
        cx, alt = 540, faccia["mento"] - faccia["occhi"] + 120
        fronte = faccia["occhi"] - alt * 0.32
    testa = fronte - 0.36 * alt
    caps = 360
    while parola and largo(caps) > 960 and caps > 160:
        caps -= 8
    while caps > 160 and testa + 0.15 * caps - caps < 220:
        caps -= 8
    base = testa + 0.15 * caps
    cima = base - caps
    if cima < 220:
        cima, base = 220, 220 + caps
    larg = largo(caps) if parola else 0
    x = min(max(cx, 60 + larg / 2), 1020 - larg / 2)
    # il colore: quello del brand se si legge sulla stanza abbassata, se no il giallo caldo
    dietro = r.colore_dietro(punto, x - larg / 2, cima, x + larg / 2, base) or (60, 60, 60)
    scura = tuple(round(v * 0.46) for v in dietro)
    col = r.stile.get("colori", {})
    acc = next((c for c in (col.get("accento"), col.get("accento_luce")) if c and si_legge(c, scura)), GIALLO)
    if not getattr(r, "css_spenta", False):
        r.css_spenta = True
        r.corpo.append("<style>@font-face{font-family:'AntonL';src:url('assets/Anton-Regular.ttf')}"
                       ".ls-v{position:absolute;inset:0;z-index:1;opacity:0;pointer-events:none;"
                       "background:radial-gradient(90% 60% at 50% 42%,rgba(8,12,30,0) 45%,rgba(8,12,30,.55) 100%),"
                       "linear-gradient(rgba(8,12,30,0) 70%,rgba(8,12,30,.35))}"
                       ".ls-p{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;z-index:2;pointer-events:none;overflow:visible}</style>")
    r.camera.insert(0, f'<div class="ls-v" id="lv{n}"></div>')
    if parola:
        r.camera.insert(1, f'<svg class="ls-p" id="lp{n}" viewBox="0 0 1080 1920"><g id="lp{n}g">'
                           f'<text x="{x:.0f}" y="{base:.0f}" text-anchor="middle" font-family="AntonL" font-size="{caps / 0.86:.0f}" '
                           f'letter-spacing="-2" fill="{acc}" style="filter:drop-shadow(0 0 30px {acc}55)">{E(parola)}</text></g></svg>')
    scendi = min(0.8, max(punto - da, 0.3))
    buio = "brightness(.46) saturate(.82) hue-rotate(-6deg) contrast(1.04)"
    T = r.tl.append
    T(f'tl.set("{sel}",{{opacity:1}},{da:.3f});'
      f'tl.fromTo("#bg",{{filter:"brightness(1) saturate(1) hue-rotate(0deg) contrast(1)"}},{{filter:"{buio}",duration:{scendi:.2f},ease:"power2.inOut",immediateRender:false}},{da:.3f});'
      f'tl.fromTo("#lv{n}",{{opacity:0}},{{opacity:1,duration:{scendi:.2f},ease:"power2.inOut",immediateRender:false}},{da:.3f});'
      f'tl.fromTo("#cam",{{scale:1}},{{scale:1.055,duration:{a - da:.2f},ease:"none",immediateRender:false}},{da:.3f});')
    if parola:
        T(f'tl.set("#lp{n}",{{opacity:1}},{punto:.3f});'
          f'tl.fromTo("#lp{n}g",{{opacity:0,scale:1.12,filter:"blur(14px)",transformOrigin:"{x:.0f}px {base - caps / 2:.0f}px"}},'
          f'{{opacity:1,scale:1,filter:"blur(0px)",duration:.2,ease:"expo.out",immediateRender:false}},{punto:.3f});')
    T(f'tl.fromTo("#cam",{{x:0,y:0}},{{x:-6,y:9,duration:.06,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{punto:.3f});'
      f'tl.set("#bg",{{filter:"none"}},{a:.3f});tl.set(["#lv{n}"{"," + chr(34) + "#lp" + str(n) + chr(34) if parola else ""}],{{opacity:0}},{a:.3f});'
      f'tl.set("#cam",{{scale:1,x:0,y:0}},{a:.3f});tl.set("{sel}",{{opacity:0}},{a + 0.05:.3f});')
    r.flash(punto, 0.28)
    r.flash(a, 0.5, "#FFFFFF")


def vetro_rotto(r, e, faccia):
    """Vetro rotto: vedi in cima al file."""
    import json
    import random
    import subprocess
    import numpy as np
    from scipy.spatial import Delaunay
    from grafica import GIALLO, si_legge
    from comune import FFMPEG
    if getattr(r, "sposta", 0) or getattr(r, "riq", None):
        print("NOTA: Vetro rotto va solo con il video a tutto schermo, lo salto")
        return
    n, da = len(r.corpo), e["da"]
    colpo = min(max(e.get("colpo", da + 0.8), da + 0.4), r.D - 1.0)
    vetro = min(max(e.get("vetro", colpo + 0.45), colpo + 0.25), r.D - 0.9)
    rnd = random.Random(7 + int(da * 100))
    occhi, mento = faccia["occhi"], faccia["mento"]
    sin, des = faccia.get("sinistra", 300), faccia.get("destra", 780)
    cima = occhi - (mento - occhi) * 0.95
    cx = (sin + des) / 2
    hw = des - sin
    # le piastrelle, costruite attorno alla faccia: quella della faccia è intera
    x0, x1 = max(0, cx - hw * 0.8), min(1080, cx + hw * 0.8)
    x0 = 0 if x0 < 110 else x0
    x1 = 1080 if x1 > 970 else x1
    y0, y1 = max(0, cima - 40), min(1920, mento + 150)
    y0 = 0 if y0 < 110 else y0
    yb = y1 + (1920 - y1) * 0.48
    pezzi = [(x0, y0, x1, y1, 150)]   # (sinistra, alto, destra, basso, profondità)
    if y0 > 0:
        tx = 1080 * rnd.uniform(0.35, 0.5)
        pezzi += [(0, 0, tx, y0, -160), (tx, 0, 1080, y0, -60)]
    if x0 > 0:
        pezzi.append((0, y0, x0, y1, -110))
    if x1 < 1080:
        pezzi.append((x1, y0, 1080, y1, 30))
    if y1 < 1920:
        b1, b2 = 1080 * rnd.uniform(0.28, 0.38), 1080 * rnd.uniform(0.62, 0.72)
        pezzi += [(0, y1, b1, yb, 40), (b1, y1, b2, 1920, -200), (b2, y1, 1080, yb, -90),
                  (0, yb, b1, 1920, -240), (b2, yb, 1080, 1920, 10)]
    dur = f'data-start="{da:.3f}" data-media-start="{da:.3f}" data-duration="{vetro - da + 0.05:.3f}"'
    col = r.stile.get("colori", {})
    acc = next((c for c in (col.get("accento"), col.get("accento_luce")) if c and si_legge(c, (40, 40, 40))), GIALLO)
    if not getattr(r, "css_vetro", False):
        r.css_vetro = True
        r.corpo.append("<style>.vr-s{position:absolute;inset:0;z-index:20;opacity:0;background:#0b0b0d;perspective:1600px;overflow:hidden}"
                       ".vr-c{position:absolute;inset:0;transform-style:preserve-3d}"
                       ".vr-t{position:absolute;overflow:hidden;box-shadow:0 0 0 3px #0b0b0d,0 20px 50px rgba(0,0,0,.5)}"
                       ".vr-t video{position:absolute;width:1080px;height:1920px;object-fit:cover}"
                       ".vr-z{position:absolute;overflow:hidden;opacity:0;border:4px solid var(--a);border-radius:6px;"
                       "box-shadow:0 18px 40px rgba(0,0,0,.55)}"
                       ".vr-z video{position:absolute;object-fit:cover}"
                       ".vr-g{position:absolute;inset:0;z-index:21;opacity:0;perspective:1400px;pointer-events:none}"
                       ".vr-g i{position:absolute;inset:0;background-size:1080px 1920px}"
                       ".vr-k{position:absolute;inset:0;z-index:22;opacity:0;pointer-events:none}</style>")
    tess = "".join(f'<div class="vr-t" id="vr{n}t{j}" style="left:{a0:.0f}px;top:{b0:.0f}px;width:{a1 - a0:.0f}px;height:{b1_ - b0:.0f}px">'
                   f'<video src="assets/tagliato.mp4" muted playsinline style="left:{-a0:.0f}px;top:{-b0:.0f}px" {dur}></video></div>'
                   for j, (a0, b0, a1, b1_, _) in enumerate(pezzi))
    # il primo piano degli occhi: in alto, dal lato con più spazio; copre al massimo i capelli, mai la faccia
    zw, zh, zs = 380, 150, 1.15
    destra = (1080 - des) >= sin
    zx = 1080 - 90 - zw if destra else 60
    zy = max(230, cima - 140)
    ex, ey = cx - zw / zs / 2, occhi - zh / zs / 2
    zoom = (f'<div class="vr-z" id="vr{n}z" style="--a:{acc};left:{zx}px;top:{zy:.0f}px;width:{zw}px;height:{zh}px">'
            f'<video src="assets/tagliato.mp4" muted playsinline style="width:{1080 * zs:.0f}px;height:{1920 * zs:.0f}px;'
            f'left:{-ex * zs:.0f}px;top:{-ey * zs:.0f}px" {dur}></video></div>')
    r.corpo.append(f'<div class="vr-s" id="vr{n}"><div class="vr-c" id="vr{n}c">{tess}</div>{zoom}</div>')
    # le schegge: il fotogramma al momento del vetro, tagliato in triangoli attorno al punto dell'urto
    img = f"vetro-{n}.jpg"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{vetro:.3f}", "-i", os.path.join(r.assets, "tagliato.mp4"), "-frames:v", "1",
                    "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", "-q:v", "3",
                    os.path.join(r.assets, img)], check=True)
    ux, uy = cx, (occhi + mento) / 2 + 60
    pts = [(rnd.gauss(ux, 170), rnd.gauss(uy, 200)) for _ in range(12)]
    pts += [(rnd.uniform(0, 1080), rnd.uniform(0, 1920)) for _ in range(18)]
    pts = [(min(max(x, 0), 1080), min(max(y, 0), 1920)) for x, y in pts]
    pts += [(x, y) for x in (0, 1080) for y in (0, 480, 960, 1440, 1920)] + [(x, y) for y in (0, 1920) for x in (270, 540, 810)]
    P = np.array(pts)
    tri = Delaunay(P)
    schegge, linee, T = [], set(), r.tl.append
    g = f"vr{n}g"
    for j, s_ in enumerate(tri.simplices):
        v = P[s_]
        mx, my = v[:, 0].mean(), v[:, 1].mean()
        poli = ",".join(f"{x:.0f}px {y:.0f}px" for x, y in v)
        luce = rnd.uniform(0.82, 1.28)
        schegge.append(f'<i id="{g}{j}" style="background-image:url(assets/{img});clip-path:polygon({poli});'
                       f'transform-origin:{mx:.0f}px {my:.0f}px;filter:brightness({luce:.2f})"></i>')
        for a_, b_ in ((0, 1), (1, 2), (0, 2)):
            linee.add(tuple(sorted((tuple(np.round(v[a_])), tuple(np.round(v[b_]))))))
        dx, dy = mx - ux, my - uy
        d = max((dx * dx + dy * dy) ** 0.5, 1)
        via = rnd.uniform(420, 1100)
        t0 = vetro + min(d / 2600, 0.28)
        dd = rnd.uniform(0.75, 1.05)
        T(f'tl.to("#{g}{j}",{{x:{dx / d * via:.0f},z:{rnd.uniform(150, 650):.0f},rotation:{rnd.uniform(-260, 260):.0f},'
          f'rotationX:{rnd.uniform(-110, 110):.0f},rotationY:{rnd.uniform(-110, 110):.0f},duration:{dd:.2f},ease:"power2.out"}},{t0:.3f});'
          f'tl.to("#{g}{j}",{{y:{dy / d * via * 0.6 + rnd.uniform(500, 1000):.0f},duration:{dd:.2f},ease:"power2.in"}},{t0:.3f});'
          f'tl.to("#{g}{j}",{{opacity:0,duration:{dd * 0.45:.2f}}},{t0 + dd * 0.55:.3f});')
    crepe = "".join(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}"/>' for a, b in linee
                    if not ((a[0] == b[0] and a[0] in (0, 1080)) or (a[1] == b[1] and a[1] in (0, 1920))))
    r.corpo.append(f'<div class="vr-g" id="{g}">{"".join(schegge)}</div>'
                   f'<svg class="vr-k" id="vr{n}k" viewBox="0 0 1080 1920"><g stroke="#fff" stroke-width="2.4" stroke-opacity=".85" '
                   f'fill="none">{crepe}</g></svg>')
    # la camera tra le piastrelle, il primo piano, il colpo, poi tutto torna piatto e va in schegge
    piatto = vetro - 0.2
    T(f'tl.set("#vr{n}",{{opacity:1}},{da:.3f});'
      f'tl.fromTo("#vr{n}c",{{rotationY:-3,rotationX:2,scale:1,transformOrigin:"{cx:.0f}px {occhi:.0f}px"}},'
      f'{{rotationY:3.5,rotationX:-1.5,scale:1.04,duration:{piatto - da:.2f},ease:"sine.inOut",immediateRender:false}},{da:.3f});')
    for j, (a0, b0, a1, b1_, z) in enumerate(pezzi):
        T(f'tl.fromTo("#vr{n}t{j}",{{z:0,x:0,y:0}},{{z:{z * 1.9:.0f},x:{rnd.uniform(-30, 30):.0f},y:{rnd.uniform(-30, 30):.0f},duration:.45,'
          f'ease:"expo.out",immediateRender:false}},{da + 0.02 * j:.3f});'
          f'tl.to("#vr{n}t{j}",{{z:0,x:0,y:0,duration:.18,ease:"power3.in"}},{piatto:.3f});')
    T(f'tl.fromTo("#vr{n}z",{{opacity:0,scale:.6,x:{-60 if destra else 60},y:60}},{{opacity:1,scale:1,x:0,y:0,duration:.4,'
      f'ease:"back.out(1.6)",immediateRender:false}},{da + 0.25:.3f});'
      f'tl.to("#vr{n}z",{{opacity:0,scale:.85,duration:.16,ease:"power2.in"}},{piatto:.3f});'
      f'tl.fromTo("#vr{n}",{{x:0,y:0,scale:1}},{{x:-16,y:12,scale:1.06,duration:.07,yoyo:true,repeat:1,ease:"power2.out",'
      f'immediateRender:false}},{colpo:.3f});'
      f'tl.to("#vr{n}c",{{rotationY:0,rotationX:0,scale:1,duration:.18,ease:"power3.in"}},{piatto:.3f});'
      f'tl.set("#{g}",{{opacity:1}},{vetro - 0.03:.3f});tl.set("#vr{n}",{{opacity:0}},{vetro - 0.03:.3f});'
      f'tl.fromTo("#vr{n}k",{{opacity:0}},{{opacity:1,duration:.04,immediateRender:false}},{vetro - 0.06:.3f});'
      f'tl.set("#vr{n}k",{{opacity:0}},{vetro + 0.04:.3f});tl.set("#{g}",{{opacity:0}},{vetro + 1.4:.3f});')
    r.flash(vetro, 0.22, "#FFFFFF")
    r.nascondi.append((da, vetro + 0.3))


def parola_vetro(r, e, faccia):
    """Parola di vetro: vedi in cima al file."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
    from comune import STUDIO
    da = e["da"]
    a = e.get("a", da + 1.6)
    sel = r.ritaglio(max(da - 0.1, 0), a + 0.1)
    parola = e["parola"].upper()
    font = os.path.join(STUDIO, "font", "Anton-Regular.ttf")
    f = ImageFont.truetype(font, 1000)
    largo = lambda caps: f.getlength(parola) * (caps / 0.86) / 1000 * 1.0
    # dove va: come in «Parola dietro di te», sopra la testa e la testa ne copre solo il fondo
    cs = sorted((c for c in (faccia.get("campioni") or []) if da - 0.3 <= c["t"] <= a + 0.3 and c.get("h")), key=lambda c: c["t"])
    if cs:
        m = cs[len(cs) // 2]
        cx, fronte, alt = m["x"] + m["l"] / 2, min(c["y"] for c in cs), m["h"]
    else:
        cx, alt = 540, faccia["mento"] - faccia["occhi"] + 120
        fronte = faccia["occhi"] - alt * 0.32
    testa = fronte - 0.36 * alt
    caps = 360
    while largo(caps) > 960 and caps > 160:
        caps -= 8
    while caps > 160 and testa + 0.15 * caps - caps < 220:
        caps -= 8
    base = testa + 0.15 * caps
    if base - caps < 220:
        base = 220 + caps
    larg = largo(caps)
    x = min(max(cx, 60 + larg / 2), 1020 - larg / 2)
    # le lettere come immagini: forma, bordo e luce, ombra e riflesso sul muro
    n = len(r.camera)
    W, H = 1080, 1920
    forma = Image.new("L", (W, H), 0)
    ImageDraw.Draw(forma).text((x, base), parola, font=ImageFont.truetype(font, round(caps / 0.86)), fill=255, anchor="ms")
    Image.merge("RGBA", [forma.point(lambda v: 255)] * 3 + [forma]).save(os.path.join(r.assets, f"pv{n}-m.png"))
    fuori = forma.filter(ImageFilter.MaxFilter(5))
    dentro_ = forma.filter(ImageFilter.MinFilter(5))
    bordo = ImageChops.subtract(fuori, dentro_)
    luce = ImageChops.subtract(forma, ImageChops.offset(forma, 4, 5)).filter(ImageFilter.GaussianBlur(0.8))
    giu = ImageChops.subtract(forma, ImageChops.offset(forma, -5, -7)).filter(ImageFilter.GaussianBlur(1.5))
    strati = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    strati.alpha_composite(Image.merge("RGBA", [Image.new("L", (W, H), 12)] * 3 + [bordo.point(lambda v: v * 0.6)]))
    strati.alpha_composite(Image.merge("RGBA", [Image.new("L", (W, H), 8)] * 3 + [giu.point(lambda v: v * 0.45)]))
    strati.alpha_composite(Image.merge("RGBA", [Image.new("L", (W, H), 255)] * 3 + [luce.point(lambda v: v * 0.9)]))
    strati.save(os.path.join(r.assets, f"pv{n}-b.png"))
    ombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    om = ImageChops.offset(forma, 16, 24).filter(ImageFilter.GaussianBlur(16))
    ombra.alpha_composite(Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [om.point(lambda v: v * 0.4)]))
    cau = ImageChops.offset(forma, 8, 40).filter(ImageFilter.GaussianBlur(9))
    ombra.alpha_composite(Image.merge("RGBA", [Image.new("L", (W, H), 255), Image.new("L", (W, H), 246),
                                               Image.new("L", (W, H), 222), cau.point(lambda v: v * 0.22)]))
    ombra.save(os.path.join(r.assets, f"pv{n}-o.png"))
    cy = base - caps / 2
    vid = f'data-start="{da:.3f}" data-media-start="{da:.3f}" data-duration="{a - da + 0.05:.3f}"'
    r.camera.insert(0,
        f'<div id="pv{n}" style="position:absolute;inset:0;z-index:2;opacity:0;transform-origin:{x:.0f}px {cy:.0f}px">'
        f'<img src="assets/pv{n}-o.png" style="position:absolute;inset:0;width:1080px;height:1920px">'
        f'<div style="position:absolute;inset:0;-webkit-mask:url(assets/pv{n}-m.png) 0 0/1080px 1920px;'
        f'mask:url(assets/pv{n}-m.png) 0 0/1080px 1920px;overflow:hidden">'
        f'<video src="assets/tagliato.mp4" muted playsinline style="position:absolute;inset:0;width:1080px;height:1920px;'
        f'object-fit:cover;transform-origin:{x:.0f}px {cy:.0f}px;transform:translate(-14px,10px) scale(1.12);'
        f'filter:brightness(1.12) contrast(1.06) saturate(1.1)" {vid}></video>'
        f'<i style="position:absolute;inset:0;background:linear-gradient(170deg,rgba(255,255,255,.22),rgba(255,255,255,.04) 45%,'
        f'rgba(0,0,0,.14))"></i></div>'
        f'<img src="assets/pv{n}-b.png" style="position:absolute;inset:0;width:1080px;height:1920px"></div>')
    T = r.tl.append
    T(f'tl.set("{sel}",{{opacity:1}},{da:.3f});'
      f'tl.fromTo("#pv{n}",{{opacity:0,scale:1.06,filter:"blur(8px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.32,'
      f'ease:"expo.out",immediateRender:false}},{da:.3f});'
      f'tl.to("#pv{n}",{{opacity:0,scaleY:.86,filter:"blur(5px)",duration:.35,ease:"power2.in"}},{a - 0.35:.3f});'
      f'tl.set("{sel}",{{opacity:0}},{a:.3f});')


TIPI = {"colora": colora, "carosello": carosello, "tasti": tasti, "fumetto": fumetto, "cartello": cartello, "cartello_alto": cartello_alto, "due_tempi": due_tempi, "schermo_diviso": schermo_diviso, "esci_riquadro": esci_riquadro, "luce_spenta": luce_spenta, "vetro_rotto": vetro_rotto, "parola_vetro": parola_vetro}
