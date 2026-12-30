# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Taratura degli artefatti del giorno.

Taratura degli artefatti del giorno, in un formato comune: se la cartella dei dati e' condivisa,
una taratura fatta con un altro programma vale anche per il gioco nello stesso giorno, e viceversa.

  breve     circa 1 minuto: riposo, 5 ammiccamenti, 3 deglutizioni; la mascella dal controllo del contatto.
  completa  circa 4 minuti: anche denti, fronte, testa girata e in avanti, riposo finale.
Soglia del giorno = meta' della risposta al gesto, entro limiti (scelte di progetto, vedi taratura_artefatti.py).

La taratura di Ryokan si giudica da sola, perche' il gioco deve funzionare anche senza qualcuno
che legga i numeri: ogni passo si controlla appena finisce (esito_passo), un gesto che non si vede o un riposo agitato
si possono ripetere (al massimo MAX_TENTATIVI volte, i tentativi scartati restano nel file grezzo ma non entrano nel
calcolo), e alla fine giudizio() riassume in parole semplici cosa vale oggi e cosa fara' il gioco. Se il riposo resta
agitato le soglie non si tarano e restano quelle dell'ultima completa o della tabella.
"""
import copy
import json
from datetime import datetime, date

import numpy as np

from . import segnale
from .lingua import t

FILE_STORIA = "taratura_artefatti.json"
GIORNI_COMPLETA = 14
RIPOSO_S = 20
ATTESA_S = 3
FINESTRA_S = 1.0
VISTO = 1.25              # un gesto "si vede" se supera di 1,25 volte il minimo della sua soglia [scelta di progetto]
QUOTA_AGITATO = 0.25      # riposo agitato se piu' di un quarto dei secondi e' disturbato [scelta di progetto]
MAX_TENTATIVI = 3         # tentativi per passo, poi si va avanti con i valori di partenza
RIPETIZIONE = 98          # marcatore: il passo si ripete, il tentativo prima e' scartato

MARCATORI = {10: "inizio riposo iniziale", 11: "fine riposo iniziale", 20: "ammiccamento (bip)",
             30: "inizio denti stretti", 31: "fine denti stretti", 40: "inizio fronte aggrottata",
             41: "fine fronte aggrottata", 50: "deglutizione (bip)", 60: "inizio testa girata",
             61: "fine testa girata", 70: "inizio testa in avanti", 71: "fine testa in avanti",
             12: "inizio riposo finale", 13: "fine riposo finale",
             98: "ripetizione del passo (tentativo prima scartato)", 99: "interruzione"}

# (nome, tipo, codice, ripetizioni, durata o intervallo, pausa dopo)
PROVE = [("ammiccamenti", "evento", 20, 5, 3, 0), ("denti", "tratto", 30, 3, 2, 4), ("fronte", "tratto", 40, 3, 2, 4),
         ("deglutizione", "evento", 50, 3, 5, 0), ("testa_girata", "tratto", 60, 3, 3, 4),
         ("testa_avanti", "tratto", 70, 3, 3, 4)]
PROVE_DI = {p[0]: p for p in PROVE}
VERSIONI = {"breve": ["ammiccamenti", "deglutizione"],
            "completa": ["ammiccamenti", "denti", "fronte", "deglutizione", "testa_girata", "testa_avanti"]}


def piano(versione="breve", con_denti=False):
    """Passi: {"nome", "eventi": [(t_s, codice, suono)], "durata_s"}. L'istruzione si legge con t('tar_<nome>')."""
    nomi = list(VERSIONI[versione])
    if versione == "breve" and con_denti:
        nomi.insert(1, "denti")
    passi = [{"nome": "riposo_iniziale", "eventi": [(ATTESA_S, 10, None), (ATTESA_S + RIPOSO_S, 11, "grave")],
              "durata_s": ATTESA_S + RIPOSO_S + 0.5}]
    for nome in nomi:
        _, tipo, cod, rip, dur, dopo = PROVE_DI[nome]
        ev = []
        if tipo == "evento":
            ev = [(ATTESA_S + k * dur, cod, "acuto") for k in range(rip)]
            fine = ATTESA_S + rip * dur
        else:
            for k in range(rip):
                t0 = ATTESA_S + k * (dur + dopo)
                ev += [(t0, cod, "acuto"), (t0 + dur, cod + 1, "grave")]
            fine = ATTESA_S + rip * (dur + dopo)
        passi.append({"nome": nome, "eventi": ev, "durata_s": fine})
    if versione == "completa":
        passi.append({"nome": "riposo_finale", "eventi": [(ATTESA_S, 12, None), (ATTESA_S + RIPOSO_S, 13, "grave")],
                      "durata_s": ATTESA_S + RIPOSO_S + 0.5})
    return passi


def _misure(sent, eeg, gyro, inizi, n):
    emg, esc, mov = [], [], []
    for i in inizi:
        e, s_, m = sent.misure(eeg[:, i:i + n], None if gyro is None else gyro[:, i:i + n])
        emg.append(e); esc.append(s_); mov.append(m)
    return np.array(emg), np.array(esc), np.array(mov)


def _idx(marc, codice):
    return np.flatnonzero(np.asarray(marc) == codice)


def risposte(eeg, gyro, marc, fs, nomi):
    n = int(FINESTRA_S * fs)
    a, b = _idx(marc, 10), _idx(marc, 11)
    if not len(a) or not len(b) or b[0] - a[0] < 5 * n:
        return None
    a, b = int(a[0]), int(b[0])
    sent = segnale.Sentinella(fs, nomi)
    sent.calibra(eeg[:, a:b], None if gyro is None else gyro[:, a:b], FINESTRA_S)
    rif = sent.rif
    emg0, esc0, mov0 = _misure(sent, eeg, gyro, range(a, b - n + 1, n), n)
    emg_rif, esc_rif, mov_rif = np.maximum(rif["emg"], 1e-9), np.maximum(rif["esc"], 1e-9), max(rif["mov"], 1e-9)
    # Secondi disturbati del riposo, con le soglie della tabella. Gli ammiccamenti spontanei non contano (a occhi
    # aperti sono normali): contano muscoli, testa che si muove e onde lente sugli elettrodi lontani dagli occhi.
    tab = segnale.TABELLA_ARTEFATTI
    r_emg, r_esc, r_mov = emg0 / emg_rif, esc0 / esc_rif, mov0 / mov_rif
    lontani = np.array([e not in tab["lenta"] and not e.upper().startswith(("F", "AF")) for e in nomi])  # non frontali
    d_mus = (np.median(r_emg, 1) > tab["muscoli_diffusi"]) | (r_emg > tab["muscoli_locali"]).any(1)
    d_tes = r_mov > tab["giroscopio"]
    d_len = (r_esc[:, lontani] > tab["lenta_altri"]).any(1) if lontani.any() else np.zeros(len(r_mov), bool)
    per_el = (r_emg > tab["muscoli_locali"]) | ((r_esc > tab["lenta_altri"]) & lontani)
    out = {"riposo": {"escursione_lenta_uV": dict(zip(nomi, np.round(rif["esc"], 1).tolist())),
                      "muscoli_uV2": dict(zip(nomi, np.round(rif["emg"], 3).tolist())),
                      "p75_lenta": dict(zip(nomi, np.round(np.percentile(esc0 / esc_rif, 75, axis=0), 2).tolist())),
                      "p95_muscoli": dict(zip(nomi, np.round(np.percentile(emg0 / emg_rif, 95, axis=0), 2).tolist())),
                      "p95_muscoli_mediana": round(float(np.percentile(np.median(emg0 / emg_rif, axis=1), 95)), 2),
                      "p95_giroscopio": round(float(np.percentile(mov0 / mov_rif, 95)), 2),
                      "secondi": round((b - a) / fs, 1),
                      "quota_disturbata": round(float((d_mus | d_tes | d_len).mean()), 2),
                      "quota_muscoli": round(float(d_mus.mean()), 2), "quota_testa": round(float(d_tes.mean()), 2),
                      "quota_lenta": round(float(d_len.mean()), 2),
                      "quota_elettrodi": dict(zip(nomi, np.round(per_el.mean(0), 2).tolist()))}}
    passo = int(0.25 * fs)
    for nome, tipo, cod, _, dur, _ in PROVE:
        reps = []
        if tipo == "evento":
            for i in _idx(marc, cod):
                inizi = [j for j in range(int(i), int(i + 1.5 * fs) + 1, passo) if j + n <= eeg.shape[1]]
                if inizi:
                    emg, esc, mov = _misure(sent, eeg, gyro, inizi, n)
                    reps.append((emg.max(0) / emg_rif, esc.max(0) / esc_rif, mov.max() / mov_rif))
        else:
            for i, j in zip(_idx(marc, cod), _idx(marc, cod + 1)):
                inizi = list(range(int(i + 0.25 * fs), int(j) - n + 1, passo))
                if not inizi:
                    continue
                emg, esc, mov = _misure(sent, eeg, gyro, inizi, n)
                if nome.startswith("testa"):
                    reps.append((emg.max(0) / emg_rif, esc.max(0) / esc_rif, mov.max() / mov_rif))
                else:
                    reps.append((np.median(emg, 0) / emg_rif, np.median(esc, 0) / esc_rif, np.median(mov) / mov_rif))
        if reps:
            out[nome] = {"ripetizioni": len(reps),
                         "per_ripetizione": [{"lenta": np.round(r[1], 2).tolist(), "muscoli": np.round(r[0], 2).tolist(),
                                              "giroscopio": round(float(r[2]), 2)} for r in reps],
                         "muscoli": dict(zip(nomi, np.round(np.median([r[0] for r in reps], 0), 2).tolist())),
                         "lenta": dict(zip(nomi, np.round(np.median([r[1] for r in reps], 0), 2).tolist())),
                         "giroscopio": round(float(np.median([r[2] for r in reps])), 2)}
    return out


def _limiti(tab, p95, minimo, tetto=1.5):
    return max(2 / 3 * tab, 1.3 * p95, minimo), tetto * tab


def _proposta(misurato, tab, p95, minimo, tetto=1.5):
    lo, hi = _limiti(tab, p95, minimo, tetto)
    if lo > hi:
        return float(tab), "riposo troppo agitato"
    if misurato is None or misurato < 1.25 * lo:
        return float(tab), "gesto non visibile"
    v = 0.5 * misurato
    if v <= lo:
        return round(float(lo), 2), "al minimo"
    if v >= hi:
        return round(float(hi), 2), "al massimo"
    return round(float(v), 2), "tarata"


def soglie(risp, nomi, versione, mascella=None, base=None):
    tab = segnale.TABELLA_ARTEFATTI
    s = copy.deepcopy(base if base else tab)
    s["lenta"] = dict(s.get("lenta", {}))
    det = []
    rip = risp["riposo"]

    def nota(cosa, tabella, misurato, valore, stato, fonte):
        det.append({"soglia": cosa, "tabella": tabella, "risposta": None if misurato is None else round(misurato, 2),
                    "usata": valore, "stato": stato, "da": fonte})

    if "ammiccamenti" in risp:
        for e in tab["lenta"]:
            if e in nomi:
                m = risp["ammiccamenti"]["lenta"].get(e)
                v, st = _proposta(m, tab["lenta"][e], rip["p75_lenta"].get(e, 1), 1.5)
                s["lenta"][e] = v
                nota(f"onda lenta {e}", tab["lenta"][e], m, v, st, "ammiccamenti")
    if "deglutizione" in risp:
        altri = [e for e in nomi if e not in tab["lenta"]]
        m = float(np.median([risp["deglutizione"]["lenta"][e] for e in altri])) if altri else None
        p75 = float(np.median([rip["p75_lenta"][e] for e in altri])) if altri else 1
        v, st = _proposta(m, tab["lenta_altri"], p75, 1.5)
        s["lenta_altri"] = v
        nota("onda lenta, altri elettrodi", tab["lenta_altri"], m, v, st, "deglutizione")
    m, fonte = None, None
    if "denti" in risp:
        m, fonte = float(np.median(list(risp["denti"]["muscoli"].values()))), "denti stretti della prova"
    elif mascella:
        vals = [float(v) for k, v in mascella.items() if k in nomi and v is not None]
        if vals:
            m, fonte = float(np.median(vals)), "denti stretti del controllo del contatto"
    if m is not None:
        v, st = _proposta(m, tab["muscoli_diffusi"], rip["p95_muscoli_mediana"], 2, tetto=1)
        s["muscoli_diffusi"] = v
        nota("muscoli diffusi (mascella)", tab["muscoli_diffusi"], m, v, st, fonte)
    if "fronte" in risp:
        m = float(max(risp["fronte"]["muscoli"].values()))
        v, st = _proposta(m, tab["muscoli_locali"], max(rip["p95_muscoli"].values()), 2, tetto=1)
        s["muscoli_locali"] = v
        nota("muscoli locali (fronte)", tab["muscoli_locali"], m, v, st, "fronte aggrottata")
    if "testa_girata" in risp and "testa_avanti" in risp:
        m = min(risp["testa_girata"]["giroscopio"], risp["testa_avanti"]["giroscopio"])
        v, st = _proposta(m, tab["giroscopio"], rip["p95_giroscopio"], 1.5, tetto=1)
        s["giroscopio"] = v
        nota("giroscopio (testa)", tab["giroscopio"], m, v, st, "testa girata e in avanti")
    s["fonte"] = f"taratura {versione} del {datetime.now():%d/%m/%Y %H:%M} (Ryokan)"
    if rip.get("quota_disturbata", 0) > QUOTA_AGITATO:
        # riposo agitato: il riferimento e' gonfiato e le risposte sembrerebbero piu' piccole del vero, quindi le
        # soglie verrebbero troppo sensibili. Restano i valori di partenza.
        s = copy.deepcopy(base if base else tab)
        s["fonte"] = f"valori di partenza (riposo agitato nella taratura del {datetime.now():%d/%m/%Y %H:%M})"
        for d in det:
            d["usata"], d["stato"] = None, "riposo troppo agitato"
    return s, det


def segnalazioni(risp, det, precedenti, esiti=None):
    """Confronto con le tarature precedenti: [{"gesto", "tipo": "debole" | "forte", "x", "s"}]. Il giudizio lo
    unisce alla riga del gesto, cosi' ogni gesto ha un solo esito."""
    out = []
    for nome in ("ammiccamenti", "deglutizione", "denti", "fronte"):
        if nome not in risp:
            continue
        if esiti and (esiti.get(nome) or {}).get("esito") in ("debole", "non_visto"):
            continue                        # gia' detto dal giudizio, con il consiglio per rifarlo
        chiave = "muscoli" if nome in ("denti", "fronte") else "lenta"
        val = risp[nome][chiave]
        mx = max(val.values())
        if mx < 1.5:
            continue                        # gesto non visto: lo dice gia' giudizio()
        prima = [p["risposte"][nome][chiave] for p in precedenti[-10:]
                 if nome in p.get("risposte", {}) and set(p["risposte"][nome][chiave]) == set(val)]
        if len(prima) >= 2:
            solito = float(np.median([max(p.values()) for p in prima]))
            if solito > 0 and mx < 0.5 * solito:
                out.append({"gesto": nome, "tipo": "debole", "x": round(mx, 1), "s": round(solito, 1)})
            elif solito > 0 and mx > 3 * solito:
                out.append({"gesto": nome, "tipo": "forte", "x": round(mx, 1), "s": round(solito, 1)})
    return out


# ------------------------------------------------------------------ giudizio automatico
def visibilita(risp, nome, nomi):
    """(valori per ripetizione, valore complessivo), in multipli del minimo della soglia: >= VISTO vuol dire "si vede".
    Usa le stesse misure e gli stessi limiti di soglie(), cosi' "si vede" e "si puo' tarare" coincidono."""
    tab = segnale.TABELLA_ARTEFATTI
    rip, r = risp["riposo"], risp.get(nome)
    if not r:
        return [], 0.0
    reps = r.get("per_ripetizione", [])
    ix = {e: i for i, e in enumerate(nomi)}
    if nome == "ammiccamenti":
        els = [e for e in tab["lenta"] if e in ix]
        lo = {e: _limiti(tab["lenta"][e], rip["p75_lenta"].get(e, 1), 1.5)[0] for e in els}
        per = [max(x["lenta"][ix[e]] / lo[e] for e in els) for x in reps] if els else []
        tot = max(r["lenta"][e] / lo[e] for e in els) if els else 0.0
    elif nome == "deglutizione":
        altri = [e for e in nomi if e not in tab["lenta"]]
        if not altri:
            return [], 0.0
        lo = _limiti(tab["lenta_altri"], float(np.median([rip["p75_lenta"][e] for e in altri])), 1.5)[0]
        per = [float(np.median([x["lenta"][ix[e]] for e in altri])) / lo for x in reps]
        tot = float(np.median([r["lenta"][e] for e in altri])) / lo
    elif nome == "denti":
        lo = _limiti(tab["muscoli_diffusi"], rip["p95_muscoli_mediana"], 2, 1)[0]
        per = [float(np.median(x["muscoli"])) / lo for x in reps]
        tot = float(np.median(list(r["muscoli"].values()))) / lo
    elif nome == "fronte":
        lo = _limiti(tab["muscoli_locali"], max(rip["p95_muscoli"].values()), 2, 1)[0]
        per = [max(x["muscoli"]) / lo for x in reps]
        tot = max(r["muscoli"].values()) / lo
    else:                                   # testa girata o in avanti
        lo = _limiti(tab["giroscopio"], rip["p95_giroscopio"], 1.5, 1)[0]
        per = [x["giroscopio"] / lo for x in reps]
        tot = r["giroscopio"] / lo
    return [round(float(v), 2) for v in per], round(float(tot), 2)


def _elettrodi_riposo(rip, nomi):
    """Elettrodi con un problema proprio nel riposo: [(nome, motivo)] con motivo "disturbato", "muscoli" o "piatto"."""
    out = []
    q = rip.get("quota_elettrodi", {})
    for e, v in q.items():
        resto = [x for k, x in q.items() if k != e]
        if v > QUOTA_AGITATO and (not resto or np.median(resto) < 0.1):
            out.append((e, "disturbato"))
    emg = rip.get("muscoli_uV2", {})
    for e, v in emg.items():
        resto = [x for k, x in emg.items() if k != e]
        if resto and v > 4 and v > 3 * float(np.median(resto)) and (e, "disturbato") not in out:
            out.append((e, "muscoli"))
    for e, v in rip.get("escursione_lenta_uV", {}).items():
        if v < 1.0:
            out.append((e, "piatto"))
    return out


def esito_passo(risp, nome, nomi):
    """Giudizio di un passo appena finito.
    riposo: {"esito": "ok" | "agitato" | "poco", "motivi": [...], "elettrodi": [(nome, motivo)]}
    gesto:  {"esito": "bene" | "debole" | "non_visto", "visti": k, "totale": n, "elettrodo": nome o None}"""
    if nome.startswith("riposo"):
        if risp is None:
            return {"esito": "poco", "motivi": [], "elettrodi": []}
        rip = risp["riposo"]
        motivi = [m for m in ("muscoli", "testa", "lenta") if rip.get("quota_" + m, 0) > QUOTA_AGITATO / 2]
        agitato = rip.get("quota_disturbata", 0) > QUOTA_AGITATO
        return {"esito": "agitato" if agitato else "ok", "motivi": motivi if agitato else [],
                "quota": rip.get("quota_disturbata", 0), "elettrodi": _elettrodi_riposo(rip, nomi)}
    if risp is None or nome not in risp:
        return {"esito": "non_visto", "visti": 0, "totale": 0, "elettrodo": None}
    per, tot = visibilita(risp, nome, nomi)
    k = sum(v >= VISTO for v in per)
    n = len(per)
    if tot >= VISTO and k >= (n + 1) // 2:
        es = "bene"
    elif k >= 1:
        es = "debole"
    else:
        es = "non_visto"
    elettrodo = None
    if nome == "ammiccamenti" and "AF7" in nomi and "AF8" in nomi:
        l = risp[nome]["lenta"]
        a, b = l["AF7"], l["AF8"]
        if max(a, b) > 3 and min(a, b) < 0.4 * max(a, b):
            elettrodo = "AF7" if a < b else "AF8"
    return {"esito": es, "visti": int(k), "totale": n, "elettrodo": elettrodo, "valore": tot}


def elenco_gesti(nomi):
    """«Ammiccamento, denti stretti e fronte aggrottata» nella lingua dell'interfaccia."""
    parole = [t("gesto_" + n) for n in nomi]
    testo_ = parole[0] if len(parole) == 1 else ", ".join(parole[:-1]) + t("elenco_e") + parole[-1]
    return testo_[:1].upper() + testo_[1:]


def giudizio(rec):
    """Riassunto per lo schermo: ("pronto" | "pronto_con_note" | "da_rifare", righe), righe = [(segno, chiave, valori)]
    con segno "ok", "nota" o "no". Le chiavi sono testi dell'interfaccia (lingua)."""
    es = rec.get("esiti", {})
    righe = []
    rip = es.get("riposo_iniziale", {})
    agitato = rip.get("esito") == "agitato"
    if agitato:
        righe.append(("no", "giu_riposo_agitato", {}))
    else:
        righe.append(("ok", "giu_riposo_ok", {}))
    per_motivo = {}                     # stesso motivo: una riga sola con tutti gli elettrodi
    for e, motivo in rip.get("elettrodi", []):
        per_motivo.setdefault(motivo, []).append(e)
    for motivo, ee in per_motivo.items():
        righe.append(("nota", "giu_el_" + motivo + ("_piu" if len(ee) > 1 else ""), {"e": ", ".join(ee)}))
    bene = []                           # gesti riconosciuti bene: una riga sola per tutti
    for nome, *_ in PROVE:
        if nome not in es:
            continue
        x = es[nome]
        segno = {"bene": "ok", "debole": "nota"}.get(x["esito"], "no")
        conf = next((c for c in rec.get("segnalazioni", []) if isinstance(c, dict) and c.get("gesto") == nome), None)
        if conf and conf["tipo"] == "debole" and x.get("visti", 0) >= x.get("totale", 0):
            conf = None                 # piu' debole del solito ma visto ogni volta: nessuna nota, il gesto va bene
        if x["esito"] == "bene" and conf:
            # si vede bene oggi, ma diverso dalle tarature precedenti: va bene, con una nota su che cosa controllare
            righe.append(("nota", "giu_bene_" + conf["tipo"], {"gesto": nome, "x": conf["x"], "s": conf["s"]}))
            continue
        if x["esito"] == "bene":
            bene.append(nome)
            continue
        righe.append((segno, "giu_" + x["esito"], {"gesto": nome, "k": x.get("visti", 0), "n": x.get("totale", 0)}))
        if x.get("elettrodo"):
            righe.append(("nota", "giu_el_ammicca", {"e": x["elettrodo"]}))
    if bene:
        righe.insert(1 + sum(1 for r_ in righe[1:] if r_[1].startswith("giu_el_")),
                     ("ok", "giu_bene_tutti" if len(bene) > 1 else "giu_bene", {"gesti": bene} if len(bene) > 1
                      else {"gesto": bene[0]}))
    if "denti" not in es and rec.get("mascella_dal_contatto"):
        righe.append(("ok", "giu_denti_contatto", {}))
    no = sum(r[0] == "no" for r in righe)
    if agitato or no >= 2:
        verdetto = "da_rifare"
    elif no or any(r[0] == "nota" for r in righe):
        verdetto = "pronto_con_note"
    else:
        verdetto = "pronto"
    return verdetto, righe


# ------------------------------------------------------------------ archivio (file comune della cartella dei dati)
def _file(imp, utente, simulazione):
    sim = "-simulate" if simulazione else ""
    return imp.dati / utente / FILE_STORIA.replace(".json", f"{sim}.json")


def storia(imp, utente, simulazione=False):
    try:
        return json.load(open(_file(imp, utente, simulazione), encoding="utf-8")).get("storia", [])
    except Exception:
        return []


def registra(imp, utente, rec, simulazione=False):
    p = _file(imp, utente, simulazione)
    p.parent.mkdir(parents=True, exist_ok=True)
    st = [r for r in storia(imp, utente, simulazione)
          if not (r.get("file") == rec["file"] and r["montaggio"] == rec["montaggio"])]
    st.append(rec)
    with open(p, "w", encoding="utf-8") as f:
        json.dump({"storia": st[-300:]}, f, ensure_ascii=False, indent=1)


def precedenti(imp, utente, montaggio, simulazione=False):
    return [r for r in storia(imp, utente, simulazione) if r["montaggio"] == montaggio]


def ultima_completa(imp, utente, montaggio, simulazione=False):
    c = [r for r in precedenti(imp, utente, montaggio, simulazione) if r["versione"] == "completa"]
    return c[-1] if c else None


def di_oggi(imp, utente, montaggio, simulazione=False, nomi=None):
    """Taratura di oggi con lo stesso montaggio e, se dati, gli stessi elettrodi montati."""
    oggi = date.today().isoformat()
    r = [x for x in precedenti(imp, utente, montaggio, simulazione) if x["quando"][:10] == oggi
         and (nomi is None or not x.get("nomi") or list(x["nomi"]) == list(nomi))]
    return r[-1] if r else None


def consiglio(imp, utente, montaggio, elettrodi=None, simulazione=False):
    """("breve" o "completa", chiave del motivo, giorni)."""
    c = ultima_completa(imp, utente, montaggio, simulazione)
    if c is None:
        return "completa", "cons_nessuna", 0
    giorni = (date.today() - date.fromisoformat(c["quando"][:10])).days
    if giorni >= GIORNI_COMPLETA:
        return "completa", "cons_vecchia", giorni
    if elettrodi and c.get("elettrodi") and any(c["elettrodi"].get(k, "secco") != v for k, v in elettrodi.items()):
        return "completa", "cons_elettrodi", giorni
    return "breve", "cons_breve", giorni


def filtra_marcatori(marc, scartati):
    """Toglie dal calcolo i marcatori dei tentativi scartati ([(da, a)] in campioni); il file grezzo resta intero."""
    m = np.array(marc, float, copy=True)
    for a, b in scartati or []:
        m[int(a):int(b)] = 0
    return m


def analizza(imp, utente, eeg, gyro, marc, fs, nomi, montaggio, versione, mascella=None, elettrodi=None,
             simulazione=False, esiti=None, scartati=None):
    risp = risposte(eeg, gyro, filtra_marcatori(marc, scartati), fs, nomi)
    if risp is None:
        return None
    base = None
    if versione == "breve":
        c = ultima_completa(imp, utente, montaggio, simulazione)
        base = c["soglie"] if c else None
    s, det = soglie(risp, nomi, versione, mascella, base)
    s["montaggio"] = montaggio
    return {"quando": datetime.now().isoformat(timespec="seconds"), "montaggio": montaggio, "versione": versione,
            "file": "", "nomi": list(nomi), "elettrodi": elettrodi, "risposte": risp, "soglie": s,
            "dettagli": det, "mascella_dal_contatto": mascella, "app": "ryokan",
            "esiti": esiti or {}, "tentativi_scartati": [[int(a), int(b)] for a, b in (scartati or [])],
            "segnalazioni": segnalazioni(risp, det, precedenti(imp, utente, montaggio, simulazione), esiti)}


def testo_rapporto(rec):
    q = datetime.fromisoformat(rec["quando"])
    L = [f"# {t('tar_titolo')} ({rec['versione']}), {q:%d/%m/%Y %H:%M}", ""]
    if rec.get("esiti"):
        verdetto, righe = giudizio(rec)
        segni = {"ok": "✓", "nota": "!", "no": "✗"}
        L += [f"**{t('giu_' + verdetto)}**", ""]
        for segno, chiave, val in righe:
            v = dict(val)
            if "gesto" in v:
                v["gesto"] = t("gesto_" + v["gesto"])
                v["gesto"] = v["gesto"][:1].upper() + v["gesto"][1:]
            if "gesti" in v:
                v["gesti"] = elenco_gesti(v["gesti"])
            L.append(f"- {segni[segno]} {t(chiave, **v)}")
        L += ["", t("giu_cosa_fa_" + verdetto), ""]
        if rec.get("tentativi_scartati"):
            L += [t("tar_rap_scartati", n=len(rec["tentativi_scartati"])), ""]
    L += [t("tar_rap_intro"), "", f"## {t('tar_rap_guardare')}", ""]
    L += [f"- {t('seg_' + x['tipo'], gesto=t('gesto_' + x['gesto']), x=x['x'], s=x['s'])}" for x in
          rec["segnalazioni"] if isinstance(x, dict)] or [f"- {t('tar_rap_niente')}"]
    L += ["", f"## {t('tar_rap_soglie')}", "", "| soglia | tabella | risposta | usata | stato | gesto |",
          "|---|---|---|---|---|---|"]
    for d in rec["dettagli"]:
        L.append(f"| {d['soglia']} | {d['tabella']} | {d['risposta'] if d['risposta'] is not None else '-'} | "
                 f"{d['usata']} | {d['stato']} | {d['da']} |")
    nomi = rec["nomi"]
    L += ["", "| gesto | " + " | ".join(nomi) + " | giroscopio |", "|---|" + "---|" * (len(nomi) + 1)]
    for nome, *_ in PROVE:
        if nome in rec["risposte"]:
            r = rec["risposte"][nome]
            chiave = "muscoli" if nome in ("denti", "fronte") else "lenta"
            L.append(f"| {nome} | " + " | ".join(f"{r[chiave][e]:.1f}" for e in nomi) + f" | {r['giroscopio']:.1f} |")
    return "\n".join(L) + "\n"


def salva(imp, utente, montaggio, quando, dati, meta, rec, simulazione=False):
    """CSV grezzo + JSON + rapporto in dati/<utente>/prova-artefatti/<montaggio>/AAAA-MM-GG/ (come le altre app)."""
    import numpy as _np
    app = "prova-artefatti" + ("-simulate" if simulazione else "")
    c = imp.dati / utente / app / montaggio / quando.strftime("%Y-%m-%d")
    c.mkdir(parents=True, exist_ok=True)
    nome = f"artefatti_{quando:%H%M}"
    csv = c / f"{nome}.csv"
    _np.savetxt(csv, dati.T, delimiter=",", fmt="%.10g")
    try:
        rec["file"] = str(csv.relative_to(imp.dati.parent))
    except ValueError:
        rec["file"] = str(csv)
    meta = dict(meta)
    meta["taratura"] = rec
    with open(csv.with_suffix(".json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    (c / f"{nome}_taratura.md").write_text(testo_rapporto(rec), encoding="utf-8")
    return csv


def mascella_da_contatto(righe):
    if not righe:
        return None
    out = {}
    for r in righe:
        try:
            out[r["posizione"]] = float(r["mascella_x"])
        except Exception:
            pass
    return out or None
