# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Segnalazioni allo sviluppatore.

Primo livello (bug e suggerimenti): un testo con le informazioni tecniche (versione, sistema, impostazioni, ultimi
errori del programma), ripulito da nomi e percorsi, che la persona vede per intero e poi apre su GitHub, manda per
email o copia. Non contiene dati delle partite. Il gioco non invia niente da solo.

Secondo livello (dati di una partita, solo quando lo sviluppatore li chiede): un archivio .zip con i file di una
partita, pseudonimizzato (codice casuale al posto del nome, tempi relativi all'inizio al posto di date e ore, niente
note, niente rapporti con nome e data). Si crea solo dopo il consenso esplicito; la persona lo manda per email."""
import csv
import getpass
import io
import json
import platform
import re
import secrets
import sys
import urllib.parse
import zipfile
from datetime import datetime
from pathlib import Path

from . import __version__, config

DEPOSITO = "https://github.com/ryokan-game/ryokan"
EMAIL = "ryokan@spaceof.info"
VERSIONE_INFORMATIVA = "1.0"
MAX_URL = 7000                  # GitHub rifiuta indirizzi troppo lunghi: il testo si accorcia
IMPOSTAZIONI_UTILI = ("lingua", "manche", "manche_minuti", "riposo_s", "difficolta", "compito", "rete_hz",
                      "respiro_minuti", "respiro_guidato", "musica", "suoni_ambiente", "schermo_intero",
                      "sviluppatore", "tipo_elettrodi", "non_montati", "pinza")
_UNIX_MIN, _UNIX_MAX = 1.4e9, 2.6e9          # numeri che sono ore Unix (secondi dal 1970): anni 2014-2052


# ------------------------------------------------------------------ pulizia
def _da_togliere(imp):
    """Parole che non devono uscire: nomi delle persone del gioco, nome dell'account del computer, cartella personale."""
    parole = set()
    try:
        parole.add(getpass.getuser())
    except Exception:
        pass
    try:
        d = json.load(open(config.file_utenti(imp), encoding="utf-8"))
        nomi = d.get("utenti", d) if isinstance(d, dict) else d
        for n in (nomi.keys() if isinstance(nomi, dict) else nomi):
            if isinstance(n, str):
                parole.add(n)
            elif isinstance(n, dict) and n.get("nome"):
                parole.add(n["nome"])
    except Exception:
        pass
    return {p for p in parole if p and len(p) >= 2}


def ripulisci(testo, imp):
    """Toglie percorsi delle cartelle personali, nomi, indirizzi email."""
    s = str(testo)
    for casa in {str(Path.home()), str(Path.home()).replace("\\", "/")}:
        s = s.replace(casa, "~")
    s = re.sub(r"[A-Za-z]:\\Users\\[^\\\s\"']+", r"C:\\Users\\…", s)
    s = re.sub(r"/(home|Users)/[^/\s\"']+", r"/\1/…", s)
    s = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "…@…", s)
    for p in sorted(_da_togliere(imp), key=len, reverse=True):
        s = re.sub(r"(?<!\w)" + re.escape(p) + r"(?!\w)", "…", s, flags=re.IGNORECASE)
    return s


# ------------------------------------------------------------------ primo livello
def ultimi_errori(imp, n=3, max_righe=40):
    """Gli ultimi errori del programma (errori.log nella cartella delle impostazioni), ripuliti."""
    p = config.cartella_utente_sistema() / "errori.log"
    try:
        blocchi = open(p, encoding="utf-8", errors="replace").read().split("\n--- ")
    except Exception:
        return ""
    blocchi = [b.strip() for b in blocchi if b.strip()][-n:]
    righe = []
    for b in blocchi:
        righe += b.splitlines()[-max_righe:]
        righe.append("")
    return ripulisci("\n".join(righe).strip(), imp)


def informazioni(app):
    """Le informazioni tecniche della segnalazione, come righe «chiave: valore»."""
    imp = app.imp
    try:
        schermo = f"{app.schermo_vero[0]}×{app.schermo_vero[1]}"
    except Exception:
        schermo = "?"
    righe = [("Ryōkan", __version__),
             ("System", f"{platform.system()} {platform.release()} ({platform.machine()})"),
             ("Python", sys.version.split()[0]),
             ("Screen", schermo)]
    try:
        from importlib.metadata import version
        righe.append(("BrainFlow", version("brainflow")))
    except Exception:
        righe.append(("BrainFlow", "-"))
    for k in IMPOSTAZIONI_UTILI:
        try:
            v = imp.get(k) if hasattr(imp, "get") else imp[k]
        except Exception:
            v = None
        if v is not None:
            righe.append((k, ripulisci(v, imp)))
    return righe


def corpo(tipo, app, errori=True, formato="testo"):
    """Il testo della segnalazione. formato «testo»: testo semplice per anteprima, email, file e appunti;
    «markdown»: lo stesso per GitHub; «tecnico»: solo la parte tecnica, per il campo del modulo di GitHub."""
    info = "\n".join(f"- {k}: {v}" for k, v in informazioni(app))
    err = ultimi_errori(app.imp) if errori else ""
    md = formato != "testo"
    if formato == "tecnico":
        return "\n".join([info] + (["", "```", err, "```"] if err else []))
    from .lingua import attuale, t
    inglese = json.load(open(Path(__file__).parent / "testi" / "en.json", encoding="utf-8"))

    def due(chiave):
        """Nella lingua del gioco e in inglese, perche' lo sviluppatore legga sempre; solo inglese se e' quella."""
        en = inglese.get(chiave, chiave)
        return en if attuale() == "en" else f"{t(chiave)} / {en}"

    def tit(chiave):
        s = due(chiave)
        return f"### {s}" if md else f"{s}\n" + "-" * min(len(s), 60)
    if tipo == "problema":
        h1, h2 = "seg_h_successo", "seg_h_aspettavi"
    else:
        h1, h2 = "seg_h_idea", "seg_h_utile"
    parti = [tit(h1), "", "", "", tit(h2), "", "", "", tit("seg_h_tecniche"), "", info]
    if err:
        parti += ["", tit("seg_h_errori"), ""]
        parti += ["```", err, "```"] if md else [err]
    parti += ["", due("seg_h_nessun_dato")]
    return "\n".join(parti)


def url_github(tipo, titolo, tecnico, completo):
    """Indirizzo di una nuova Issue su GitHub già compilata. Con i moduli del deposito si riempie il campo
    «tecnico»; se il modulo non c'è, GitHub usa «body» con il testo completo. I testi si accorciano se serve."""
    modello = "1-problema.yml" if tipo == "problema" else "2-suggerimento.yml"
    base = f"{DEPOSITO}/issues/new?"
    q = {"template": modello, "title": titolo, "tecnico": tecnico, "body": completo}
    u = base + urllib.parse.urlencode(q)
    while len(u) > MAX_URL and len(q["tecnico"]) + len(q["body"]) > 400:
        q["tecnico"] = q["tecnico"][: int(len(q["tecnico"]) * 0.8)] + "\n…"
        q["body"] = q["body"][: int(len(q["body"]) * 0.8)] + "\n…"
        u = base + urllib.parse.urlencode(q)
    return u


def copia(testo):
    """Copia il testo negli appunti del sistema. Restituisce True se ci riesce."""
    try:
        import pygame
        if not pygame.scrap.get_init():
            pygame.scrap.init()
        pygame.scrap.put_text(testo)
        return True
    except Exception:
        pass
    try:
        import tkinter
        r = tkinter.Tk()
        r.withdraw()
        r.clipboard_clear()
        r.clipboard_append(testo)
        r.update()
        r.destroy()
        return True
    except Exception:
        return False


def url_email(oggetto, testo):
    u = f"mailto:{EMAIL}?" + urllib.parse.urlencode({"subject": oggetto, "body": testo},
                                                     quote_via=urllib.parse.quote)
    return u[:MAX_URL]


def salva_testo(imp, testo):
    """Salva il testo in un file nella cartella delle segnalazioni e ne restituisce il percorso."""
    cart = Path(imp.dati) / "segnalazioni"
    cart.mkdir(parents=True, exist_ok=True)
    p = cart / f"segnalazione_{datetime.now():%Y%m%d_%H%M%S}.txt"
    p.write_text(testo, encoding="utf-8")
    return p


# ------------------------------------------------------------------ secondo livello
def _sposta_tempi(x, t0, togli):
    """JSON: ore Unix → secondi dall'inizio; date e ore scritte → tolte; chiavi personali → tolte."""
    if isinstance(x, dict):
        out = {}
        for k, v in x.items():
            if k in togli:
                continue
            out[k] = _sposta_tempi(v, t0, togli)
        return out
    if isinstance(x, list):
        return [_sposta_tempi(v, t0, togli) for v in x]
    if isinstance(x, (int, float)) and not isinstance(x, bool) and _UNIX_MIN < x < _UNIX_MAX:
        return round(x - t0, 3)
    if isinstance(x, str):
        if re.match(r"^\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2}(\.\d+)?)?)?", x):
            return "[data tolta]"
        x = re.sub(r"\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2})?)?|(?<![\d.])\d{1,2}[/.]\d{1,2}[/.]\d{2,4}(?![\d.])( \d{1,2}:\d{2})?",
                   "[data tolta]", x)
        if re.search(r"[\\/]", x) and (":" in x or x.startswith("/") or x.startswith("~")):
            return Path(x.replace("\\", "/")).name
    return x


CHIAVI_PERSONALI = ("nota", "utente", "nome", "persona", "giocatore", "cartella", "percorso", "file",
                    "inizio", "fine", "quando", "data", "ora", "riassunto_rapporto")


def _csv_tempi_relativi(testo, t0):
    """CSV: le colonne con ore Unix diventano secondi dall'inizio (con o senza riga d'intestazione)."""
    righe = list(csv.reader(io.StringIO(testo)))
    if not righe:
        return testo
    def unix(v):
        try:
            return _UNIX_MIN < float(v) < _UNIX_MAX
        except ValueError:
            return False
    prima = next((r for r in righe if r and all(_numero(c) for c in r)), None)
    if prima is None:
        return testo
    colonne = [i for i, c in enumerate(prima) if unix(c)]
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    for r in righe:
        r = list(r)
        for i in colonne:
            if i < len(r) and _numero(r[i]):
                r[i] = f"{float(r[i]) - t0:.3f}"
        w.writerow(r)
    return out.getvalue()


def _numero(c):
    try:
        float(c)
        return True
    except ValueError:
        return False


def file_della_partita(file_json):
    """I file di una partita da mettere nell'archivio: JSON e CSV, non i rapporti (che hanno nome e data)."""
    base = str(file_json)[:-5]
    p = Path(base)
    return [f for f in sorted(p.parent.glob(p.name + "*"))
            if f.suffix.lower() in (".json", ".csv") and "_rapporto" not in f.name]


def prepara_archivio(imp, file_json, gioco):
    """Crea l'archivio pseudonimizzato di una partita in <dati>/segnalazioni e ne restituisce (percorso, codice)."""
    codice = secrets.token_hex(4)
    d = json.load(open(file_json, encoding="utf-8"))
    t0 = None
    try:
        t0 = datetime.fromisoformat(d.get("inizio")).timestamp()
    except Exception:
        pass
    if t0 is None:
        tt = [m.get("tempo_unix") for m in d.get("marcatori") or [] if m.get("tempo_unix")]
        t0 = min(tt) if tt else Path(file_json).stat().st_mtime
    togli = set(CHIAVI_PERSONALI)
    nomi = _da_togliere(imp)
    cart = Path(imp.dati) / "segnalazioni"
    cart.mkdir(parents=True, exist_ok=True)
    dest = cart / f"ryokan_{gioco}_{codice}.zip"
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for i, f in enumerate(file_della_partita(file_json)):
            nome = f.name.replace(Path(str(file_json)[:-5]).name, f"{gioco}_{codice}")
            if f.suffix.lower() == ".json":
                dd = _sposta_tempi(json.load(open(f, encoding="utf-8")), t0, togli)
                testo = json.dumps(dd, ensure_ascii=False, indent=1,
                                   default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
            else:
                testo = _csv_tempi_relativi(open(f, encoding="utf-8", errors="replace").read(), t0)
            for n in sorted(nomi, key=len, reverse=True):
                testo = re.sub(r"(?<!\w)" + re.escape(n) + r"(?!\w)", "…", testo)
            z.writestr(nome, testo)
        z.writestr("LEGGIMI.txt", _leggimi(codice, gioco))
    return dest, codice


def _leggimi(codice, gioco):
    return (f"Ryōkan {__version__} · {gioco} · codice {codice}\n\n"
            "Dati di una partita preparati per lo sviluppatore con il consenso esplicito di chi ha giocato "
            f"(informativa versione {VERSIONE_INFORMATIVA}).\n"
            "Al posto del nome c'è un codice casuale che non viene conservato da nessuna parte; date e ore sono "
            "sostituite da secondi dall'inizio della partita; note personali e rapporti non sono inclusi.\n"
            "Restano i segnali registrati (EEG o battito) e i risultati della partita.\n\n"
            "Game data prepared for the developer with the explicit consent of the player. The name is replaced "
            "by a random code that is not stored anywhere; dates and times are replaced by seconds from the start; "
            "personal notes and reports are not included. The recorded signals (EEG or heart rate) and the game "
            "results remain.\n")
