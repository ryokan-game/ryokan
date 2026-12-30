# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Salvataggio di una partita: CSV grezzo (righe come la Knight Board), JSON con tutto il contesto, feedback passo
per passo. Cartelle: <dati>/<utente>/<app>/AAAA-MM-GG/ (con il suffisso -simulate per dimostrazione e rigioco),
nello stesso formato della cartella Neuropawn\\dati."""
import csv
import json
import platform
from datetime import datetime

import numpy as np

from . import __version__


def formati_csv(dati):
    """Formato delle colonne del CSV: l'ora unix (riga 20 di BrainFlow) con sei decimali, altrimenti con %.10g
    resterebbe al secondo; tutto il resto come prima."""
    from .scheda import RIGA_TEMPO
    f = ["%.10g"] * dati.shape[0]
    if RIGA_TEMPO < len(f):
        f[RIGA_TEMPO] = "%.6f"
    return f


def cartella(imp, utente, app, simulazione, quando=None):
    quando = quando or datetime.now()
    c = imp.dati / utente / (app + ("-simulate" if simulazione else "")) / quando.strftime("%Y-%m-%d")
    c.mkdir(parents=True, exist_ok=True)
    return c


def salva_partita(imp, utente, sorgente, partita, extra):
    quando = getattr(partita, "t_inizio", datetime.now())
    c = cartella(imp, utente, partita.p["app"], sorgente.simulazione, quando)
    nome = f"partita_{quando:%H%M%S}"
    base = c / nome
    if partita.dati is not None:
        np.savetxt(f"{base}.csv", partita.dati.T, delimiter=",", fmt=formati_csv(partita.dati))
    if partita.feedback:
        chiavi = list(partita.feedback[0].keys())
        for r in partita.feedback:
            for k in r:
                if k not in chiavi:
                    chiavi.append(k)
        with open(f"{base}_feedback.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=chiavi)
            w.writeheader()
            for r in partita.feedback:
                w.writerow({k: (json.dumps(v) if isinstance(v, list) else v) for k, v in r.items()})
    meta = {"app": partita.p["app"], "gioco": "Ryokan", "versione_gioco": __version__, "utente": utente,
            "inizio": quando.isoformat(timespec="seconds"), "sistema": platform.platform(),
            **sorgente.meta(), "marcatori": sorgente.marcatori, **partita.riepilogo(),
            "soglie_artefatti": partita.soglie_artefatti, "file_feedback": f"{nome}_feedback.csv", **extra}
    with open(f"{base}.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2, default=float)
    return base, meta


def salva_respiro(imp, utente, simulazione, quando, cuore, meta_extra, sorgente=None, dati=None):
    c = cartella(imp, utente, "ryokan-respiro", simulazione, quando)
    nome = f"respiro_{quando:%H%M%S}"
    base = c / nome
    meta = {"app": "ryokan-respiro", "gioco": "Ryokan", "versione_gioco": __version__, "utente": utente,
            "inizio": quando.isoformat(timespec="seconds"), **meta_extra}
    if cuore is not None:
        meta["cuore"] = cuore.salva(str(base), quando.timestamp())
    if sorgente is not None and dati is not None:
        np.savetxt(f"{base}.csv", dati.T, delimiter=",", fmt=formati_csv(dati))
        meta.update({"eeg": sorgente.meta(), "marcatori": sorgente.marcatori})
    with open(f"{base}.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2, default=float)
    return base, meta
