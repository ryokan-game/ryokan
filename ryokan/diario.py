# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Il diario: le partite vere salvate di una persona (Temari, Lanterna, Respiro), lette dai file JSON delle partite.
Non legge le cartelle -simulate (dimostrazione e rigioco). Per ogni partita costruisce lo stesso riassunto che la
schermata finale mostra («voce»), cosi' il diario dice le cose con le stesse parole. Le partite salvate prima che il
gioco scrivesse il riassunto nel file vengono ricostruite dai dati del file."""
import json
from datetime import datetime
from pathlib import Path

import numpy as np

GIOCHI = ("temari", "lanterna", "respiro")
CARTELLE = {"temari": ("ryokan-temari", "partita_"), "lanterna": ("ryokan-lanterna", "partita_"),
            "respiro": ("ryokan-respiro", "respiro_")}
MINIMO_RESPIRO_S = 60          # sessioni del Respiro piu' corte: prove lasciate subito, fuori dal diario
CAMPI_RIASSUNTO_ESCLUSI = ("storico", "precedente", "palle_finite", "punti_correnti", "serie")


def _scrivi_json(p, d):
    tmp = Path(str(p) + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
    tmp.replace(p)


def salva_riassunto(base, risultato):
    """Aggiunge al JSON della partita il riassunto della schermata finale (chiamata dopo il salvataggio)."""
    if not base or not risultato:
        return
    p = Path(f"{base}.json")
    try:
        d = json.load(open(p, encoding="utf-8"))
        d["riassunto"] = {k: v for k, v in risultato.items() if k not in CAMPI_RIASSUNTO_ESCLUSI}
        _scrivi_json(p, d)
    except Exception:
        pass


def salva_nota(file_json, nota):
    p = Path(file_json)
    d = json.load(open(p, encoding="utf-8"))
    d["nota"] = nota.strip()
    _scrivi_json(p, d)


def _fine_respiro(serie, durata):
    """Battito dell'ultimo minuto dalla serie del battito liscio, per le sessioni senza riassunto."""
    if not serie:
        return None
    t1 = serie[-1][0]
    vv = [v for t_, v in serie if t_ >= t1 - 60]
    return float(np.mean(vv)) if vv else None


def _voce(gioco, d, file_json):
    """Il riassunto di una partita nella forma della schermata finale («risultato» del gioco)."""
    r = dict(d.get("riassunto") or {})
    if gioco in ("temari", "lanterna"):
        r.setdefault("modalita", gioco)
        r.setdefault("secondi", d.get("secondi_premio", 0))
        r.setdefault("punti", d.get("punti_guadagnati", 0))
        r.setdefault("campanelle", d.get("campanelle", 0))
        r.setdefault("manches", d.get("manche") or [])
        r.setdefault("prova", d.get("theta_frontale"))
        r.setdefault("difficolta", (d.get("soglie") or {}).get("difficolta", "normale"))
        r.setdefault("voto_prima", d.get("voto_prima"))
        r.setdefault("voto_dopo", d.get("voto_dopo"))
        r.setdefault("palle", d.get("palle_finite_in_partita", 0))
        tt = [m_["tempo_unix"] for m_ in d.get("marcatori") or [] if m_.get("tempo_unix")]
        durata = (max(tt) - min(tt)) if len(tt) >= 2 else 0.0
    else:
        serie = d.get("battito_liscio") or []
        r.setdefault("modalita", "respiro")
        r.setdefault("minuti", (d.get("durata_s") or 0) / 60)
        r.setdefault("guidato", d.get("guidato", True))
        r.setdefault("cuore_scelto", d.get("cuore_scelto"))
        r.setdefault("bpm_ascolto", d.get("battito_ascolto"))
        r.setdefault("bpm_fine", _fine_respiro(serie, d.get("durata_s")))
        r.setdefault("onda_abituale", d.get("onda_abituale") if d.get("onda_abituale_da") == "memoria" else None)
        r.setdefault("voto_prima", d.get("agitazione_prima"))
        r.setdefault("voto_dopo", d.get("agitazione_dopo"))
        r.setdefault("riposo", d.get("battito_riposo"))
        r.setdefault("riposo_da", d.get("riposo_da"))
        r.setdefault("recupero", d.get("recupero"))
        r.setdefault("lucciole_t", [(l_[0], l_[2]) for l_ in d.get("lucciole") or [] if len(l_) >= 3])
        r.setdefault("lucciole", len(d.get("lucciole") or []))
        r.setdefault("stelle_t", [s_[0] for s_ in d.get("stelle") or []])
        r.setdefault("adattivo", d.get("guida_adattiva"))
        r["serie"] = serie
        durata = float(d.get("durata_s") or 0)
    r["stagione"] = d.get("stagione") or r.get("stagione")
    try:
        quando = datetime.fromisoformat(d.get("inizio"))
    except Exception:
        quando = datetime.fromtimestamp(Path(file_json).stat().st_mtime)
    base = str(file_json)[:-5]
    rap = next((Path(base + s) for s in ("_rapporto.png", "_rapporto.html", "_rapporto.md")
                if Path(base + s).exists()), None)
    return {"gioco": gioco, "quando": quando, "file": str(file_json), "rapporto": None if rap is None else str(rap),
            "interrotta": bool(d.get("interrotta")), "nota": d.get("nota") or "", "durata_s": durata,
            "risultato": r}


def metrica(v):
    """Il numero dell'andamento: Temari e Lanterna quota del tempo con il premio (%), Respiro calo del battito
    dall'ascolto all'ultimo minuto (battiti al minuto, negativo = sceso)."""
    r = v["risultato"]
    if v["gioco"] == "respiro":
        a, b = r.get("bpm_ascolto"), r.get("bpm_fine")
        return None if a is None or b is None else round(b - a, 1)
    ms = [m for m in r.get("manches") or [] if m]
    q = [m.get("premio_quota") for m in ms if m.get("premio_quota") is not None]
    return round(100 * float(np.mean(q))) if q else None


def leggi(dati, utente):
    """Tutte le partite vere della persona, dalla piu' vecchia alla piu' recente, per gioco: {gioco: [voce, ...]}."""
    out = {k: [] for k in GIOCHI}
    radice = Path(dati) / utente
    for gioco, (cart, pref) in CARTELLE.items():
        for f in sorted((radice / cart).glob(f"*/{pref}*.json")):
            if f.name.endswith(("_rapporto.json",)):
                continue
            try:
                d = json.load(open(f, encoding="utf-8"))
            except Exception:
                continue
            if d.get("simulazione") or d.get("cuore_scelto") == "simulato":
                continue
            if gioco == "respiro" and float(d.get("durata_s") or 0) < MINIMO_RESPIRO_S:
                continue
            try:
                out[gioco].append(_voce(gioco, d, f))
            except Exception:
                continue
        out[gioco].sort(key=lambda v: v["quando"])
    # la partita precedente dello stesso gioco, per la frase «meglio o peggio della volta prima»
    for gioco in ("temari", "lanterna"):
        prima = None
        for v in out[gioco]:
            r = v["risultato"]
            if prima is not None and "precedente" not in r:
                r["precedente"] = prima
            ms = [m for m in r.get("manches") or [] if m]
            k = "indice_medio_z" if gioco == "lanterna" else "variazione_da_riposo"
            vv = [m.get(k) for m in ms if m.get(k) is not None]
            if vv:
                prima = {"variazione": float(np.mean(vv))}
    return out


def per_giorno(tutte):
    """{data: [voce, ...]} con le partite di tutti i giochi."""
    g = {}
    for gioco in GIOCHI:
        for v in tutte.get(gioco, []):
            g.setdefault(v["quando"].date(), []).append(v)
    for k in g:
        g[k].sort(key=lambda v: v["quando"])
    return g
