"""VSL: la cartella dei materiali del cliente. È "VSL" dentro "1 - Clip da montare" (cartelle.cartella_vsl()):
la crea l'installazione, così il cliente ce l'ha già e sa dove mettere il girato della VSL e i materiali
(Michael, 07/12/2026; prima era "<nome VSL> - materiali", creata solo alla richiesta).

Uso:  PY strumenti/vsl_materiali.py "<nome VSL>"             apre la cartella VSL sullo schermo (la crea se manca)
      PY strumenti/vsl_materiali.py "<nome VSL>" --guarda    (dopo "fatto") elenca cosa c'è dentro, diviso per tipo
      PY strumenti/vsl_materiali.py "<nome VSL>" --archivia  (VSL consegnata) sposta tutto in "VSL/Già usati/<nome VSL>",
                                                             così la volta dopo la cartella è vuota

Stampa la riga da dire al cliente, con dove si trova in parole semplici.
"""
import os
import platform
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cartelle import cartella_clip, cartella_vsl  # noqa: E402

TIPI = {"foto": (".jpg", ".jpeg", ".png", ".heic", ".webp"), "video": (".mp4", ".mov", ".m4v"),
        "musica": (".mp3", ".wav", ".m4a"), "documenti": (".pdf", ".txt", ".docx")}
USATI = "Già usati"


def apri(percorso):
    """La apre sullo schermo: Finder sul Mac, Esplora file su Windows."""
    try:
        if platform.system() == "Windows":
            os.startfile(percorso)  # noqa: S606
        elif platform.system() == "Darwin":
            subprocess.run(["open", percorso], check=False)
        else:
            subprocess.run(["xdg-open", percorso], check=False)
    except OSError:
        pass


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    nome = sys.argv[1].strip()
    c = cartella_vsl()
    dove = f"NDF Creator Studio → {os.path.basename(cartella_clip().rstrip(os.sep))} → VSL"
    if "--guarda" in sys.argv:
        if not os.path.isdir(c):
            sys.exit(f"La cartella non c'è ancora: {c}")
        trovati = {k: [] for k in TIPI}
        altri = []
        for radice, cartelle, file in os.walk(c):
            cartelle[:] = [x for x in cartelle if x != USATI]   # i materiali delle VSL già fatte non si guardano
            for f in sorted(file):
                if f.startswith("."):
                    continue
                k = next((k for k, est in TIPI.items() if f.lower().endswith(est)), None)
                (trovati[k] if k else altri).append(os.path.relpath(os.path.join(radice, f), c))
        for k, lista in trovati.items():
            print(f"{k.upper()} ({len(lista)}): " + (", ".join(lista) if lista else "nessuno"))
        if altri:
            print(f"ALTRO ({len(altri)}): " + ", ".join(altri))
        print(f"CARTELLA {c}")
        return
    if "--archivia" in sys.argv:
        dest = os.path.join(c, USATI, nome)
        spostati = 0
        for x in os.listdir(c) if os.path.isdir(c) else []:
            if x == USATI or x.startswith("."):
                continue
            os.makedirs(dest, exist_ok=True)
            shutil.move(os.path.join(c, x), os.path.join(dest, x))
            spostati += 1
        print(f"ARCHIVIATI {spostati} in {dest}")
        return
    os.makedirs(c, exist_ok=True)
    apri(c)
    print(f"CARTELLA {c}")
    print("Ti ho aperto la cartella VSL: mettici il video della VSL (se non l'hai già messo) e tutto quello che vuoi "
          "far vedere: foto delle tue clienti, chat, testimonianze, foto o video del prodotto, la tua musica se ne hai "
          f"una. Anche niente va bene. Quando hai finito scrivi \"fatto\". La trovi in {dove}.")


if __name__ == "__main__":
    main()
