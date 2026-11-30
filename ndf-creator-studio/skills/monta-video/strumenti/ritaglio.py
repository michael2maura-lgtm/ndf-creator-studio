"""Ritaglio della persona: separa chi parla dallo sfondo, fotogramma per fotogramma. Serve agli effetti che mettono
qualcosa DIETRO la persona o la fanno uscire da una carta (adesivo, parola dietro la testa, clone, persona in basso).

    PY ritaglio.py <lavoro> [--da 12.5] [--a 18.0] [--duro] [--nome ritaglio]

Legge lavori/<lavoro>/tagliato.mp4 e scrive lavori/<lavoro>/<nome>.webm (1080x1920, con trasparenza, stessi
fotogrammi del tagliato a partire da --da) e controllo/<nome>.jpg (tre momenti ritagliati su un fondo a scacchi).
--duro  bordi pieni, senza mezze trasparenze (per mettere la persona su uno sfondo nuovo).

Modello: MODNet (licenza Apache 2.0, ~26 MB nella casa dello studio, modelli/), un fotogramma alla volta. Prima c'era
RobustVideoMatting, che ha la licenza GPL e andava a metà velocità (Michael, 2026-11-30: provato sullo stesso video,
qualità uguale). Circa mezzo secondo a fotogramma su un Mac M1, quindi un quarto d'ora per ogni minuto di video:
va lanciato in sottofondo, e solo sui pezzi che servono.
"""
import os
import subprocess
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comune import FFMPEG, MODELLI, cartella_lavoro, durata, girato  # noqa: E402

MODELLO = os.path.join(MODELLI, "modnet.onnx")
# versione fissata del file su Hugging Face, con la sua impronta: si usa solo se è proprio quello
URL = "https://huggingface.co/Xenova/modnet/resolve/fa2fa546052fba4c08921230a26cc69a333fca12/onnx/model.onnx"
SHA256 = "07c308cf0fc7e6e8b2065a12ed7fc07e1de8febb7dc7839d7b7f15dd66584df9"
W, H, FPS = 1080, 1920, 30
MW, MH = 512, 896   # la misura che vede il modello: 9:16 circa, multipli di 32
SEC_FOT = 0.5       # secondi a fotogramma su un Mac M1 (misurato il 2026-11-30): per dire quanto ci vuole


def giusto(p):
    import hashlib
    try:
        with open(p, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest() == SHA256
    except OSError:
        return False


def prepara_modello():
    if not giusto(MODELLO):
        os.makedirs(MODELLI, exist_ok=True)
        print("Scarico il modello del ritaglio (circa 26 MB, una volta sola)...", flush=True)
        subprocess.run(["curl", "-sfL", URL, "-o", MODELLO + ".parziale"], check=True)
        if not giusto(MODELLO + ".parziale"):
            os.remove(MODELLO + ".parziale")
            sys.exit("Il modello del ritaglio scaricato non è quello giusto: riprova più tardi.")
        os.replace(MODELLO + ".parziale", MODELLO)
    import onnxruntime as ort
    return ort.InferenceSession(MODELLO, providers=["CPUExecutionProvider"])


def alfa_di(sess, rgb):
    """La sagoma della persona (0-1, grande come il fotogramma) in un fotogramma RGB 1080x1920."""
    import numpy as np
    from PIL import Image
    piccola = np.asarray(Image.fromarray(rgb).resize((MW, MH), Image.BILINEAR), np.float32) / 255
    m = sess.run(None, {"input": ((piccola - 0.5) / 0.5).transpose(2, 0, 1)[None]})[0][0, 0]
    grande = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).resize((rgb.shape[1], rgb.shape[0]), Image.BILINEAR)
    return np.asarray(grande, np.float32) / 255


def pulisci(a, duro):
    """Toglie le macchie staccate dalla persona (un quadro, un riflesso) e i veli quasi trasparenti."""
    import numpy as np
    from scipy import ndimage
    pieno = a > 0.5
    etichette, n = ndimage.label(pieno)
    if n > 1:
        aree = ndimage.sum(pieno, etichette, range(1, n + 1))
        tieni = np.isin(etichette, 1 + np.flatnonzero(aree >= aree.max() * 0.15))
        a = a * ndimage.binary_dilation(tieni, iterations=12)
    a[a < 0.03] = 0
    if duro:
        a = np.clip((a - 0.15) / 0.7, 0, 1)
    return a


def ritaglia(cart, da, a, nome="ritaglio", duro=False):
    """Ritaglia i secondi da-a del tagliato del lavoro in <cart>/<nome>.webm. Se c'è già, non lo rifà."""
    import numpy as np
    sorgente = girato(cart)  # con il colore, se c'è: la persona ritagliata deve avere gli stessi colori del video
    uscita = os.path.join(cart, f"{nome}.webm")
    if os.path.exists(uscita) and os.path.getmtime(uscita) > os.path.getmtime(sorgente):
        return uscita
    n_fot = int(round((a - da) * FPS))
    sess = prepara_modello()
    print(f"Ritaglio {a - da:.1f} secondi ({n_fot} fotogrammi): circa {max(1, round(n_fot * SEC_FOT / 60))} minuti...", flush=True)
    leggi_v = subprocess.Popen([FFMPEG, "-v", "error", "-ss", f"{da:.3f}", "-i", sorgente, "-t", f"{a - da:.3f}",
                                "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}",
                                "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    scrivi_v = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                                 "-r", str(FPS), "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-crf", "28",
                                 "-b:v", "0", "-auto-alt-ref", "0", "-row-mt", "1", uscita], stdin=subprocess.PIPE)
    campioni, inizio = {}, time.time()
    quando = {int(n_fot * x) for x in (0.15, 0.5, 0.85)}
    for i in range(n_fot):
        buf = leggi_v.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        rgb = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        alfa = pulisci(alfa_di(sess, rgb), duro)
        rgba = np.dstack([rgb, (alfa * 255).astype(np.uint8)])
        scrivi_v.stdin.write(rgba.tobytes())
        if i in quando:
            campioni[i] = rgba.copy()
        if i % 60 == 59:
            resto = (time.time() - inizio) / (i + 1) * (n_fot - i - 1)
            print(f"  {i + 1}/{n_fot} fotogrammi, mancano circa {resto / 60:.0f} minuti", flush=True)
    leggi_v.stdout.close()
    scrivi_v.stdin.close()
    scrivi_v.wait()
    # foglio di controllo: il ritaglio su scacchi grigi, così si vedono buchi e aloni
    from PIL import Image
    yy, xx = np.indices((H, W))
    scacchi = (yy // 40 + xx // 40) % 2
    fondo = np.where(scacchi[..., None], 200, 120).astype(np.uint8).repeat(3, 2)
    fogli = []
    for i in sorted(campioni):
        c = campioni[i].astype(np.float32)
        al = c[..., 3:] / 255
        fogli.append(Image.fromarray((c[..., :3] * al + fondo * (1 - al)).astype(np.uint8)).resize((360, 640)))
    if fogli:
        foglio = Image.new("RGB", (360 * len(fogli), 640))
        for k, f in enumerate(fogli):
            foglio.paste(f, (360 * k, 0))
        os.makedirs(os.path.join(cart, "controllo"), exist_ok=True)
        foglio.save(os.path.join(cart, "controllo", f"{nome}.jpg"), quality=85)
    print(f"Ritaglio fatto in {(time.time() - inizio) / 60:.1f} minuti", flush=True)
    return uscita


def fotogramma(cart, t, duro=True):
    """Un solo fotogramma ritagliato al secondo t (per l'adesivo): immagine RGBA di PIL."""
    import numpy as np
    from PIL import Image
    sess = prepara_modello()
    r = subprocess.run([FFMPEG, "-v", "error", "-ss", f"{max(0.0, t):.3f}", "-i", girato(cart), "-frames:v", "1",
                        "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-f", "rawvideo",
                        "-pix_fmt", "rgb24", "-"], capture_output=True)
    rgb = np.frombuffer(r.stdout, np.uint8).reshape(-1, H, W, 3)[-1]
    alfa = pulisci(alfa_di(sess, rgb), duro)
    return Image.fromarray(np.dstack([rgb, (alfa * 255).astype(np.uint8)]), "RGBA")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    opz = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
    cart = cartella_lavoro(args[0])
    da = float(opz("--da", 0))
    a = float(opz("--a", durata(os.path.join(cart, "tagliato.mp4"))))
    print("FATTO", ritaglia(cart, da, a, opz("--nome", "ritaglio"), "--duro" in sys.argv))


if __name__ == "__main__":
    main()
