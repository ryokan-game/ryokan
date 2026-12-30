# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Rapporto dopo la partita (grafico PNG + testo Markdown), nella lingua dell'interfaccia.

Partita: misura premiata e soglia nel tempo con i tratti disturbati, Alfa della nuca e della fronte (confronto
fronte-nuca), contatto per tutta la partita (ronzio a 50 Hz minuto per minuto), elettrodi usati, taratura.
Respiro: battito nel tempo, ampiezza dell'oscillazione per ciclo, RMSSD solo se gli intervalli sono veri; se c'e'
l'EEG (casco acceso durante il Respiro) anche le bande della nuca e della fronte rispetto all'ascolto e poche misure
scelte dalla letteratura (eeg_respiro).
"""
import csv
import json
from pathlib import Path

import numpy as np

from . import segnale, sessione
from .lingua import t


def _leggi_feedback(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return np.nan


def rapporto_partita(base):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    base = Path(base)
    meta = json.load(open(f"{base}.json", encoding="utf-8"))
    fb = _leggi_feedback(f"{base}_feedback.csv") if Path(f"{base}_feedback.csv").exists() else []
    tt = np.array([_num(r["t"]) for r in fb])
    fase = [r["fase"] for r in fb]
    mis = np.array([_num(r["misura"]) for r in fb])
    sog = np.array([_num(r["soglia"]) for r in fb])
    art = np.array([r["artefatto"] == "1" for r in fb])
    prem = np.array([r["premio"] == "1" for r in fb])
    ap = np.array([_num(r.get("alfa_post")) for r in fb])
    af = np.array([_num(r.get("alfa_front")) for r in fb])
    der = {}
    dati = None
    if Path(f"{base}.csv").exists():
        dati = np.loadtxt(f"{base}.csv", delimiter=",").T
        eeg = dati[meta["righe"]["eeg"]] / meta["dividere_eeg_per"]
        der = segnale.deriva_contatto(eeg, meta["frequenza_campionamento"], list(meta["montaggio"].values()))
    fig, ax = plt.subplots(3, 1, figsize=(12, 9.5), gridspec_kw={"height_ratios": [3, 2, 2]})
    if len(tt):
        man = np.array([f == "manche" for f in fase])
        a = ax[0]
        a.plot(tt, mis, color="#2a2a30", lw=0.8, label=t("an_misura"))
        a.plot(tt, sog, color="#b83a28", lw=1.6, label=t("an_soglia"))
        y0, y1 = np.nanmin(mis), np.nanmax(mis)
        a.fill_between(tt, y0, y1, where=art, color="#f2c7bd", alpha=0.6, lw=0, label=t("an_disturbi"))
        a.fill_between(tt, y0, y1, where=prem & man, color="#c9dcc4", alpha=0.6, lw=0, label=t("an_premio"))
        inizi = [tt[i] for i in range(1, len(fase)) if fase[i] == "manche" and fase[i - 1] != "manche"]
        for x in inizi:                                  # inizio di ogni manche
            a.axvline(x, color="#9a948c", ls=":", lw=1)
        nasc = meta.get("modalita") == "lanterna"
        a.set_ylabel("z" if nasc else "log uV²")
        a.legend(loc="upper right", fontsize=8, ncol=4)
        a.set_title(t("an_tit1_n" if nasc else "an_tit1"), loc="left", fontsize=10)
        b = ax[1]
        rip = np.array([f == "riposo" for f in fase]) & ~art
        if rip.sum() > 5 and np.isfinite(af).any():
            zp = (ap - np.nanmean(ap[rip])) / (np.nanstd(ap[rip]) + 1e-9)
            zf = (af - np.nanmean(af[rip])) / (np.nanstd(af[rip]) + 1e-9)
            k = 9
            liscia = lambda x: np.convolve(np.nan_to_num(x), np.ones(k) / k, mode="same")
            b.plot(tt, liscia(np.where(art, np.nan, zp)), color="#2c3e60", lw=1.2, label=t("an_nuca"))
            b.plot(tt, liscia(np.where(art, np.nan, zf)), color="#ba9248", lw=1.2, label=t("an_fronte"))
            ok = ~art & np.isfinite(zp) & np.isfinite(zf)
            r = float(np.corrcoef(zp[ok], zf[ok])[0, 1]) if ok.sum() > 20 else np.nan
            meta["confronto_fronte_nuca_r"] = None if np.isnan(r) else round(r, 2)
            b.legend(loc="upper right", fontsize=8)
            b.set_title(t("an_tit2", r=f"{r:.2f}" if np.isfinite(r) else "-"), loc="left", fontsize=10)
        b.set_ylabel("z")
        b.set_xlabel(t("an_secondi"))
    c = ax[2]
    if der:
        for nome, d in der.items():
            s = np.array(d["serie_log10"])
            v = 10 ** (s - min(s[:2]))
            c.plot(np.arange(len(v)), v, "-o", ms=3, lw=1.6 if d["peggiorato_dal_minuto"] is not None else 0.8,
                   color="#b83a28" if d["peggiorato_dal_minuto"] is not None else "#9a948c", label=nome)
        c.axhline(10 ** segnale.SOGLIA_DERIVA_LOG10, ls="--", color="#555", lw=1)
        c.set_yscale("log")
        c.xaxis.get_major_locator().set_params(integer=True)
        c.set_xlabel(t("an_minuti"))
        c.legend(fontsize=7, ncol=8, loc="upper left")
    c.set_title(t("an_tit3"), loc="left", fontsize=10)
    for a in ax:
        a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    png = f"{base}_rapporto.png"
    fig.savefig(png, dpi=95)
    plt.close(fig)
    # testo
    L = [f"# {t('an_titolo')} - {meta.get('utente', '')}, {meta.get('inizio', '')[:16].replace('T', ' ')}", "",
         f"- {t('an_modalita')}: {t('modo_' + meta.get('modalita', 'temari'))}",
         f"- {t('an_sorgente')}: {meta.get('sorgente')}" + (f" ({meta.get('file_rigiocato')})" if meta.get('file_rigiocato') else ""),
         f"- {t('an_elettrodi')}: " + (", ".join(f"{k} {v}" for k, v in (meta.get("elettrodi") or {}).items()) or "-"),
         f"- {t('an_pinza')}: {meta.get('pinza_orecchio') or '-'}",
         f"- {t('an_taratura')}: {meta.get('taratura_artefatti', {}).get('versione') or t('an_tabella')}",
         f"- {t('an_volo')}: {meta.get('secondi_premio', 0):.0f} s"]
    for m in meta.get("manche", []):
        L.append(f"- {t('an_manche', n=m['manche'], p=round(100 * m['premio_quota']), a=round(100 * m['artefatti_quota']))}")
    if meta.get("soglie", {}).get("ricalcoli"):
        L.append(f"- {t('an_ricalcoli', n=len(meta['soglie']['ricalcoli']))}")
    if meta.get("prova_onesta"):
        L.append(f"- **{t('an_onesta')}**: {meta.get('risposta_onesta', '-')}")
    bp = meta.get("bande_personali") or {}
    if bp.get("iaf"):
        L.append(f"- {t('an_iaf', f=bp['iaf'], a=bp['alfa'][0], b=bp['alfa'][1])}")
    elif bp:
        L.append(f"- {t('an_iaf_no')}")
    th = meta.get("theta_frontale")
    if th:
        d = th.get("risposta_indice_d", th.get("risposta_theta_d"))
        ris = th.get("risposta") or ("chiara" if th.get("usata") else ("debole" if d is not None else "dubbia"))
        L.append(f"- {t('an_theta_' + ris, d='-' if d is None else d, s=th.get('soglia_d'))}")
        if th.get("risposta_theta_nuca_d") is not None:
            L.append(f"- {t('an_theta_parti', f=th.get('risposta_theta_d'), n=th['risposta_theta_nuca_d'])}")
        if th.get("soglia_sonno_z") is not None:
            zp = [_num(r.get("inibizioni", "").strip("[]").split(",")[0]) if r.get("inibizioni", "").strip("[]") else np.nan
                  for r in fb if r["fase"] == "manche" and r["artefatto"] != "1"]
            zp = np.array(zp, float)
            if np.isfinite(zp).any():
                q = round(100 * float(np.mean(zp[np.isfinite(zp)] >= th["soglia_sonno_z"])))
                L.append(f"- {t('an_sonno', z=th['soglia_sonno_z'], q=q)}")
        L.append(f"- {t('an_alfa_compito', d='-' if th.get('risposta_alfa_d') is None else th['risposta_alfa_d'])}")
        if th.get("risposta_impegno_d") is not None:
            L.append(f"- {t('an_impegno_compito', d=th['risposta_impegno_d'])}")
    cf = meta.get("contatto_fronte")
    if cf:
        L.append(f"- {t('an_contatto_fronte', s=cf.get('secondi_sospesi', 0))}")
    if meta.get("confronto_fronte_nuca_r") is not None and meta.get("modalita") != "lanterna":
        L.append(f"- {t('an_fronte_nuca', r=meta['confronto_fronte_nuca_r'])}")
    brutti = {k: d for k, d in der.items() if d["peggiorato_dal_minuto"] is not None}
    L.append("- " + (t("an_contatto_ok") if not brutti else t("an_contatto_no", e=", ".join(
        f"{k} ({d['peggiorato_dal_minuto']}', x{d['aumento_max_volte']:g})" for k, d in brutti.items()))))
    L += ["", f"![]({Path(png).name})", "", t("an_nota")]
    Path(f"{base}_rapporto.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    meta["deriva_contatto"] = der
    with open(f"{base}.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2, default=float)
    return png


def rapporto_prova_compiti(base):
    """Prova dei compiti (collaudo): per ogni blocco l'indice della Lanterna (z Theta della fronte meno z Theta della
    nuca, rispetto al primo riposo) e le sue parti, piu' l'Alfa della nuca, in d: differenza dalla media del primo
    riposo divisa per la sua deviazione standard. Il compito con l'indice piu' alto e' quello consigliato."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    base = Path(base)
    meta = json.load(open(f"{base}.json", encoding="utf-8"))
    dati = np.loadtxt(f"{base}.csv", delimiter=",").T
    fs = meta["frequenza_campionamento"]
    nomi = list(meta["montaggio"].values())
    eeg = dati[meta["righe"]["eeg"]] / meta["dividere_eeg_per"]
    gyro = segnale.giroscopio_gradi(dati[[14, 15, 16]])
    acc = dati[[11, 12, 13]]
    marc = dati[21]
    idx = lambda lista: [nomi.index(c) for c in lista if c in nomi]
    post, fz = idx(segnale.POSTERIORI), idx(["Fz", "FCz"])
    front = idx(segnale.FRONTALI_OCCHI)
    if not post or not fz:
        raise ValueError("servono Fz o FCz e gli elettrodi della nuca")
    blocchi = meta["blocchi"]
    etich = meta.get("nomi_blocchi", {b: b for b in blocchi})
    lim = {}
    durata = int(meta.get("durata_blocco_s", 120) * fs)
    for k, nome in enumerate(blocchi):
        a = np.where(marc == 51 + 2 * k)[0]
        b = np.where(marc == 52 + 2 * k)[0]
        if len(a):                    # la fine: il suo marcatore, o l'inizio piu' la durata se il marcatore manca
            lim[nome] = (int(a[0]), int(b[0]) if len(b) and b[0] > a[0] else min(int(a[0]) + durata, len(marc)))
    if "riposo" not in lim:
        raise ValueError("primo riposo non trovato")
    a0 = lim["riposo"][0] + int(3 * fs)
    sent = segnale.Sentinella(fs, nomi, meta.get("soglie_artefatti"))
    sent.calibra(eeg[:, a0:a0 + int(30 * fs)], gyro[:, a0:a0 + int(30 * fs)], acc=acc[:, a0:a0 + int(30 * fs)])
    iaf = segnale.picco_alfa(eeg[post, a0:a0 + int(60 * fs)], fs)
    bande = segnale.bande_personali(iaf)
    n, passo = int(fs), int(fs / 2)
    lg = lambda v: float(np.log(max(v, 1e-9)))
    media = lambda x, ii, bb: float(np.mean([segnale.banda_finestra(x[i], fs, *bb) for i in ii]))
    ris, serie = {}, []
    for nome, (a, b) in lim.items():
        righe, tot = [], 0
        for i in range(a + int(3 * fs), b - n, passo):
            x = eeg[:, i:i + n]
            tot += 1
            m, _ = sent.maschera(x, gyro[:, i:i + n], acc=acc[:, i:i + n])
            if m[post].any() or m[fz].any() or sent.ammicca(front):   # AF7/AF8: sentinelle degli ammiccamenti
                continue
            righe.append((i / fs, lg(media(x, fz, bande["theta_fm"])), lg(media(x, post, bande["theta"])),
                          lg(media(x, post, bande["alfa"]))))
        ris[nome] = {"righe": np.array(righe).reshape(-1, 4), "scarti": round(1 - len(righe) / max(tot, 1), 2)}
    r0 = ris["riposo"]["righe"]
    if len(r0) < 20:
        raise ValueError("troppi disturbi nel primo riposo")
    mu, sd = r0[:, 1:].mean(axis=0), np.maximum(r0[:, 1:].std(axis=0), 1e-3)
    def indice(rr):
        """Lo stesso indice di concentrazione della Lanterna: calo dell'Alfa della nuca e Theta della fronte sulla nuca."""
        z = (rr[:, 1:] - mu) / sd
        return sessione.PESO_THETA * (z[:, 0] - z[:, 1]) - sessione.PESO_ALFA * z[:, 2]
    v0 = indice(r0)
    parte_theta = lambda rr: ((rr[:, 1:] - mu) / sd)[:, 0] - ((rr[:, 1:] - mu) / sd)[:, 1]
    t0_ = parte_theta(r0)
    d = {}
    for nome, r in ris.items():
        rr = r["righe"]
        if len(rr) < 20:
            d[nome] = {k: None for k in ("indice", "theta_fronte", "theta_nuca", "alfa_nuca", "parte_theta")}
            continue
        z = (rr[:, 1:].mean(axis=0) - mu) / sd
        d[nome] = {"indice": round(float((indice(rr).mean() - v0.mean()) / max(v0.std(), 1e-3)), 2),
                   "theta_fronte": round(float(z[0]), 2), "theta_nuca": round(float(z[1]), 2),
                   "alfa_nuca": round(float(z[2]), 2),
                   "parte_theta": round(float((parte_theta(rr).mean() - t0_.mean()) / max(t0_.std(), 1e-3)), 2)}
        serie += [(x[0], nome, v) for x, v in zip(rr, indice(rr))]
    compiti = [b for b in blocchi if not b.startswith("riposo") and d.get(b, {}).get("indice") is not None]
    migliore = max(compiti, key=lambda b: d[b]["indice"]) if compiti else None
    if migliore is not None and d[migliore]["indice"] < SOGLIA_D:
        migliore = None
    # grafico
    fig, ax = plt.subplots(2, 1, figsize=(11, 8), gridspec_kw={"height_ratios": [2, 3]})
    misure = [("indice", t("an_pc_indice"), "#b83a28"), ("theta_fronte", t("an_pa_theta_f"), "#d98a6a"),
              ("theta_nuca", t("an_pa_theta_n"), "#ba9248"), ("alfa_nuca", t("an_pa_alfa"), "#2c3e60")]
    xs = np.arange(len(blocchi))
    for j, (k, et, col) in enumerate(misure):
        v = [d.get(b, {}).get(k) for b in blocchi]
        ax[0].bar(xs + (j - 1.5) * 0.2, [0 if x is None else x for x in v], 0.19, color=col, label=et)
    ax[0].axhline(0, color="#555", lw=0.8)
    ax[0].axhline(SOGLIA_D, color="#b83a28", ls=":", lw=1)
    ax[0].set_xticks(xs, [etich.get(b, b) for b in blocchi], fontsize=8)
    ax[0].set_ylabel("d")
    ax[0].legend(fontsize=8, ncol=2)
    ax[0].set_title(t("an_pc_tit1"), loc="left", fontsize=10)
    if serie:
        tt = np.array([x[0] for x in serie]); t0 = tt[0]
        vv = np.array([x[2] for x in serie])
        liscia = np.convolve(vv, np.ones(9), mode="same") / np.convolve(np.ones(len(vv)), np.ones(9), mode="same")
        ax[1].plot(tt - t0, liscia, color="#b83a28", lw=1.2)
        for nome, (a, b) in lim.items():
            ax[1].axvspan(a / fs - t0, b / fs - t0, color="#eee6d6" if nome.startswith("riposo") else "#f7f3ea", zorder=0)
            ax[1].text((a + b) / 2 / fs - t0, ax[1].get_ylim()[1], etich.get(nome, nome), ha="center", va="bottom",
                       fontsize=7)
        ax[1].axhline(0, color="#999", lw=0.6)
        ax[1].set_xlabel(t("an_secondi"))
        ax[1].set_ylabel("z")
        ax[1].set_title(t("an_pc_tit2"), loc="left", fontsize=10, pad=16)
    for a_ in ax:
        a_.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    png = f"{base}_rapporto.png"
    fig.savefig(png, dpi=95)
    plt.close(fig)
    # lettura in parole
    righe = []
    if migliore:
        righe.append(t("an_pc_migliore", c=t("compito_" + migliore), d=d[migliore]["indice"], s=SOGLIA_D))
    else:
        righe.append(t("an_pc_nessuno", s=SOGLIA_D))
    righe.append(t("an_pc_compiti", e="; ".join(f"{etich.get(b, b)} {d[b]['indice']}" for b in compiti) or "-"))
    righe.append(t("an_pc_alfa", e="; ".join(f"{etich.get(b, b)} {d[b]['alfa_nuca']}" for b in compiti) or "-"))
    d2 = d.get("riposo2", {}).get("indice")
    if d2 is not None:
        righe.append(t("an_pc_riposi", d=d2))
    scarti_compiti = [ris[b]["scarti"] for b in blocchi if b in ris]
    if scarti_compiti and float(np.mean(scarti_compiti)) >= 0.35:
        righe.append(t("an_pc_occhi", e=", ".join(f"{etich.get(k, k)} {round(100 * v['scarti'])}%"
                                                for k, v in ris.items())))
    der = segnale.deriva_contatto(eeg, fs, nomi)
    brutti = {k: v for k, v in der.items() if k in ("Fz", "FCz") and v["peggiorato_dal_minuto"] is not None}
    if brutti:
        righe.append(t("an_pc_contatto", e=", ".join(f"{k} ({v['peggiorato_dal_minuto']}')" for k, v in brutti.items())))
    righe.append(t("an_iaf", f=bande["iaf"], a=bande["alfa"][0], b=bande["alfa"][1]) if bande["iaf"] else t("an_iaf_no"))
    righe.append(t("an_pa_scarti", s=", ".join(f"{etich.get(k, k)} {round(100 * v['scarti'])}%" for k, v in ris.items())))
    L = [f"# {t('prova_att_titolo')} - {meta.get('utente', '')}, {meta.get('inizio', '')[:16].replace('T', ' ')}", ""]
    L += [f"- {r}" for r in righe]
    L += ["", "| | " + " | ".join(etich.get(b, b) for b in blocchi) + " |", "|---|" + "---|" * len(blocchi)]
    for k, et, _ in misure:
        L.append(f"| {et} | " + " | ".join(str(d.get(b, {}).get(k, "-")) for b in blocchi) + " |")
    L += ["", f"![]({Path(png).name})", "", t("an_pa_nota"), t("an_nota")]
    Path(f"{base}_rapporto.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    meta.update({"risultati_d": d, "bande_personali": bande, "compito_migliore": migliore, "deriva_contatto": der,
                 "scarti": {k: v["scarti"] for k, v in ris.items()}})
    with open(f"{base}.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2, default=float)
    return {"righe": righe, "d": d, "png": png, "migliore": migliore}


SOGLIA_D = 0.3


def rapporto_respiro(base, t_cicli):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from . import cuore
    base = Path(base)
    meta = json.load(open(f"{base}.json", encoding="utf-8"))
    E, errore_eeg = None, None
    if meta.get("eeg") and Path(f"{base}.csv").exists():      # casco acceso durante il Respiro
        try:
            E = eeg_respiro(base, meta, t_cicli)
        except Exception as e:                                  # l'EEG non deve mai fermare il rapporto del battito
            errore_eeg = str(e) or type(e).__name__
    p = Path(f"{base}_battito.csv")
    if not p.exists() and E is None:
        return None
    righe = list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []
    vals = [(float(r["tempo_unix"]), float(r["bpm"]), r["valido"] == "1") for r in righe]
    # Con gli intervalli veri battito per battito (fasce come la Polar H10) il battito si calcola da ognuno di essi,
    # come nel gioco: il battito al minuto della fascia e' una media che appiattisce l'onda del respiro.
    rr = Path(f"{base}_rr.csv")
    rr_righe = [(float(r["tempo_unix"]), float(r["rr_ms"])) for r in csv.DictReader(open(rr, encoding="utf-8"))] \
        if rr.exists() else []
    rr_veri = cuore.rr_battito_per_battito([x for _, x in rr_righe])
    if rr_veri:
        vals = cuore.battito_da_intervalli(rr_righe)
    if len(vals) < 5 and E is None:
        return None
    amp = cuore.ampiezze_per_ciclo(vals, t_cicli)
    t0 = vals[0][0] if vals else E["ta"]
    png = None
    if E is not None:
        try:
            png = _grafico_respiro_eeg(base, meta, vals, amp, t_cicli, E)
        except Exception as e:
            E, errore_eeg = None, f"grafico: {e}"
    if png is None:
        png = _grafico_respiro(base, meta, vals, amp, t_cicli, t0, plt)
    L = [f"# {t('an_resp_titolo')} - {meta.get('utente', '')}, {meta.get('inizio', '')[:16].replace('T', ' ')}", "",
         f"- {t('an_resp_fonte_rr' if rr_veri else 'an_resp_fonte_fascia')}",
         f"- {t('an_resp_ritmo', r=meta.get('ritmo'))}",
         f"- {t('an_resp_onda', m=f'{np.median([x for _, x in amp]):.1f}' if amp else '-')}"]
    if meta.get("battito_ascolto") is not None:
        L.append(f"- {t('an_resp_ascolto', b=meta['battito_ascolto'], o=meta.get('onda_ascolto') or '-')}")
        fine = [b for tt, b, ok in vals if ok and tt >= vals[-1][0] - 60]
        if fine:
            m = float(np.mean(fine))
            r_ = int(round(m - meta["battito_ascolto"]))
            diff = "0" if r_ == 0 else f"{r_:+d}".replace("-", "−")
            L.append(f"- {t('an_resp_fine', b=f'{m:.0f}', d=diff)}")
    if meta.get("onda_abituale") is not None:
        L.append(f"- {t('an_resp_abituale', o=meta['onda_abituale'])}")
    if meta.get("obiettivo"):
        L.append(f"- {t('an_resp_obiettivo', o=t('resp_modo_calmarsi'), c=meta.get('campanelle', 0), s=meta.get('secondi_premio', 0))}")
    if rr_righe:
        if rr_veri:
            v = cuore.rmssd([x for _, x in rr_righe])
            L.append(f"- RMSSD: {'-' if v is None else f'{v:.0f}'} ms")
        else:
            L.append(f"- {t('an_resp_rr_no')}")
    L += ["", f"![]({Path(png).name})"]
    if E is not None:
        L += ["", f"## {t('an_eeg_in_breve')}", "", " ".join(_in_breve(E["misure"])), "",
              f"## {t('an_eeg_misure')}", ""]
        for r, se, sp in _righe_eeg(E["misure"]):
            L.append(f"- {r}" + (f"  \n  *{t('an_eeg_semplice')}:* {se}" if se else "") + (f"  \n  {sp}" if sp else ""))
        L += ["", t("an_eeg_db_sp"), "", t("an_eeg_nota")]
        meta["eeg_rapporto"] = E["misure"]
    elif errore_eeg:
        L += ["", f"- {t('an_eeg_errore', e=errore_eeg)}"]
        meta["eeg_rapporto"] = {"errore": errore_eeg}
    Path(f"{base}_rapporto.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    meta["ampiezze_per_ciclo"] = [[round(a - t0, 1), round(x, 1)] for a, x in amp]
    meta["battito_rapporto_da"] = "intervalli" if rr_veri else "fascia"
    with open(f"{base}.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2, default=float)
    return png


def _grafico_respiro(base, meta, vals, amp, t_cicli, t0, plt):
    """Grafico del Respiro senza casco (com'era prima): battito e onda per respiro, asse in secondi."""
    fig, ax = plt.subplots(2, 1, figsize=(11, 6))
    ax[0].plot([v[0] - t0 for v in vals], [v[1] for v in vals], color="#b83a28", lw=1.4)
    for tc in t_cicli:
        ax[0].axvline(tc - t0, color="#d8d2c6", lw=0.6, zorder=0)
    ta, tg = meta.get("inizio_ascolto_unix"), meta.get("inizio_guida_unix")
    if ta and tg and tg > ta:                       # ascolto a respiro libero: il riferimento personale
        ax[0].axvspan(ta - t0, tg - t0, color="#eee6d6", zorder=0)
        ax[0].text((ta + tg) / 2 - t0, 0.97, t("resp_ascolto_breve"), ha="center", va="top", fontsize=8,
                   transform=ax[0].get_xaxis_transform(), color="#6b5a3a")   # dentro il grafico, sotto il titolo
    if meta.get("battito_ascolto"):
        ax[0].axhline(meta["battito_ascolto"], color="#777", ls="--", lw=0.9)
    ax[0].set_ylabel("bpm")
    ax[0].set_title(t("an_resp_tit1"), loc="left", fontsize=10)
    if amp:
        ax[1].bar([a - t0 for a, _ in amp], [x for _, x in amp], width=(t_cicli[1] - t_cicli[0]) * 0.7, color="#ba9248")
    ax[1].set_ylabel("bpm")
    ax[1].set_xlabel(t("an_secondi"))
    ax[1].set_title(t("an_resp_tit2"), loc="left", fontsize=10)
    for a in ax:
        a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    png = f"{base}_rapporto.png"
    fig.savefig(png, dpi=95)
    plt.close(fig)
    return png


# ====================================================================== EEG durante il Respiro
# Se durante il Respiro il casco e' acceso, salva.salva_respiro scrive accanto al .json il CSV grezzo della scheda e
# nel .json la chiave "eeg" (righe, frequenza, montaggio, fattore) con i marcatori 33 (inizio ascolto), 31 (inizio
# respiro) e 32 (fine). Qui: potenza per banda ogni 30 s rispetto all'ascolto, nuca e fronte, con i tratti disturbati
# esclusi (stessa Sentinella dei giochi, con le soglie della taratura del giorno se c'e'), e poche misure scelte dalla
# letteratura (riferimenti nei crediti). Scelte di progetto, non regole della letteratura: finestre di 2 s
# con passo 1 s, gruppi di 30 s, "oltre le oscillazioni dell'ascolto" se lo scarto supera una deviazione standard
# dei blocchi di 10 s dell'ascolto, fase del respiro solo con la guida e almeno 20 respiri puliti.
MARC_ASCOLTO, MARC_RESPIRO, MARC_FINE = 33, 31, 32
EEG_GRUPPO_S = 30.0
EEG_BLOCCO_S = 10.0
EEG_SATURO = 333000                 # valore grezzo della scheda oltre il quale l'ingresso e' saturo (come scheda.py)
FRONTE_EEG = ["Fz", "FCz"]
RESPIRI_MIN_FASE = 20


def _soglie_respiro(base, meta, nomi):
    """Soglie degli artefatti per la Sentinella: quelle salvate nella sessione, se ci sono; altrimenti l'ultima
    taratura dello stesso giorno, con gli stessi elettrodi, fatta prima della fine della sessione (archivio
    <dati>/<utente>/taratura_artefatti.json, lo stesso dei giochi); altrimenti None (tabella del montaggio)."""
    s = meta.get("soglie_artefatti")
    if isinstance(s, dict) and "lenta" in s:
        return s, s.get("fonte") or "sessione"
    try:
        from datetime import datetime, timedelta
        cart_app = Path(base).parent.parent                     # <dati>/<utente>/ryokan-respiro[-simulate]
        sim = "-simulate" if cart_app.name.endswith("-simulate") else ""
        p = cart_app.parent / f"taratura_artefatti{sim}.json"
        storia = json.load(open(p, encoding="utf-8")).get("storia", [])
        inizio = datetime.fromisoformat(meta["inizio"])
        fine = (inizio + timedelta(seconds=float(meta.get("ascolto_s") or 0) + float(meta.get("durata_s") or 0)
                                   + 60)).isoformat(timespec="seconds")
        cand = [r for r in storia if isinstance(r.get("soglie"), dict) and "lenta" in r["soglie"]
                and str(r.get("quando", ""))[:10] == meta["inizio"][:10] and str(r["quando"]) <= fine
                and (list(r["nomi"]) == list(nomi) if r.get("nomi") else r.get("montaggio") == segnale.NOME_MONTAGGIO)]
        if cand:
            r = cand[-1]
            return r["soglie"], r["soglie"].get("fonte") or f"{r.get('versione', '')} {r['quando']}"
    except Exception:
        pass
    return None, None


def _tempo_marcatore(cod, marc, tt, meta):
    i = np.where(np.round(marc) == cod)[0]
    if len(i):
        return float(tt[i[0]])
    for m in meta.get("marcatori") or []:
        if m.get("codice") == cod and m.get("tempo_unix"):
            return float(m["tempo_unix"])
    return None


def _binomiale_due_code(k, n):
    """p del test del segno: probabilita' di uno sbilanciamento almeno cosi' grande se i due esiti fossero alla pari."""
    from math import comb
    if n == 0:
        return 1.0
    k = max(k, n - k)
    return float(min(1.0, 2 * sum(comb(n, j) for j in range(k, n + 1)) / 2 ** n))


def _alfa_baricentro(f, P):
    """Frequenza dell'Alfa da spettri di finestre gia' scelte (finestre, canali, frequenze), solo pulite: spettro
    mediano delle finestre, tolto l'andamento 1/f stimato fuori da 7-14 Hz (come segnale.picco_alfa), poi baricentro
    della parte che sporge fra 7 e 13,5 Hz (centre of gravity, Klimesch 1999; Corcoran et al. 2018). Il baricentro e'
    piu' stabile del massimo quando l'Alfa e' un altopiano largo invece di un picco. None con meno di 20 finestre o
    se niente sporge di almeno 0,15 in log10 (circa +40%), come in segnale.picco_alfa."""
    if P.ndim != 3 or P.shape[0] < 20 or P.shape[1] == 0:
        return None
    Pm = np.median(P, axis=0).mean(axis=0)
    k = (f >= 2) & (f <= 40) & ((f < 7) | (f > 14))
    a, b = np.polyfit(np.log10(f[k]), np.log10(Pm[k] + 1e-12), 1)
    sel = (f >= 7) & (f <= 13.5)
    res = np.log10(Pm[sel] + 1e-12) - (a * np.log10(f[sel]) + b)
    i = int(np.argmax(res))
    if res[i] - np.median(res) < 0.15 or i in (0, len(res) - 1):
        return None
    w = np.clip(res, 0, None)
    return float((f[sel] * w).sum() / w.sum())


def eeg_respiro(base, meta, t_cicli=None):
    """Analisi dell'EEG registrato durante il Respiro. None se non c'e' EEG. Restituisce un dizionario con le serie
    per il grafico (tempi in secondi unix) e le misure per il testo."""
    base = Path(base)
    em = meta.get("eeg") or {}
    p = Path(f"{base}.csv")
    if not em or not p.exists():
        return None
    dati = np.loadtxt(p, delimiter=",", ndmin=2).T
    righe = em.get("righe") or {}
    fs = float(em.get("frequenza_campionamento") or 125)
    r_eeg = list(righe.get("eeg") or range(1, 9))
    if dati.shape[1] < int(60 * fs) or dati.shape[0] <= max(r_eeg):
        raise ValueError("registrazione EEG troppo corta o incompleta")
    raw = dati[r_eeg]
    eeg = raw / float(em.get("dividere_eeg_per") or 1.0)
    nomi = list((em.get("montaggio") or {}).values())[:len(r_eeg)]
    if len(nomi) != len(r_eeg):
        nomi = [segnale.MONTAGGIO.get(i + 1, f"ch{i + 1}") for i in range(len(r_eeg))]
    n_camp = eeg.shape[1]
    tt = dati[righe.get("tempo", 20)] if dati.shape[0] > righe.get("tempo", 20) else np.full(n_camp, np.nan)
    if not (np.all(np.isfinite(tt)) and tt[0] > 1e9 and tt[-1] > tt[0]):
        t_inizio = meta.get("inizio_ascolto_unix") or 0.0
        tt = t_inizio + np.arange(n_camp) / fs
    else:
        # Il CSV si salva con "%.10g": l'ora unix (10 cifre) perde i decimali e resta al secondo intero. Si ricostruisce
        # l'ora di ogni campione con una retta sui numeri di campione (+0,5 s: in media il troncamento toglie mezzo
        # secondo), se la pendenza e' plausibile; altrimenti si tiene l'ora salvata.
        ii = np.arange(n_camp)
        pend, quota0 = np.polyfit(ii, tt - tt[0], 1)
        if abs(pend * fs - 1) < 0.05:
            tt = tt[0] + quota0 + pend * ii + (0.5 if np.all(tt == np.round(tt)) else 0.0)
    tt = np.maximum.accumulate(tt)
    marc = dati[righe.get("marcatori", 21)] if dati.shape[0] > righe.get("marcatori", 21) else np.zeros(n_camp)
    r_gyro, r_acc = righe.get("giroscopio", [14, 15, 16]), righe.get("accelerometro", [11, 12, 13])
    gyro = segnale.giroscopio_gradi(dati[r_gyro]) if dati.shape[0] > max(r_gyro) else None
    acc = dati[r_acc] if dati.shape[0] > max(r_acc) else None

    # fasi: marcatori, poi i tempi del .json, poi la registrazione stessa
    ta = _tempo_marcatore(MARC_ASCOLTO, marc, tt, meta) or meta.get("inizio_ascolto_unix")
    tg = _tempo_marcatore(MARC_RESPIRO, marc, tt, meta) or meta.get("inizio_guida_unix")
    tf = _tempo_marcatore(MARC_FINE, marc, tt, meta)
    if tg is None and ta is not None and meta.get("ascolto_s"):
        tg = ta + float(meta["ascolto_s"])
    if tf is None and tg is not None and meta.get("durata_s"):
        tf = tg + float(meta["durata_s"])
    ta = float(ta) if ta is not None and tt[0] - 5 <= ta < tt[-1] else float(tt[0])
    tf = float(min(tf, tt[-1])) if tf is not None and tf > ta else float(tt[-1])
    ascolto_trovato = tg is not None and ta + 30 <= tg < tf
    if not ascolto_trovato:                      # niente ascolto: riferimento sui primi minuti (al massimo 2)
        tg = ta + min(120.0, (tf - ta) / 3)
    tg = float(tg)
    idx_t = lambda x: int(np.clip(np.searchsorted(tt, x), 0, n_camp))

    # elettrodi da escludere: piatti, saturi o con segnale enorme
    pul = segnale.pulisci(eeg, fs, 1.0, 40.0)
    n1 = int(fs)
    k1 = n_camp // n1
    sd_fin = pul[:, :k1 * n1].reshape(len(nomi), k1, n1).std(axis=2)
    sd_med = np.median(sd_fin, axis=1)
    sat = (np.abs(raw) >= EEG_SATURO).mean(axis=1)
    esclusi = {}
    for i, c in enumerate(nomi):
        if sat[i] > 0.2:
            esclusi[c] = "saturo"
        elif sd_med[i] < 0.3:
            esclusi[c] = "piatto"
        elif sd_med[i] > 100:
            esclusi[c] = "grande"
    ok = [i for i, c in enumerate(nomi) if c not in esclusi]
    nomi_ok = [nomi[i] for i in ok]
    if not ok:
        raise ValueError("nessun elettrodo utilizzabile")
    x_ok = eeg[ok]
    post = [j for j, c in enumerate(nomi_ok) if c in segnale.POSTERIORI]
    front = [j for j, c in enumerate(nomi_ok) if c in FRONTE_EEG]
    occhi = [j for j, c in enumerate(nomi_ok) if c in segnale.FRONTALI_OCCHI]

    # sentinella dei disturbi, tarata sui primi 30 s puliti dell'ascolto (dopo 3 s di assestamento)
    soglie, fonte_soglie = _soglie_respiro(base, meta, nomi)
    sent = segnale.Sentinella(fs, nomi_ok, soglie)
    a0 = idx_t(ta + 3)
    a1 = min(a0 + int(30 * fs), idx_t(tg) if ascolto_trovato else n_camp)
    if a1 - a0 < int(10 * fs):
        a1 = min(n_camp, a0 + int(30 * fs))
    sent.calibra(x_ok[:, a0:a1], None if gyro is None else gyro[:, a0:a1],
                 acc=None if acc is None else acc[:, a0:a1])
    s0 = idx_t(ta)
    k = (n_camp - s0) // n1
    dist_post = np.zeros(k, bool)
    dist_front = np.zeros(k, bool)
    motivi = []
    for w in range(k):
        a = s0 + w * n1
        sl = slice(a, a + n1)
        satw = (np.abs(raw[ok, sl]) >= EEG_SATURO).mean(axis=1)
        m, motivo = sent.maschera(x_ok[:, sl], None if gyro is None else gyro[:, sl], saturazione=satw,
                                  acc=None if acc is None else acc[:, sl])
        dist_post[w] = bool(m[post].any()) if post else True
        dist_front[w] = bool(m[front].any() or sent.ammicca(occhi)) if front else True
        motivi.append(motivo if m.any() else "")
    t1 = np.array([tt[min(s0 + w * n1, n_camp - 1)] for w in range(k)])

    # potenza nelle finestre da 2 s (passo 1 s), tolta la deriva lenta; pulita se lo sono le due meta'
    nw = k - 1
    if nw < 30:
        raise ValueError("registrazione EEG troppo corta")
    seg = np.stack([x_ok[:, s0 + w * n1:s0 + w * n1 + 2 * n1] for w in range(nw)])   # (finestre, canali, campioni)
    tc = np.arange(2 * n1) - (2 * n1 - 1) / 2
    seg = seg - seg.mean(-1, keepdims=True)
    seg = seg - ((seg * tc).sum(-1, keepdims=True) / (tc ** 2).sum()) * tc
    f, P = segnale.spettro(seg, fs)
    tw = t1[:nw] + 1.0                                                            # centro della finestra
    pul_post = ~(dist_post[:-1] | dist_post[1:])
    pul_front = ~(dist_front[:-1] | dist_front[1:])
    in_asc = (tw - 1.0 >= ta + 3) & (tw + 1.0 <= tg)
    in_pra = (tw - 1.0 >= tg + 10) & (tw + 1.0 <= tf)        # 10 s dopo l'inizio: il passaggio dalla voce alla guida

    # bande personali dalla frequenza dell'Alfa nell'ascolto (sole finestre pulite della nuca)
    iaf_a = _alfa_baricentro(f, P[pul_post & in_asc][:, post]) if post else None
    iaf_p = _alfa_baricentro(f, P[pul_post & in_pra][:, post]) if post else None
    bp = segnale.bande_personali(iaf_a)
    bande = {"delta": (1.0, 4.0), "theta": tuple(bp["theta_fm"]), "alfa": tuple(bp["alfa"]),
             "beta": (bp["alfa"][1], 30.0)}
    pot = {b: segnale.potenza(f, P, lo, hi) for b, (lo, hi) in bande.items()}       # (finestre, canali)
    regioni = {}
    for nome_r, ii, pulite in (("nuca", post, pul_post), ("fronte", front, pul_front)):
        if ii:
            regioni[nome_r] = {"canali": [nomi_ok[j] for j in ii], "pulite": pulite,
                               "pot": {b: v[:, ii].mean(axis=1) for b, v in pot.items()}}
    rif_ok = {r: int((d["pulite"] & in_asc).sum()) for r, d in regioni.items()}

    # serie ogni 30 s in dB rispetto all'ascolto
    bordi = np.arange(ta, tf + 1e-6, EEG_GRUPPO_S)
    if tf - bordi[-1] >= EEG_GRUPPO_S / 2:
        bordi = np.append(bordi, tf)
    gruppi = {}
    for r, d in regioni.items():
        rif = d["pulite"] & in_asc
        if rif.sum() < 20:                      # ascolto troppo disturbato: riferimento su tutta la sessione
            rif = d["pulite"]
        serie = {}
        for b, v in d["pot"].items():
            v0 = float(np.mean(v[rif])) if rif.any() else np.nan
            ys = []
            for g0, g1 in zip(bordi[:-1], bordi[1:]):
                sel = (tw >= g0) & (tw < g1)
                buone = sel & d["pulite"]
                ys.append(10 * np.log10(np.mean(v[buone]) / v0) if buone.sum() >= max(5, 0.3 * sel.sum()) else np.nan)
            serie[b] = np.array(ys, float)
        gruppi[r] = serie
    centri = (bordi[:-1] + bordi[1:]) / 2

    def cambio(r, num, den=None, quando=None):
        """(dB pratica meno ascolto, d sui blocchi di 10 s dell'ascolto) per una banda o un rapporto."""
        if r not in regioni:
            return None, None
        d = regioni[r]
        v = d["pot"][num] if den is None else d["pot"][num] / np.maximum(d["pot"][den], 1e-12)
        a = d["pulite"] & in_asc
        q = d["pulite"] & in_pra & (np.ones_like(in_pra) if quando is None else (tw >= quando))
        if a.sum() < 20 or q.sum() < 20:
            return None, None
        lv = 10 * np.log10(np.maximum(v, 1e-12))
        db = float(np.mean(lv[q]) - np.mean(lv[a]))
        blocchi = [np.mean(lv[a & (tw >= b0) & (tw < b0 + EEG_BLOCCO_S)])
                   for b0 in np.arange(ta + 3, tg, EEG_BLOCCO_S) if (a & (tw >= b0) & (tw < b0 + EEG_BLOCCO_S)).sum() >= 4]
        sd = float(np.std(blocchi, ddof=1)) if len(blocchi) >= 4 else None
        return round(db, 1), (None if not sd else round(db / sd, 2))

    mis = {"bande": {b: [round(lo, 2), round(hi, 2)] for b, (lo, hi) in bande.items()},
           "iaf_ascolto": None if iaf_a is None else round(iaf_a, 2),
           "iaf_pratica": None if iaf_p is None else round(iaf_p, 2),
           "alfa_nuca": cambio("nuca", "alfa"), "theta_fronte": cambio("fronte", "theta"),
           "theta_alfa_nuca": cambio("nuca", "theta", "alfa"),
           "theta_alfa_nuca_fine": cambio("nuca", "theta", "alfa", quando=tf - 180) if tf - tg >= 360 else (None, None),
           "esclusi": esclusi, "canali_nuca": regioni.get("nuca", {}).get("canali", []),
           "canali_fronte": regioni.get("fronte", {}).get("canali", []), "fonte_soglie": fonte_soglie,
           "ascolto_trovato": bool(ascolto_trovato), "ascolto_pulito_s": rif_ok}
    dist = np.zeros(k, bool)                      # disturbato su almeno una delle regioni che si possono misurare
    for r_, d_ in (("nuca", dist_post), ("fronte", dist_front)):
        if r_ in regioni:
            dist |= d_
    if not regioni:
        dist = np.ones(k, bool)
    in_a1, in_p1 = (t1 >= ta) & (t1 < tg), (t1 >= tg) & (t1 < tf)
    mis["disturbato_ascolto"] = round(100 * float(dist[in_a1].mean())) if in_a1.any() and regioni else None
    mis["disturbato_pratica"] = round(100 * float(dist[in_p1].mean())) if in_p1.any() and regioni else None
    conta = {}
    for mo in motivi:
        if mo:
            conta[mo] = conta.get(mo, 0) + 1
    mis["motivo"] = max(conta, key=conta.get) if conta else None

    # Alfa della nuca e fase del respiro (solo con la guida: le fasi sono quelle della luna, non il respiro misurato)
    cicli = [float(c) for c in (t_cicli if t_cicli is not None and len(t_cicli) else meta.get("inizi_inspirazione") or [])]
    mis["fase"] = {"calcolata": False, "motivo": "senza_guida"}
    if len(cicli) >= 2 and "nuca" in regioni:
        log_g = (meta.get("ricerca_calma") or {}).get("respiri") or []
        qi0 = float(meta.get("quota_inspira") or 0.4)

        def quota(c):
            prima = [r_ for r_ in log_g if r_[0] <= c + 0.5]
            return float(prima[-1][2]) if prima else qi0
        d = regioni["nuca"]
        diffs = []
        for c0, c1 in zip(cicli[:-1], cicli[1:]):
            if not (tg <= c0 and c1 <= tf) or not (3.0 <= c1 - c0 <= 30.0):
                continue
            cambio_fase = c0 + quota(c0) * (c1 - c0)
            ins = d["pulite"] & (tw - 1.0 >= c0) & (tw + 1.0 <= cambio_fase)
            esp = d["pulite"] & (tw - 1.0 >= cambio_fase) & (tw + 1.0 <= c1)
            if ins.any() and esp.any():
                diffs.append(10 * np.log10(np.mean(d["pot"]["alfa"][esp]) / np.mean(d["pot"]["alfa"][ins])))
        if len(diffs) >= RESPIRI_MIN_FASE:
            pos = int(np.sum(np.array(diffs) > 0))
            mis["fase"] = {"calcolata": True, "db": round(float(np.median(diffs)), 2), "piu_alto": pos,
                           "respiri": len(diffs), "p": round(_binomiale_due_code(pos, len(diffs)), 3)}
        else:
            mis["fase"] = {"calcolata": False, "motivo": "pochi_respiri", "respiri": len(diffs)}
    return {"ta": ta, "tg": tg, "tf": tf, "ascolto_trovato": ascolto_trovato, "t1": t1, "dist_post": dist_post,
            "dist_front": dist_front, "centri": centri, "gruppi": gruppi, "regioni": list(regioni),
            "bande": bande, "misure": mis}


# colori del gioco (grafica.py): GRIGIO, ORO_TESTO, INDACO, VERDE_OK; il vermiglio resta ai segni del gioco
_COLORI_BANDE = {"delta": ("#685e58", ":", "o"), "theta": ("#7a5418", "--", "s"), "alfa": ("#2c3e60", "-", "o"),
                 "beta": ("#38683c", "-.", "^")}
_INCHIOSTRO, _INK2, _CARTA, _CARTA2, _ORO = "#222024", "#4e4846", "#f1eadb", "#e8dfcc", "#ba9248"


def _dec(s):
    """Virgola decimale in italiano, francese e spagnolo."""
    from .lingua import attuale
    return s if attuale() == "en" else s.replace(".", ",")


def _fmt(v, segno=True):
    if v is None:
        return "-"
    v = 0.0 if abs(v) < 0.05 else v                  # niente "-0.0"
    return _dec(f"{v:+.1f}" if segno and v else f"{v:.1f}").replace("-", "−")


def _verso(db, d=None, soglia=1.0):
    """su, giu o simile: cambia se supera le oscillazioni dell'ascolto (d) o, senza d, la soglia in dB."""
    if db is None:
        return None
    if (abs(d) < 1) if d is not None else (abs(db) < soglia):
        return "simile"
    return "su" if db > 0 else "giu"


def _fonte_leggibile(f):
    """La fonte delle soglie nella lingua del rapporto (taratura.py la salva in italiano)."""
    import re
    if not f:
        return t("an_tabella")
    r = re.match(r"taratura (\w+) del (\S+ \S+)", str(f))
    if r:
        tipo = t("an_eeg_tar_" + r.group(1))
        return t("an_eeg_tar_del", v=r.group(1) if tipo.startswith("an_eeg_tar_") else tipo, q=r.group(2))
    if str(f).startswith("valori di partenza"):
        return t("an_tabella")
    return str(f)


def _semplici(m):
    """Frasi in parole semplici per ogni misura: {nome: frase}. Sempre al condizionale e con piu' possibilita',
    come dice la letteratura citata nelle spiegazioni; le soglie sono le stesse delle righe tecniche."""
    S = {}
    v = _verso(*m["alfa_nuca"])
    if v:
        S["alfa"] = t("an_eeg_s_alfa_" + v)
    if m["iaf_ascolto"] is not None and m["iaf_pratica"] is not None:
        S["iaf"] = t("an_eeg_s_iaf_" + _verso(m["iaf_pratica"] - m["iaf_ascolto"], soglia=0.5))
    v = _verso(*m["theta_fronte"])
    if v:
        S["theta"] = t("an_eeg_s_theta_" + v)
    v = _verso(*m["theta_alfa_nuca"])
    u = m["theta_alfa_nuca_fine"][0]
    if u is not None and u >= 1.5:              # sale verso la fine: il segno di sonnolenza che conta di piu'
        v = "su"
    if v:
        S["ta"] = t("an_eeg_s_ta_" + v)
    fa = m["fase"]
    if fa.get("calcolata"):
        S["fase"] = t("an_eeg_s_fase_no") if fa["p"] >= 0.05 else t("an_eeg_s_fase_" + ("esp" if fa["db"] > 0 else "ins"))
    dp = m.get("disturbato_pratica")
    if dp is not None:
        mot = t("disturbo_" + m["motivo"]) if m.get("motivo") else "-"
        S["dist"] = t("an_eeg_s_dist_molto", m=mot) if dp > 33 else t("an_eeg_s_dist_poco")
    return S


def _in_breve(m):
    """Due o tre frasi in cima al rapporto: disturbi se pesanti, l'Alfa della nuca, la sonnolenza o la Theta."""
    S = _semplici(m)
    F = []
    if (m.get("disturbato_pratica") or 0) > 33:
        F.append(S["dist"])
    if "alfa" in S:
        F.append(S["alfa"])
    if "ta" in S and _verso(*m["theta_alfa_nuca"]) != "simile" or (m["theta_alfa_nuca_fine"][0] or 0) >= 1.5:
        F.append(S["ta"])
    elif "theta" in S and _verso(*m["theta_fronte"]) != "simile":
        F.append(S["theta"])
    return F + [t("an_eeg_chiusa")]


def _righe_eeg(m, breve=False):
    """Righe del testo: (riga con il valore, spiegazione). breve=True: solo le righe con il valore (per il grafico)."""
    oltre = lambda d: "" if d is None else " (" + t("an_eeg_oltre" if abs(d) >= 1 else "an_eeg_entro") + ")"
    # {o}: "(oltre/entro le oscillazioni dell'ascolto)" subito dopo il valore a cui si riferisce
    S = _semplici(m)
    pc = lambda v: "-" if v is None else str(int(round(v)))
    R = []
    if not m["ascolto_trovato"]:
        R.append((t("an_eeg_rif_inizio"), None, None))
    a_db, a_d = m["alfa_nuca"]
    R.append((t("an_eeg_alfa", c=", ".join(m["canali_nuca"]) or "-", v=_fmt(a_db), o=oltre(a_d)), S.get("alfa"),
              t("an_eeg_alfa_sp")))
    R.append((t("an_eeg_iaf", a=_fmt(m["iaf_ascolto"], False), p=_fmt(m["iaf_pratica"], False)), S.get("iaf"),
              t("an_eeg_iaf_sp")))
    f_db, f_d = m["theta_fronte"]
    R.append((t("an_eeg_theta_f", c=", ".join(m["canali_fronte"]) or "-", v=_fmt(f_db), o=oltre(f_d)), S.get("theta"),
              t("an_eeg_theta_f_sp")))
    r_db, r_d = m["theta_alfa_nuca"]
    u_db, _ = m["theta_alfa_nuca_fine"]
    riga_ta = (t("an_eeg_ta", v=_fmt(r_db), u=_fmt(u_db), o=oltre(r_d)) if u_db is not None
               else t("an_eeg_ta_corta", v=_fmt(r_db), o=oltre(r_d)))
    R.append((riga_ta, S.get("ta"), t("an_eeg_ta_sp")))
    fa = m["fase"]
    if fa.get("calcolata"):
        v = _dec(f"{fa['db']:+.2f}")
        if breve:                                   # nel grafico niente p: sta nel rapporto scritto
            riga = t("an_eeg_fase_breve", v=v, k=fa["piu_alto"], n=fa["respiri"])
        else:
            riga = t("an_eeg_fase", v=v, k=fa["piu_alto"], n=fa["respiri"],
                     p="< " + _dec("0.001") if fa["p"] < 0.001 else "= " + _dec(f"{fa['p']:.3f}"))
        R.append((riga, S.get("fase"), t("an_eeg_fase_sp")))
    else:
        R.append((t("an_eeg_fase_no", m=t("an_eeg_fase_" + fa.get("motivo", "senza_guida"), n=RESPIRI_MIN_FASE)),
                  None, t("an_eeg_fase_sp")))
    mot = t("disturbo_" + m["motivo"]) if m.get("motivo") else "-"
    R.append((t("an_eeg_disturbi", a=pc(m["disturbato_ascolto"]), p=pc(m["disturbato_pratica"]), m=mot), S.get("dist"),
              t("an_eeg_disturbi_sp")))
    if m["esclusi"]:
        R.append((t("an_eeg_esclusi", e=", ".join(f"{k} ({t('an_eeg_escl_' + v)})" for k, v in m["esclusi"].items())),
                  None, None))
    R.append((t("an_eeg_taratura", f=_fonte_leggibile(m.get("fonte_soglie"))), None, None))
    return R


def _grafico_respiro_eeg(base, meta, vals, amp, t_cicli, E):
    """Un solo grafico per il Respiro con il casco: battito, onda per respiro, EEG della nuca e della fronte, misure.
    Asse comune in minuti dall'inizio dell'ascolto."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    from .config import CARTELLA_PACCHETTO
    famiglia = "DejaVu Sans"
    try:
        for nome_f in ("SourceSans3-Regular.ttf", "SourceSans3-SemiBold.ttf"):
            font_manager.fontManager.addfont(str(CARTELLA_PACCHETTO / "risorse" / "fonti" / nome_f))
        famiglia = "Source Sans 3"
    except Exception:
        pass
    plt.rcParams.update({"font.family": famiglia, "axes.unicode_minus": True})
    carta, inchiostro = _CARTA, _INCHIOSTRO
    PT = 12.5          # a 95 punti per pollice: 12,5 pt = 16,5 px (testo da leggere, minimo 15 px)
    t0 = E["ta"]
    # righe del pannello di testo, a capo sulla larghezza della figura
    def a_capo(testo, pt, largo_px=930):
        """A capo misurando la larghezza vera con il carattere del grafico (a 95 punti per pollice)."""
        try:
            from PIL import ImageFont
            fnt = ImageFont.truetype(str(CARTELLA_PACCHETTO / "risorse" / "fonti" / "SourceSans3-Regular.ttf"),
                                     round(pt * 95 / 72))
            largo = lambda x: fnt.getlength(x)
        except Exception:
            largo = lambda x: len(x) * pt * 95 / 72 * 0.5
        out, riga = [], ""
        for parola in testo.split():
            prova = (riga + " " + parola).strip()
            if riga and largo(prova) > largo_px:
                out.append(riga)
                riga = parola
            else:
                riga = prova
        return out + ([riga] if riga else [])
    righe_txt = [("tit", t("an_eeg_in_breve"))]
    for fr in _in_breve(E["misure"]):
        righe_txt += [("breve", x) for x in a_capo(fr, PT)]
    righe_txt += [("vuoto", ""), ("tit", t("an_eeg_misure"))]
    for r, se, _ in _righe_eeg(E["misure"], breve=True):
        righe_txt += [("val", x) for x in a_capo(r, PT)]
        if se:
            righe_txt += [("semp", x) for x in a_capo(se, 12, 900)]
    righe_txt += [("vuoto", "")] + [("nota", x) for x in a_capo(t("an_eeg_db_breve"), 11.5)]
    PASSO_IN = 0.245
    mn = lambda x: (np.asarray(x, float) - t0) / 60.0
    pannelli = ["battito"] + (["onda"] if amp else []) + [r for r in ("nuca", "fronte") if r in E["regioni"]] + ["testo"]
    alt = {"battito": 2.3, "onda": 1.5, "nuca": 2.9, "fronte": 2.9, "testo": 1.65 + PASSO_IN * len(righe_txt)}
    fig, ax = plt.subplots(len(pannelli), 1, figsize=(11, sum(alt[p] for p in pannelli) + 0.6),
                           gridspec_kw={"height_ratios": [alt[p] for p in pannelli]}, facecolor=carta)
    ax = dict(zip(pannelli, np.atleast_1d(ax)))
    xmax = mn(E["tf"]) + 0.2
    righe_marc = [(E["ta"], t("resp_ascolto_breve")), (E["tg"], t("an_eeg_m_respiro")), (E["tf"], t("an_eeg_m_fine"))]
    for nome, a in ax.items():
        a.set_facecolor(carta)
        if nome == "testo":
            continue
        a.set_xlim(-0.2, xmax)
        if E["ascolto_trovato"]:
            a.axvspan(0, mn(E["tg"]), color=_CARTA2, zorder=0, lw=0)
        for x, _ in righe_marc:
            a.axvline(mn(x), color=inchiostro, ls=":", lw=0.9, zorder=1)
        a.spines[["top", "right"]].set_visible(False)
        a.tick_params(colors=_INK2, labelsize=11)
    a = ax["battito"]
    for tc_ in t_cicli:
        a.axvline(mn(tc_), color="#d8d2c6", lw=0.6, zorder=0)
    if vals:
        a.plot(mn([v[0] for v in vals]), [v[1] for v in vals], color=inchiostro, lw=1.2)
    if meta.get("battito_ascolto"):
        a.axhline(meta["battito_ascolto"], color="#777", ls="--", lw=0.9)
    for x, et in righe_marc:
        a.text(mn(x), 1.0, " " + et + " ", transform=a.get_xaxis_transform(), fontsize=11, va="bottom",
               ha="right" if x == E["tf"] else "left", color=inchiostro)
    a.set_ylabel("bpm", fontsize=11.5, color=_INK2)
    a.set_title(t("an_resp_tit1"), loc="left", fontsize=PT, color=inchiostro, pad=18)
    if "onda" in ax:
        w = (t_cicli[1] - t_cicli[0]) / 60 * 0.7 if len(t_cicli) > 1 else 0.1
        ax["onda"].bar(mn([q for q, _ in amp]), [x for _, x in amp], width=w, color=_ORO)
        ax["onda"].set_ylabel("bpm", fontsize=11.5, color=_INK2)
        ax["onda"].set_title(t("an_resp_tit2"), loc="left", fontsize=PT, color=inchiostro)
    tt1 = mn(E["t1"])
    legenda = None
    for r in ("nuca", "fronte"):
        if r not in ax:
            continue
        a = ax[r]
        serie = E["gruppi"][r]
        tutti = np.concatenate([v[np.isfinite(v)] for v in serie.values()] + [np.array([0.0])])
        lim = max(3.0, min(12.0, float(np.ceil(np.max(np.abs(tutti)) + 0.5))))
        a.set_ylim(-lim, lim)
        dist = E["dist_post" if r == "nuca" else "dist_front"]
        a.fill_between(tt1, -lim, lim, where=dist, step="post", color="#b9b2a6", alpha=0.55, lw=0, zorder=0,
                       label=t("an_eeg_disturbato"))
        a.axhline(0, color="#777", lw=0.8)
        for b, v in serie.items():
            col, ls, mk = _COLORI_BANDE[b]
            lo, hi = E["bande"][b]
            a.plot(mn(E["centri"]), v, color=col, ls=ls, marker=mk, ms=4, lw=1.8 if b == "alfa" else 1.3,
                   label=_dec(f"{t('an_eeg_b_' + b)} {round(lo, 1):g}-{round(hi, 1):g} Hz") + ": " + t(f"an_eeg_b_{b}_sig"))
        a.set_ylabel(t("an_eeg_db"), fontsize=11.5, color=_INK2)
        can = ", ".join(E["misure"]["canali_" + r])
        a.set_title(t("an_eeg_tit_" + r, c=can), loc="left", fontsize=PT, color=inchiostro)
        if r == E["regioni"][0]:                # una legenda sola, in cima alla parte del testo
            legenda = a.get_legend_handles_labels()
    from matplotlib.ticker import FuncFormatter
    numeri = FuncFormatter(lambda v, _: _dec(f"{v:g}").replace("-", "−"))
    for nome, a_ in ax.items():
        if nome != "testo":
            a_.xaxis.set_major_formatter(numeri)
            a_.yaxis.set_major_formatter(numeri)
    ultimo = [p for p in pannelli if p != "testo"][-1]
    ax[ultimo].set_xlabel(t("an_eeg_minuti_ascolto"), color=inchiostro, fontsize=11.5)
    a = ax["testo"]
    a.axis("off")
    h_in = alt["testo"]
    y = 1.0
    if legenda is not None:
        a.legend(*legenda, loc="upper left", bbox_to_anchor=(0.0, 1.0), ncol=2, fontsize=11.5, frameon=False,
                 borderaxespad=0.0, handlelength=2.6, columnspacing=2.4, labelcolor=inchiostro).set_in_layout(False)
        y = 1.0 - 1.5 / h_in
    stile = {"tit": (13, inchiostro, "semibold", 0.0), "breve": (PT, inchiostro, "normal", 0.0),
             "val": (PT, inchiostro, "normal", 0.0), "semp": (12, _INK2, "normal", 0.022),
             "nota": (11.5, _INK2, "normal", 0.0), "vuoto": (PT, inchiostro, "normal", 0.0)}
    for tipo, testo in righe_txt:
        fs, col, peso, rientro = stile[tipo]
        if testo:
            a.text(rientro, y, testo, transform=a.transAxes, fontsize=fs, va="top", color=col,
                   fontweight=peso).set_in_layout(False)
        y -= (PASSO_IN * (0.6 if tipo == "vuoto" else 1.0)) / h_in
    fig.tight_layout()
    png = f"{base}_rapporto.png"
    fig.savefig(png, dpi=95, facecolor=carta)
    plt.close(fig)
    return png
