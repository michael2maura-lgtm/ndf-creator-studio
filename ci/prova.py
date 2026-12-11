#!/usr/bin/env python3
"""Il robot di prova dello studio: fa da solo, senza Claude, quello che fa un cliente nuovo.

  1. installa lo studio da zero con il programma di avvio (avvio.sh / avvio.ps1), poi i pezzi grandi (scarica.py)
     e il primo avvio (le due cartelle e il loro collegamento sulla Scrivania); poi il controllo silenzioso (veloce, niente da scaricare) e la riparazione
     di pezzi tolti apposta (musiche, icona, modello della faccia)
  2. prepara, taglia, trascrive e trova la faccia sul video di prova (la clip del telefono della pagina, già nello studio)
  3. monta un reel in Pulito e uno in Talking head con gli effetti accesi (la scritta dietro la testa, post-it, citazione)
  4. rifà il reel con gli effetti come su un computer con il disco quasi pieno (il modo "poco spazio" di rendi.py)
  5. copertina, consegna in "2 - Video finiti", controllo del video finito, controllo degli aggiornamenti
Ogni passo stampa una riga; alla fine RIUSCITO o FALLITO. Esce con 1 al primo passo che fallisce.
Solo libreria standard: gira con qualsiasi Python 3.

Uso:
  python3 ci/prova.py                       tutto, come un cliente nuovo (su GitHub o su un computer di prova)
  python3 ci/prova.py --senza-installa      niente installazione da zero: solo il controllo (che ripara e, per chi
                                            viene dalla versione di prima, fa il passaggio alla casa nuova)
  python3 ci/prova.py --studio <cartella>   prova un'altra copia dello studio (la cartella con .claude-plugin)
  python3 ci/prova.py --solo-reel           installazione e un solo reel Pulito (con --senza-installa: solo il reel)
  python3 ci/prova.py --dati-veri           usa le cartelle vere di un cliente (su GitHub: per la prova del passaggio
                                            dalla versione dei clienti, che teneva tutto in ~/.studio-video e Documenti)
  python3 ci/prova.py --passaggio <lavoro>  dopo il controllo, il lavoro fatto con la versione di prima deve esserci
Su GitHub (GITHUB_ACTIONS) la casa dello studio è quella vera, come per un cliente. Sul computer di Michael il robot
usa una casa e una cartella dati sue dentro ci/uscita (NDF_STUDIO_CASA, NDF_STUDIO_DATI): lo studio vero non si tocca.
"""
import json
import os
import platform
import shutil
import subprocess
import sys
import time

sys.dont_write_bytecode = True
WIN = platform.system() == "Windows"
QUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T0 = time.time()
ESITI = []


def opzione(nome, ripiego=None):
    return sys.argv[sys.argv.index(nome) + 1] if nome in sys.argv[:-1] else ripiego


PLUGIN = os.path.abspath(opzione("--studio", os.path.join(QUI, "ndf-creator-studio")))
STUDIO = os.path.join(PLUGIN, "skills", "monta-video")
STR = os.path.join(STUDIO, "strumenti")
NUOVO = os.path.exists(os.path.join(STR, "avvio.sh"))   # dalla 0.2: programma di avvio e casa nuova
USCITA = os.path.abspath(os.environ.get("PROVA_USCITA") or os.path.join(QUI, "ci", "uscita"))
SU_GITHUB = bool(os.environ.get("GITHUB_ACTIONS"))
AMBIENTE = dict(os.environ, PYTHONIOENCODING="utf-8", NDF_STUDIO_ICLOUD_FATTO="1")
if not SU_GITHUB:   # sul computer di Michael: mai la casa vera
    AMBIENTE.setdefault("NDF_STUDIO_CASA", os.path.join(os.path.dirname(USCITA), "casa-robot"))
    AMBIENTE["NDF_STUDIO_PROVA_SENZA_ICONA"] = "1"


def casa_nuova():
    if AMBIENTE.get("NDF_STUDIO_CASA"):
        return AMBIENTE["NDF_STUDIO_CASA"]
    if WIN:
        return os.path.join(os.path.expanduser("~"), ".NDFCreatorStudio")
    return os.path.join(os.path.expanduser("~"), "Library", "Application Support", "NDFCreatorStudio")


CASA = casa_nuova() if NUOVO else os.path.join(os.path.expanduser("~"), ".studio-video")
PY = os.path.join(CASA, "venv", "Scripts", "python.exe") if WIN else os.path.join(CASA, "venv", "bin", "python")
if "--dati-veri" in sys.argv:
    DATI = os.path.join(CASA, "dati") if NUOVO else os.path.join(os.path.expanduser("~"), "Documents", "NDFCreatorStudio")
    AMBIENTE.pop("NDF_STUDIO_DATI", None)
else:
    DATI = os.path.abspath(os.environ.get("NDF_STUDIO_DATI") or os.path.join(USCITA, "dati"))
    AMBIENTE["NDF_STUDIO_DATI"] = DATI
LAVORI = os.path.join(DATI, "lavori")

for _s in (sys.stdout, sys.stderr):   # la console di Windows non è utf-8
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass


def scrivi_riga(testo):
    print(testo, flush=True)


def passo(nome, cmd, deve=None, ambiente=None, tempo=3600):
    """Un passo: lo lancia, tiene l'uscita in USCITA/log, controlla codice e (se dato) una parola nell'uscita."""
    t = time.time()
    scrivi_riga(f"\n##### {nome}  [dopo {t - T0:.0f} s]")
    try:
        p = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env=ambiente or AMBIENTE, timeout=tempo)
        uscita, codice = (p.stdout or "") + (p.stderr or ""), p.returncode
    except subprocess.TimeoutExpired:
        uscita, codice = f"FERMO: più di {tempo} s", 124
    except OSError as e:
        uscita, codice = f"NON PARTE: {e}", 127
    os.makedirs(os.path.join(USCITA, "log"), exist_ok=True)
    pulito = "".join(c if c.isalnum() or c in "-_" else "-" for c in nome.replace(" ", "-"))   # Windows: niente : ( ) ecc.
    with open(os.path.join(USCITA, "log", f"{len(ESITI) + 1:02d}-{pulito}.txt"), "w", encoding="utf-8") as f:
        f.write(" ".join(str(c) for c in cmd) + "\n\n" + uscita)
    ok = codice == 0 and (deve is None or deve in uscita)
    scrivi_riga("\n".join(uscita.strip().splitlines()[-15:]))
    controlla(nome, ok, f"{time.time() - t:.0f} s" + ("" if ok else f", codice {codice}"
                                                        + (f", manca '{deve}'" if deve and deve not in uscita else "")))
    return uscita


def controlla(nome, ok, nota=""):
    ESITI.append((nome, ok, nota))
    scrivi_riga(f"{'OK    ' if ok else 'FALLITO'} {nome}{' · ' + nota if nota else ''}")
    if not ok:
        fine()


def fine():
    scrivi_riga("\n===== RIEPILOGO =====")
    for nome, ok, nota in ESITI:
        scrivi_riga(f"{'OK    ' if ok else 'FALLITO'} {nome}{' · ' + nota if nota else ''}")
    tutto = all(ok for _, ok, _ in ESITI)
    scrivi_riga(f"\n{'RIUSCITO' if tutto else 'FALLITO'} in {(time.time() - T0) / 60:.1f} minuti · studio "
                f"{versione()} · {platform.system()} {platform.machine()}")
    sys.exit(0 if tutto else 1)


def versione():
    try:
        with open(os.path.join(PLUGIN, ".claude-plugin", "plugin.json"), encoding="utf-8") as f:
            return json.load(f)["version"]
    except (OSError, ValueError, KeyError):
        return "?"


def strumento(nome, *args, **kw):
    return passo(kw.pop("titolo", nome), [PY, *(["-X", "utf8"] if WIN else []), os.path.join(STR, nome + ".py"), *args], **kw)


def leggi(percorso):
    with open(percorso, encoding="utf-8") as f:
        return json.load(f)


def durata(video):
    out = subprocess.run([PY, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import comune; "
                                    "print(comune.durata(sys.argv[2]))", STR, video],
                         capture_output=True, text=True, env=AMBIENTE).stdout.strip().splitlines()
    try:
        return float(out[-1])
    except (IndexError, ValueError):
        return 0.0


def ha_audio(video):
    r = subprocess.run([PY, "-c", "import sys, subprocess; sys.path.insert(0, sys.argv[1]); import comune; "
                                  "print(subprocess.run([comune.FFPROBE, '-v', 'error', '-select_streams', 'a', "
                                  "'-show_entries', 'stream=codec_name', '-of', 'csv=p=0', sys.argv[2]], "
                                  "capture_output=True, text=True).stdout.strip())", STR, video],
                       capture_output=True, text=True, env=AMBIENTE)
    return bool(r.stdout.strip())


def uv():
    nome = "uv.exe" if WIN else "uv"
    casa = os.path.expanduser("~")
    posti = [shutil.which("uv"), os.path.join(casa, ".local", "bin", nome), os.path.join(casa, ".cargo", "bin", nome)]
    trovato = next((p for p in posti if p and os.path.exists(p)), None)
    if not trovato:   # come dice il passo 0 di SKILL.md al cliente
        if WIN:
            # su GitHub il PowerShell 7 passa i suoi moduli al PowerShell di Windows, che non li carica: si tolgono
            amb = {k: v for k, v in AMBIENTE.items() if k.upper() != "PSMODULEPATH"}
            passo("installa uv", ["powershell", "-ExecutionPolicy", "ByPass", "-c",
                                  "irm https://astral.sh/uv/install.ps1 | iex"], ambiente=amb)
        else:
            passo("installa uv", ["sh", "-c", "curl -LsSf https://astral.sh/uv/install.sh | sh"])
        trovato = next((p for p in posti[1:] if p and os.path.exists(p)), None)
    controlla("uv c'è", bool(trovato))
    return trovato


def avvio(titolo, deve="PRONTO", tempo=5400):
    """Il programma di avvio, come lo lancia Claude nel Passo 0 di SKILL.md."""
    if WIN:
        # su GitHub il PowerShell 7 passa i suoi moduli al PowerShell di Windows, che non li carica: si tolgono
        amb = {k: v for k, v in AMBIENTE.items() if k.upper() != "PSMODULEPATH"}
        cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", os.path.join(STR, "avvio.ps1")]
    else:
        amb, cmd = AMBIENTE, ["sh", os.path.join(STR, "avvio.sh")]
    return passo(titolo, cmd + ["--senza-aggiornamenti"], deve=deve, ambiente=amb, tempo=tempo)


def mancanze(uscita):
    mancano = [r for r in uscita.splitlines() if r.startswith("STATO") and ": MANCA" in r]
    if mancano and "--tollera-mancanze" in sys.argv:   # la versione dei clienti, con i suoi difetti già noti
        scrivi_riga("AVVISO (versione vecchia): " + "; ".join(mancano))
    else:
        controlla("ogni pezzo installato", not mancano, "; ".join(mancano))


def installa():
    if not NUOVO:   # la versione dei clienti di prima (0.1.x): uv e installa.py
        mancanze(passo("installazione da zero (versione di prima)", [uv(), "run", "--python", "3.12", "--no-project",
                                                                     os.path.join(STR, "installa.py")],
                       deve="FINE", tempo=5400))
        return
    u = avvio("installazione da zero (programma di avvio)")
    mancanze(u)
    controlla("Python proprio dello studio (mai quello del computer)",
              os.path.exists(os.path.join(CASA, "python")), os.path.join(CASA, "python"))
    controlla("chiede il primo avvio", "primo avvio: DA FARE" in u)
    if os.path.exists(os.path.join(STUDIO, "regole", "primo-avvio.md")):
        controlla("dice quale scheda leggere per il primo avvio", "LEGGI: regole/primo-avvio.md" in u)
    controlla("dice quanti GB scaricare", "pezzi grandi: DA SCARICARE" in u and "GB" in u)
    strumento("scarica", titolo="pezzi grandi (in sottofondo per il cliente)", deve="STATO scarica: FATTO", tempo=5400)
    primo_avvio()
    t = time.time()
    vecchia = "--tollera-mancanze" in sys.argv   # la versione dei clienti di prima aspettava le musiche
    u = avvio("controllo silenzioso (seconda chat)", tempo=2400 if vecchia else 600)
    secondi = time.time() - t
    senza_musiche = "\n".join(r for r in u.splitlines() if not r.startswith("STATO musiche: IN CORSO"))
    veloce = secondi < 120 and "scarico" not in senza_musiche and "primo avvio" not in u and "pezzi grandi: OK" in u
    if vecchia and not veloce:
        scrivi_riga(f"AVVISO (versione vecchia): controllo silenzioso lento · {secondi:.0f} s")
    else:
        controlla("controllo silenzioso veloce, niente da scaricare",   # le musiche in sottofondo non fermano niente
                  veloce, f"{secondi:.0f} s")
    mancanze(u)
    if os.path.exists(os.path.join(STUDIO, "regole", "brand.md")) and not os.path.exists(os.path.join(DATI, "profilo.json")):
        controlla("dopo il primo avvio chiede il brand", "STATO brand: DA FARE" in u and "LEGGI: regole/brand.md" in u)
    ripara()


def primo_avvio():
    cartelle = [] if SU_GITHUB else ["--clip", os.path.join(USCITA, "1 - Clip da montare"),
                                     "--finiti", os.path.join(USCITA, "2 - Video finiti")]
    strumento("primo_avvio", "--senza-aprire", *cartelle, titolo="primo avvio: le due cartelle", deve="CARTELLE")
    conf = leggi(os.path.join(CASA, "config.json"))
    controlla("cartelle del cliente create", all(os.path.isdir(conf.get(k, "")) for k in ("clip", "finiti")),
              f"{conf.get('clip')} | {conf.get('finiti')}")
    if SU_GITHUB and os.path.exists(os.path.join(STR, "collegamento.py")):   # dalla 0.2.8; sul Mac di Michael no
        collegamento_scrivania(conf)


def collegamento_scrivania(conf):
    """Sulla Scrivania c'è il collegamento alle cartelle, e porta alla cartella vera che le contiene."""
    r = subprocess.run([PY, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import icona; print(icona.scrivania())",
                        STR], capture_output=True, text=True, env=AMBIENTE)
    link = os.path.join(r.stdout.strip(), "NDF Creator Studio - Video")
    sopra = os.path.dirname(conf.get("clip", ""))
    if WIN:
        link += ".lnk"
        t = subprocess.run(["powershell", "-NoProfile", "-Command",
                            f"(New-Object -ComObject WScript.Shell).CreateShortcut('{link}').TargetPath"],
                           capture_output=True, text=True).stdout.strip() if os.path.exists(link) else ""
    else:
        t = os.path.realpath(link) if os.path.islink(link) else ""
    controlla("collegamento alle cartelle sulla Scrivania", bool(t) and os.path.isdir(t)
              and os.path.normcase(os.path.realpath(t)) == os.path.normcase(os.path.realpath(sopra))
              and os.path.isdir(os.path.join(t, os.path.basename(conf.get("clip", "")))), f"{link} -> {t or 'manca'}")


def ripara():
    """Toglie apposta tre pezzi (una musica, l'icona, il modello della faccia): il controllo li deve rimettere."""
    musiche = os.path.join(DATI, "suoni", "musiche-libere")
    fine = time.time() + 1200   # prima finisce lo scarico in sottofondo del primo avvio (fino a 20 minuti)
    while os.path.exists(os.path.join(CASA, "musiche-in-corso")) and time.time() < fine:
        time.sleep(5)
    tolta = sorted(f for f in os.listdir(musiche) if f.endswith(".mp3"))[0] if os.path.isdir(musiche) else None
    if tolta:
        os.remove(os.path.join(musiche, tolta))
    faccia = os.path.join(CASA, "modelli", "face_detector.tflite")
    if os.path.exists(faccia):
        os.remove(faccia)
    icona = subprocess.run([PY, os.path.join(STR, "icona.py"), "--c-e"], env=AMBIENTE).returncode == 0 and SU_GITHUB
    if icona:   # solo su GitHub: sul computer di Michael l'icona vera non si tocca
        r = subprocess.run([PY, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import icona; print(icona.dove_sta())",
                            STR], capture_output=True, text=True, env=AMBIENTE)
        dove = r.stdout.strip()
        if dove and os.path.isdir(dove):
            shutil.rmtree(dove)
        elif dove and os.path.exists(dove):
            os.remove(dove)
    u = avvio("riparazione: tolti una musica, l'icona e il modello della faccia", tempo=1800)
    controlla("il controllo non aspetta le musiche (le scarica in sottofondo)",
              "STATO musiche: IN CORSO" in u or "STATO musiche: OK" in u)
    fine = time.time() + 1200   # le musiche arrivano in sottofondo: si aspetta fino a 20 minuti
    while tolta and not os.path.exists(os.path.join(musiche, tolta)) and time.time() < fine:
        time.sleep(5)
    if tolta and not os.path.exists(os.path.join(musiche, tolta)) and os.path.exists(os.path.join(CASA, "musiche-in-corso")):
        # il sito delle musiche (opengameart) a volte è lentissimo: lo scarico è partito ma non è finito in tempo
        scrivi_riga(f"AVVISO la musica tolta non è ancora tornata: lo scarico in sottofondo è ancora in corso ({tolta})")
    else:
        controlla("la musica tolta è tornata", bool(tolta) and os.path.exists(os.path.join(musiche, tolta)), tolta or "")
    if icona:
        controlla("l'icona tolta è tornata",
                  subprocess.run([PY, os.path.join(STR, "icona.py"), "--c-e"], env=AMBIENTE).returncode == 0)
        if WIN:   # l'icona deve puntare a un programma che c'è davvero (su un PC vero mancava pythonw.exe)
            r = subprocess.run([PY, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import icona; print(icona.dove_sta())",
                                STR], capture_output=True, text=True, env=AMBIENTE)
            lnk = r.stdout.strip()
            t = subprocess.run(["powershell", "-NoProfile", "-Command",
                                f"(New-Object -ComObject WScript.Shell).CreateShortcut('{lnk}').TargetPath"],
                               capture_output=True, text=True).stdout.strip() if lnk.endswith(".lnk") else ""
            controlla("l'icona apre un programma che c'è", bool(t) and os.path.exists(t), t or lnk)
    controlla("il controllo vede che manca un pezzo grande", "pezzi grandi: DA SCARICARE" in u)
    strumento("scarica", titolo="riscarica il pezzo grande tolto", deve="STATO scarica: FATTO", tempo=1800)
    controlla("il modello della faccia è tornato", os.path.exists(faccia))


def reel_pulito(nome):
    os.makedirs(LAVORI, exist_ok=True)
    os.makedirs(USCITA, exist_ok=True)
    clip = os.path.join(USCITA, "girato-di-prova.mp4")
    shutil.copyfile(os.path.join(STUDIO, "pagina", "telefono.mp4"), clip)
    if NUOVO:   # come un video allegato in chat: prima nella cartella delle clip
        u = strumento("clip_cliente", "metti", clip, titolo="video allegato messo tra le clip da montare", deve="MESSA")
        clip = [r for r in u.splitlines() if r.startswith("MESSA ")][-1][6:].strip()
        strumento("clip_cliente", "elenco", titolo="le clip da montare", deve=os.path.basename(clip))
    strumento("prepara", clip, nome, deve="SCELTE DEL CLIENTE", tempo=1800)
    cart = os.path.join(LAVORI, nome)
    frasi = leggi(os.path.join(cart, "parole_grezze.json"))
    parole = [p for fr in frasi for p in fr.get("parole", [])]
    controlla("la voce si sente (trascrizione)", len(parole) >= 20, f"{len(parole)} parole")
    fondo = leggi(os.path.join(cart, "sorgente.json"))["durata"] - 0.05
    da, a = max(0.0, parole[0]["da"] - 0.15), min(fondo, parole[-1]["a"] + 0.25)
    with open(os.path.join(cart, "tagli.json"), "w", encoding="utf-8") as f:
        json.dump([{"id": "tutto", "da": round(da, 2), "a": round(a, 2), "riga": "video di prova"}], f)
    strumento("taglia", nome, tempo=1800)
    strumento("parole", nome, tempo=1800)
    strumento("controlla_tagli", nome)
    strumento("controlla_audio", nome, deve="DA SISTEMARE")
    strumento("faccia", nome)
    f = leggi(os.path.join(cart, "faccia.json"))
    controlla("la faccia si trova", f.get("trovata", 0) >= 0.8, f"trovata {f.get('trovata', 0):.2f}")
    with open(os.path.join(cart, "piano.json"), "w", encoding="utf-8") as fp:
        json.dump({"stile": "pulito", "stile_chiesto": True, "musica": False}, fp)
    rendi(nome, "Pulito")


def rendi(nome, etichetta, poco_spazio=False):
    cart = os.path.join(LAVORI, nome)
    strumento("costruisci", nome, titolo=f"costruisci {etichetta}")
    prima = set(os.listdir(os.path.join(cart, "finale"))) if os.path.isdir(os.path.join(cart, "finale")) else set()
    amb = dict(AMBIENTE, NDF_STUDIO_PROVA_POCO_SPAZIO="1") if poco_spazio else None
    strumento("rendi", nome, titolo=f"rendi {etichetta}", ambiente=amb, tempo=3600)
    nuovi = sorted(x for x in set(os.listdir(os.path.join(cart, "finale"))) - prima if x.endswith(".mp4"))
    controlla(f"video {etichetta} uscito", bool(nuovi), ", ".join(nuovi))
    video = os.path.join(cart, "finale", nuovi[-1])
    dt, df = durata(os.path.join(cart, "tagliato.mp4")), durata(video)
    controlla(f"video {etichetta} intero", dt > 5 and 0.8 * dt <= df <= 1.1 * dt, f"{df:.1f} s (tagliato {dt:.1f} s)")
    controlla(f"video {etichetta} con l'audio", ha_audio(video))
    return video


def reel_effetti(nome, poco_spazio):
    """Talking head con gli effetti accesi nella pagina (le parole dietro la testa, post-it, citazione), sullo stesso
    video tagliato del reel Pulito (Michael, 2026-12-02)."""
    sorg, cart = os.path.join(LAVORI, "prova-pulito"), os.path.join(LAVORI, nome)
    if os.path.exists(cart):
        shutil.rmtree(cart)
    shutil.copytree(sorg, cart, ignore=shutil.ignore_patterns("finale", "reel", "controllo"))
    d = durata(os.path.join(cart, "tagliato.mp4"))
    with open(os.path.join(DATI, "scelte.json"), "w", encoding="utf-8") as f:   # come un cliente che accende l'effetto
        json.dump({"stile": "pulito", "effetti": ["scritte", "postit", "citazione"]}, f)
    piano = {"stile": "pulito", "musica": False, "colori": {"accento": "#E86530"},
             "elementi": [
                 {"tipo": "postit", "da": 0.0, "a": 2.3, "testo": "Lo studio, ogni giorno"},
                 # parole giganti DIETRO la persona (ritaglio): l'effetto che si bloccava con il disco pieno
                 {"tipo": "scritte", "da": 2.6, "a": 5.8, "frasi": [["IL ROBOT", 2.7], ["PROVA TUTTO", 3.9]]},
                 {"tipo": "citazione", "da": round(d * 0.4, 2), "a": round(d * 0.4 + 2.5, 2),
                  "testo": "Prova tutto, ogni volta", "autore": "il robot dello studio"},
                 {"tipo": "postit", "da": round(d * 0.7, 2), "a": round(d * 0.7 + 1.8, 2), "testo": "Fatto bene"}]}
    with open(os.path.join(cart, "piano.json"), "w", encoding="utf-8") as f:
        json.dump(piano, f, ensure_ascii=False)
    try:
        video = rendi(nome, "Talking head con effetti e disco quasi pieno" if poco_spazio else "Talking head con effetti",
                      poco_spazio)
    finally:   # il giro dopo del robot riparte senza effetti accesi (se no il reel Pulito si ferma su EFFETTI DIMENTICATI)
        os.remove(os.path.join(DATI, "scelte.json"))
    controlla("scritta dietro la testa fatta (ritaglio della persona)",
              any(x.startswith("rit-") and x.endswith(".webm") for x in os.listdir(cart)))
    return video


def dopo_aggiornamento():
    """La versione nuova su un computer che aveva quella di prima: il controllo fa il passaggio e ripara."""
    u = avvio("controllo dopo l'aggiornamento (passaggio alla casa nuova)", tempo=5400)
    mancanze(u)
    lavoro = opzione("--passaggio")
    if lavoro:
        controlla("i lavori di prima ci sono ancora", os.path.isdir(os.path.join(LAVORI, lavoro)),
                  os.path.join(LAVORI, lavoro))
        controlla("i modelli di prima spostati, non riscaricati", os.path.isdir(os.path.join(CASA, "modelli")))
    if "primo avvio: DA FARE" in u:
        primo_avvio()
    elif SU_GITHUB and os.path.exists(os.path.join(STR, "collegamento.py")):   # chi aveva già le cartelle: lo fa il controllo
        collegamento_scrivania(leggi(os.path.join(CASA, "config.json")))
    if "pezzi grandi: OK" not in u:
        strumento("scarica", titolo="pezzi grandi che mancano", deve="STATO scarica: FATTO", tempo=5400)


def schede():
    """Le istruzioni rimandano a schede in regole/ (in SKILL.md e nelle righe LEGGI degli strumenti): devono esserci
    tutte. Dalla 0.3.2, quando SKILL.md è diventato corto e il resto è andato nelle schede."""
    import re
    citate = set()
    for cartella in (STUDIO, os.path.join(STUDIO, "regole"), STR):
        for nome in os.listdir(cartella):
            if nome.endswith((".md", ".py")):
                with open(os.path.join(cartella, nome), encoding="utf-8") as f:
                    citate |= set(re.findall(r"regole/[a-z0-9-]+\.md", f.read()))
    mancano = sorted(c for c in citate if not os.path.exists(os.path.join(STUDIO, c)))
    controlla("le schede citate nelle istruzioni ci sono tutte", not mancano, f"{len(citate)} citate"
              + (", mancano: " + ", ".join(mancano) if mancano else ""))


def main():
    scrivi_riga(f"Robot di prova · studio {versione()} · {PLUGIN}\nCasa: {CASA}\nDati di prova: {DATI}")
    if os.path.exists(os.path.join(STUDIO, "regole", "scelte.md")):
        schede()
    if "--senza-installa" not in sys.argv:
        installa()
    elif NUOVO:
        dopo_aggiornamento()
    controlla("Python dello studio c'è", os.path.exists(PY), PY)
    reel_pulito("prova-pulito")
    if "--solo-reel" not in sys.argv:
        reel_effetti("prova-effetti", poco_spazio=False)
        reel_effetti("prova-poco-spazio", poco_spazio=True)
        strumento("copertina", "prova-pulito", "--titolo", "IL ROBOT *DI PROVA*")
        controlla("copertina fatta", os.path.exists(os.path.join(LAVORI, "prova-pulito", "finale", "prova-pulito-copertina.jpg")))
        ultimo = sorted(x for x in os.listdir(os.path.join(LAVORI, "prova-effetti", "finale")) if x.endswith(".mp4"))[-1]
        strumento("controlla_tagli", "prova-effetti", os.path.join(LAVORI, "prova-effetti", "finale", ultimo), "--telefono",
                  titolo="controllo del video finito")
        if NUOVO:
            consegna()
        strumento("aggiornamenti", titolo="controllo aggiornamenti (non deve rompersi)", tempo=300)
        if NUOVO:
            trova_claude()
        if NUOVO:
            pagina_stili()
        if WIN and SU_GITHUB:
            spostamento_windows()
    fine()


def trova_claude():
    """L'aggiornamento deve trovare il comando dei plugin anche dove l'app lo nasconde (11/12/2026: una cliente con
    l'app del Microsoft Store era ferma alla 0.1.66 perché claude.exe stava in AppData\\Local\\Claude-Data). Si rifanno
    per finta le cartelle dell'app, senza installare niente, e si guarda cosa trova aggiornamenti.py --trova."""
    import tempfile
    finto = tempfile.mkdtemp(prefix="trova-claude-")
    vuoto = {k: v for k, v in AMBIENTE.items() if k not in ("CLAUDE_CODE_EXECPATH",)}
    vuoto.update(PATH=os.path.dirname(PY), HOME=finto, USERPROFILE=finto,
                 APPDATA=os.path.join(finto, "Roaming"), LOCALAPPDATA=os.path.join(finto, "Local"))

    def finto_file(*pezzi):
        f = os.path.join(finto, *pezzi)
        os.makedirs(os.path.dirname(f), exist_ok=True)
        with open(f, "w") as g:
            g.write("finto")
        return f

    cmd = [PY, *(["-X", "utf8"] if WIN else []), os.path.join(STR, "aggiornamenti.py"), "--trova"]
    passo("aggiornamento: senza Claude dice NESSUNO", cmd, deve="NESSUNO", ambiente=vuoto, tempo=120)
    if WIN:
        dove = finto_file("Local", "Claude-Data", "claude_pzs8sxrjxfjjc", "claude-code", "2.1.341", "e781a361fa48", "claude.exe")
    else:
        dove = finto_file("Library", "Application Support", "Claude", "claude-code-fixed", "a", "claude.app", "Contents", "MacOS", "claude")
    passo("aggiornamento: trova Claude nelle cartelle dell'app", cmd, deve=f"TROVATO {dove}", ambiente=vuoto, tempo=120)
    etichetta = finto_file("altrove", "claude.exe" if WIN else "claude")
    passo("aggiornamento: trova Claude dall'etichetta CLAUDE_CODE_EXECPATH", cmd, deve=f"TROVATO {etichetta}",
          ambiente=dict(vuoto, CLAUDE_CODE_EXECPATH=etichetta), tempo=120)
    shutil.rmtree(finto, ignore_errors=True)


def spostamento_windows():
    """Chi aveva la 0.2.0-0.2.5 su Windows ha la casa in AppData\\Local: avvio.ps1 la deve spostare nella cartella
    utente (.NDFCreatorStudio), rifare l'ambiente e lasciare lavori, modelli e scelte dove sono."""
    vecchia = os.path.join(os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), "AppData", "Local"),
                           "NDFCreatorStudio")
    # le musiche in sottofondo usano il Python della casa: su Windows un file in uso non si sposta
    subprocess.run(["powershell", "-NoProfile", "-Command",
                    "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*musiche.py*' } | "
                    "ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"], check=False)
    time.sleep(3)
    shutil.move(CASA, vecchia)
    u = avvio("casa vecchia in AppData spostata da sola", tempo=3600)
    controlla("la casa è nella cartella utente", os.path.isdir(os.path.join(CASA, "python")) and not os.path.exists(vecchia),
              CASA)
    controlla("i lavori sono rimasti", os.path.isdir(os.path.join(DATI, "lavori", "prova-pulito")) if DATI.startswith(CASA)
              else True)
    controlla("il passaggio non riscarica i pezzi grandi", "pezzi grandi: OK" in u)
    mancanze(u)


def pagina_stili():
    """La pagina degli stili come la apre il cliente: ogni stile pronto deve avere la sua anteprima video, e il video
    deve arrivare davvero (dalla 0.2.2 le anteprime non stanno nel programma: la pagina le cerca o le scarica)."""
    import urllib.request
    scrivi_riga(f"\n##### pagina degli stili  [dopo {time.time() - T0:.0f} s]")
    p = subprocess.Popen([PY, *(["-X", "utf8"] if WIN else []), os.path.join(STR, "scegli.py"), "--non-aprire", "--resta"],
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                         errors="replace", env=AMBIENTE)
    try:
        url, fino = "", time.time() + 120
        while time.time() < fino and not url:
            riga = p.stdout.readline()
            if not riga and p.poll() is not None:
                break
            if "PAGINA PRONTA" in riga:
                url = riga.split("PAGINA PRONTA", 1)[1].strip()
        controlla("la pagina degli stili parte", bool(url), url)
        if not url:
            return
        with urllib.request.urlopen(url + "dati", timeout=120) as r:
            dati = json.load(r)
        pronti = [st for st in dati.get("stili", []) if not st.get("mio")]
        senza = [st["chiave"] for st in pronti if not st.get("anteprima")]
        controlla("ogni stile pronto ha l'anteprima", bool(pronti) and not senza,
                  f"{len(pronti)} stili" + (", senza: " + ", ".join(senza) if senza else ""))
        for st in pronti[:2]:
            with urllib.request.urlopen(url + "file/anteprima-" + st["chiave"], timeout=300) as r:
                byte = len(r.read())
            controlla(f"il video dell'anteprima {st['chiave']} arriva", byte > 100000, f"{byte // 1000} KB")
        corpo = json.dumps({"stile": pronti[0]["chiave"] if pronti else None}).encode()
        try:   # il Salva della pagina (nella 0.3.0 rispondeva vuoto se la cartella dei dati non c'era ancora)
            with urllib.request.urlopen(urllib.request.Request(url + "salva", data=corpo, method="POST",
                                                               headers={"Content-Type": "application/json"}), timeout=60) as r:
                salvato = r.status == 200
        except Exception:
            salvato = False
        controlla("il Salva della pagina funziona", salvato)
    finally:
        p.kill()
    pagina_staccata()


def pagina_staccata():
    """Come la lancia Claude (senza --resta): la pagina deve restare accesa anche quando Claude chiude il processo."""
    import urllib.request
    scrivi_riga(f"\n##### pagina staccata da Claude  [dopo {time.time() - T0:.0f} s]")
    p = subprocess.Popen([PY, *(["-X", "utf8"] if WIN else []), os.path.join(STR, "scegli.py"), "--non-aprire"],
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                         errors="replace", env=AMBIENTE)
    url, fino = "", time.time() + 180
    while time.time() < fino and not url:
        riga = p.stdout.readline()
        if not riga and p.poll() is not None:
            break
        if "PAGINA PRONTA" in riga:
            url = riga.split("PAGINA PRONTA", 1)[1].strip()
    controlla("la pagina staccata parte", bool(url), url)
    p.kill()
    p.wait()
    if not url:
        return
    time.sleep(3)
    try:
        with urllib.request.urlopen(url + "chi", timeout=10) as r:
            viva = bool(json.load(r).get("studio"))
    except Exception:
        viva = False
    controlla("la pagina resta accesa dopo che Claude chiude", viva)
    try:
        urllib.request.urlopen(urllib.request.Request(url + "spegni", data=b"{}", method="POST"), timeout=10).read()
    except Exception:
        pass


def consegna():
    conf = leggi(os.path.join(CASA, "config.json"))
    for giro in (1, 2):   # la seconda volta la versione di prima va in "Versioni vecchie"
        strumento("clip_cliente", "consegna", "prova-pulito", titolo=f"consegna in 2 - Video finiti ({giro})",
                  deve="CONSEGNATO")
    finiti = conf["finiti"]
    controlla("video e copertina insieme nei video finiti",
              all(os.path.exists(os.path.join(finiti, f)) for f in ("prova-pulito.mp4", "prova-pulito - copertina.jpg")))
    controlla("la versione di prima in Versioni vecchie",
              len(os.listdir(os.path.join(finiti, "Versioni vecchie"))) >= 1)
    controlla("la clip montata spostata in Già montate",
              os.path.isdir(os.path.join(conf["clip"], "Già montate")) and
              not [f for f in os.listdir(conf["clip"]) if f.endswith(".mp4")])


if __name__ == "__main__":
    main()
