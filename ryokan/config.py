# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Impostazioni, cartelle dei dati, utenti e progressi."""
import json
import os
import sys
from datetime import datetime
from pathlib import Path

CARTELLA_PACCHETTO = Path(__file__).resolve().parent
RISORSE = CARTELLA_PACCHETTO / "risorse"


def cartella_utente_sistema():
    """Cartella delle impostazioni: %APPDATA%\\Ryokan su Windows, ~/.config/ryokan altrove, anche per le versioni
    portatili, cosi' una versione nuova le ritrova. Con RYOKAN_CONFIG si puo' indicarne un'altra."""
    if os.environ.get("RYOKAN_CONFIG"):
        return Path(os.environ["RYOKAN_CONFIG"])
    if sys.platform == "win32" and os.environ.get("APPDATA"):
        return Path(os.environ["APPDATA"]) / "Ryokan"
    return Path.home() / ".config" / "ryokan"


def cartella_dati_predefinita():
    """Documenti\\Neuropawn\\dati se esiste (cartella condivisa con altri programmi per la Knight Board: persone,
    tarature ed elettrodi), altrimenti Documenti\\Ryokan\\dati."""
    doc = Path.home() / "Documents"
    doc = doc if doc.exists() else Path.home()
    if (doc / "Neuropawn" / "dati").is_dir():
        return doc / "Neuropawn" / "dati"
    return doc / "Ryokan" / "dati"


PREDEFINITE = {
    "lingua": "en",                 # inglese all'avvio; la scelta poi resta salvata
    "cartella_dati": "",            # vuota = Documenti/Neuropawn/dati se esiste, se no Documenti/Ryokan/dati
    "porta": "COM5" if sys.platform == "win32" else "/dev/ttyUSB0",
    "guadagno": 6,
    "montaggio": {"1": "O1", "2": "O2", "3": "Pz", "4": "Cz", "5": "Fz", "6": "AF7", "7": "AF8", "8": "FCz"},
    "manche": 3,                    # numero di manche per partita
    "manche_minuti": 2.0,
    "riposo_s": 60,                 # riposo iniziale a occhi aperti (soglie e sentinella)
    "volume": 0.7,
    "ambiente": True,               # suoni d'ambiente della stagione
    "respiro_ritmo": 6.0,           # respiri al minuto
    "respiro_inspira": 0.4,         # quota del ciclo per inspirare (4 s su 10 a 6 al minuto)
    "respiro_minuti": 10,           # minuti di respiro guidato (si cambiano dalla schermata del Respiro)
    "respiro_tono": True,
    "respiro_guidato": True,        # False: Respiro libero, senza la luna che guida; solo il paesaggio segue il battito
    "respiro_suono": "accordo",     # timbro del respiro guidato: accordo, campana, flauto, basso (suoni.TIMBRI_RESPIRO)
    "respiro_ascolto_s": 120,       # ascolto iniziale a respiro libero (riferimento personale)
    "collaudo": False,              # mostra le funzioni di collaudo (prova di onesta', rigioco)
    "utente": "",
    "schermo_intero": False,
    "musica": True,                 # musica nei menu (non durante misure e giochi)
    "compito": "parole",            # compito suggerito nella Lanterna e nella prova: "parole", "categorie" o "numeri"
    "difficolta": "normale",        # facile, normale, difficile (sessione.DIFFICOLTA)
    "rete_hz": 50,                  # frequenza della rete elettrica: 50 o 60 Hz
}


def impostazioni_precedenti():
    """impostazioni.json di una versione portatile precedente, che le teneva nella cartella «impostazioni» accanto al
    programma: quella del programma stesso o di una cartella Ryokan-<versione> vicina (la piu' recente)."""
    prog = CARTELLA_PACCHETTO.parent
    cand = [prog / "impostazioni" / "impostazioni.json"]
    casa = Path.home()
    for base in {prog.parent, casa, casa / "Desktop", casa / "Downloads", casa / "Documents"}:
        try:
            cand += list(base.glob("Ryokan*/impostazioni/impostazioni.json"))
        except OSError:
            pass
    cand = [c for c in cand if c.is_file()]
    return max(cand, key=lambda c: c.stat().st_mtime) if cand else None


class Impostazioni(dict):
    def __init__(self):
        super().__init__(PREDEFINITE)
        self.file = cartella_utente_sistema() / "impostazioni.json"
        self.importate_da = None
        fonte = self.file
        if not self.file.is_file() and not os.environ.get("RYOKAN_CONFIG"):
            fonte = impostazioni_precedenti()
        try:
            salvate = json.load(open(fonte, encoding="utf-8"))
            # solo le voci che il gioco conosce: quelle tolte nelle versioni nuove si lasciano cadere
            self.update({k: v for k, v in salvate.items() if k in PREDEFINITE})
        except Exception:
            return
        if fonte != self.file:
            self.importate_da = fonte
            self.salva()

    def salva(self):
        """Si salvano solo le scelte diverse dai valori predefiniti: un'opzione nuova, o un valore consigliato che
        cambia in una versione nuova, arriva da solo a chi non l'aveva cambiato."""
        self.file.parent.mkdir(parents=True, exist_ok=True)
        scelte = {k: v for k, v in self.items() if k not in PREDEFINITE or v != PREDEFINITE[k]}
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(scelte, f, ensure_ascii=False, indent=1)

    @property
    def dati(self) -> Path:
        p = Path(self["cartella_dati"]) if self.get("cartella_dati") else cartella_dati_predefinita()
        p.mkdir(parents=True, exist_ok=True)
        return p

    def montaggio(self):
        return {int(k): v for k, v in sorted(self["montaggio"].items(), key=lambda kv: int(kv[0]))}


# ------------------------------------------------------------------ utenti
def file_utenti(imp):
    """utenti.json nella cartella dei dati; se la cartella dei dati e' Neuropawn\\dati, l'elenco delle persone sta
    un livello sopra ed e' condiviso con gli altri programmi che usano quella cartella."""
    qui, sopra = imp.dati / "utenti.json", imp.dati.parent / "utenti.json"
    if not qui.exists() and sopra.exists():
        return sopra
    return qui


def carica_utenti(imp):
    try:
        return json.load(open(file_utenti(imp), encoding="utf-8"))["utenti"]
    except Exception:
        return []


def aggiungi_utente(imp, nome):
    nome = nome.strip()
    if not nome or not nome.replace("-", "").replace("_", "").replace(" ", "").isalnum():
        return False
    utenti = carica_utenti(imp)
    if nome.lower() in [u["nome"].lower() for u in utenti]:
        return False
    utenti.append({"nome": nome, "creato": datetime.now().date().isoformat(), "note": "Ryokan"})
    with open(file_utenti(imp), "w", encoding="utf-8") as f:
        json.dump({"utenti": utenti}, f, ensure_ascii=False, indent=2)
    return True


def cartella_persona(imp, utente):
    p = imp.dati / utente
    p.mkdir(parents=True, exist_ok=True)
    return p


# ------------------------------------------------------------------ progressi (per persona)
PUNTI_PER_PALLA = 48        # punti di ricamo per completare un temari
SECONDI_PER_PUNTO = 20      # secondi in volo per un punto
TAVOLOZZE = 8               # palle diverse prima di ricominciare


def progressi(imp, utente):
    p = cartella_persona(imp, utente) / "ryokan_progressi.json"
    d = {"secondi_volo": 0.0, "punti": 0, "palle_finite": 0, "campanelle": 0, "partite": 0,
         "respiri_minuti": 0.0, "storia": []}
    try:
        d.update(json.load(open(p, encoding="utf-8")))
    except Exception:
        pass
    return d


def salva_progressi(imp, utente, d):
    p = cartella_persona(imp, utente) / "ryokan_progressi.json"
    d["storia"] = d.get("storia", [])[-500:]
    with open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)


def stagione(data=None):
    m = (data or datetime.now()).month
    return {12: "inverno", 1: "inverno", 2: "inverno", 3: "primavera", 4: "primavera", 5: "primavera",
            6: "estate", 7: "estate", 8: "estate"}.get(m, "autunno")


# ------------------------------------------------------------------ pinza ed elettrodi (formati condivisi
# con gli altri programmi della cartella Neuropawn\\dati: stessi file e stesse voci)
TIPI_ELETTRODO = ("secco", "gel", "oro")
TOGLIBILI = ("Cz", "AF7", "AF8")   # posizioni che si possono non montare: nessun gioco dipende solo da loro


def ultima_pinza(imp, utente):
    try:
        return json.load(open(imp.dati / utente / "pinza.json", encoding="utf-8")).get("orecchio")
    except Exception:
        return None


def salva_pinza(imp, utente, orecchio, simulazione=False):
    p = cartella_persona(imp, utente) / "pinza.json"
    storia = []
    try:
        storia = json.load(open(p, encoding="utf-8")).get("storia", [])
    except Exception:
        pass
    storia.append({"orecchio": orecchio, "quando": datetime.now().isoformat(timespec="seconds"),
                   "simulazione": simulazione, "app": "ryokan"})
    with open(p, "w", encoding="utf-8") as f:
        json.dump({"orecchio": orecchio, "storia": storia[-200:]}, f, ensure_ascii=False, indent=1)


def ultimi_elettrodi(imp, utente, montaggio):
    try:
        return json.load(open(imp.dati / utente / "elettrodi.json", encoding="utf-8"))["ultimi"].get(montaggio)
    except Exception:
        return None


def salva_elettrodi(imp, utente, elettrodi, montaggio):
    p = cartella_persona(imp, utente) / "elettrodi.json"
    d = {"ultimi": {}, "storia": []}
    try:
        d.update(json.load(open(p, encoding="utf-8")))
    except Exception:
        pass
    d["ultimi"][montaggio] = elettrodi
    d["storia"] = (d.get("storia") or [])[-199:] + [{"montaggio": montaggio, "elettrodi": elettrodi,
                                                      "quando": datetime.now().isoformat(timespec="seconds"),
                                                      "app": "ryokan"}]
    with open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)


def elettrodi_di(meta, nomi):
    el = (meta or {}).get("elettrodi") or {}
    return {n: el.get(n, "oro" if n in ("AF7", "AF8") else "secco") for n in nomi}
