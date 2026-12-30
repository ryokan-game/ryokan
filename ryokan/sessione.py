# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Logica di una partita di Temari (quiete) o Lanterna (concentrazione), indipendente dalla grafica.

Bande personali: alla fine dei primi 30 s di riposo si stima il picco Alfa individuale sulla nuca
(segnale.picco_alfa) e da li' le bande (segnale.bande_personali); senza picco chiaro restano 8-12 e 4-7 Hz.

Lanterna: la concentrazione e' definita come tenere vivo un compito
mentale silenzioso (parole con una lettera, cose di una categoria, conto all'indietro), scelto o inventato da chi gioca:
restare sul compito invece di scivolare nella calma, nel sonno o nei pensieri vaganti.
- Indice di concentrazione = PESO_ALFA x (meno z dell'Alfa della nuca) + PESO_THETA x (z della Theta frontale mediana
  meno z della Theta della nuca), tutto rispetto al riposo senza compito.
  L'Alfa della nuca (O1, O2, Pz, banda personale) scende quando la mente si impegna su qualcosa e sale con la calma, la
  sonnolenza e la mente che vaga: e' il segnale piu' coerente nelle registrazioni di prova (compiti di parole e
  categorie contro riposo, ritorno al compito dopo una distrazione segnata con un pulsante). Con l'attenzione rivolta
  all'interno l'Alfa puo' anche salire secondo il compito (Magosso et al. 2019; Benedek et al. 2014): nelle
  stesse prove il conto all'indietro la faceva salire, per questo la guida consiglia parole o categorie.
  La Theta frontale mediana (Fz, FCz, 4..min(8, IAF-2) Hz) sale con lo sforzo mentale e la memoria di lavoro; la Theta
  che sale su tutta la testa, soprattutto dietro, accompagna mente che vaga e sonnolenza (Braboszcz e Delorme 2011;
  Rodriguez-Larios et al. 2021): conta solo la Theta che sale davanti piu' che dietro.
  Pesi uguali: il gioco e' per chiunque, e i due segnali sono quelli che la letteratura lega piu' spesso all'impegno
  mentale; nelle registrazioni di prova pesi 2 e 1 davano quasi lo stesso risultato. [scelta di progetto]
- Penalita' per la sonnolenza: se la Theta della nuca supera di SOGLIA_SONNO deviazioni standard il riposo, niente
  premio (inibizione fissa, non adattata durante la partita) e la lanterna si abbassa.
- Misure provate e lasciate fuori: la potenza 12-15 Hz su Cz (nelle registrazioni segue l'Alfa e non ha un picco suo),
  il numero di ammiccamenti (sale sia con i compiti verbali sia con la mente che vaga, e scende nella calma) e l'indice
  di impegno beta / (alfa + theta) di Pope et al. (1995), che non distingueva compito e riposo: si registra soltanto.
- Niente premio se Fz/FCz o la nuca sono disturbati, o con sforzo di denti o fronte.
- Contatto della fronte: Fz e' l'elettrodo piu' fragile, e un
  contatto che peggiora alza le bande basse e potrebbe far scattare il premio per motivi tecnici. Il ronzio di rete
  (50 o 60 Hz) su Fz e FCz si confronta con quello del riposo: se la mediana degli ultimi 10 s supera il riposo di
  segnale.SOGLIA_DERIVA_LOG10 (4 volte, lo stesso criterio del rapporto), il premio e' sospeso (motivo "contatto").
- Prova del compito (30 s): d dell'indice rispetto al riposo; sotto 0,3 la risposta si segnala come debole.

Fasi: "pronto" -> "riposo" (occhi aperti, sguardo morbido: soglie e sentinella) -> ["istruzioni" -> "compito" ->
"pausa" nella Lanterna] -> "manche" k -> "pausa" -> ... -> "finito". La grafica chiama tick() a ogni fotogramma e legge premio, artefatto, vicino().

Soglie. Ogni ripresa ha un pavimento preso dal riposo: un quantile dei valori del riposo che cresce da una ripresa
all'altra (DIFFICOLTA, secondo il livello scelto nelle Impostazioni). La soglia non scende mai sotto il pavimento e
si adatta solo verso l'alto: ogni 10 s, se negli ultimi 30 s la misura ha superato la soglia piu' spesso
dell'obiettivo + 0,15 (contando solo i momenti non bloccati dalle inibizioni), la soglia sale di al massimo 0,12 verso
il valore che darebbe l'obiettivo. Cosi' il premio arriva solo facendo meglio del proprio riposo, e sempre un po'
meglio da una ripresa all'altra. Le inibizioni (Theta della nuca) restano fisse dal riposo.
"""
import time
from datetime import datetime

import numpy as np

from . import segnale

PASSO_S = 0.25
FINESTRA_S = 1.0
# Nelle riprese il premio si decide sulla media degli ultimi LISCIO_S secondi puliti (misura, inibizioni, impegno), non
# sul singolo passo da un quarto di secondo. Nelle registrazioni di prova la misura del passo cambiava quasi a caso da
# un secondo all'altro e il premio si accendeva e spegneva ogni mezzo secondo; con la soglia che lo tiene acceso per
# circa meta' del tempo, la palla restava in volo comunque (357 s su 360). [scelta di progetto]
LISCIO_S = 3.0


def liscia_riposo(valori):
    """I pavimenti si prendono dal riposo lisciato come il premio (media mobile di LISCIO_S secondi): una media ha meno
    dispersione dei singoli passi, e un quantile alto dei passi grezzi sarebbe un traguardo molto piu' difficile per
    la misura liscia (in una Lanterna di prova: 10% e 0% di premio nelle riprese 2 e 3 invece di 26% e 18%)."""
    k = int(round(LISCIO_S / PASSO_S))
    if len(valori) < 2 * k:
        return list(valori)
    return [float(x) for x in np.convolve(np.asarray(valori, float), np.ones(k) / k, mode="valid")]
CALIBRA_S = 30
COMPITO_S = 30
CONTROLLO_SOGLIA_S = 10
SOTTO_OBIETTIVO, SOPRA_OBIETTIVO = 0.10, 0.15
PASSO_SOGLIA = 0.12

MODALITA = {
    # quiete: Alfa posteriore che SALE; inibizione sul rapporto Theta/Alfa della nuca (sonnolenza, mente che vaga)
    "temari": {"verso": "su", "indice": "alfa", "inibisci": [{"banda": "theta", "sopra": 0.20}],
               "obiettivo": 0.55, "app": "ryokan-temari"},
    # concentrazione su un compito mentale: Theta frontale mediana che sale piu' di quella della nuca;
    # inibizione fissa: Theta della nuca molto sopra il riposo (sonnolenza, mente che vaga)
    "lanterna": {"verso": "su", "indice": "attenzione", "inibisci": [{"banda": "theta_nuca", "sopra": None}],
                 "inib_fisse": [1.0], "obiettivo": 0.65, "app": "ryokan-lanterna"},
}
MARC = {"inizio_riposo": 1, "fine_riposo": 2, "inizio_compito": 5, "fine_compito": 6,
        "inizio_manche": 3, "fine_manche": 4, "fine": 8, "interruzione": 9}
SOGLIA_RISPOSTA_THETA = 0.3      # deviazioni standard sopra il riposo nella prova del compito [scelta di progetto]
SOGLIA_SONNO = 1.0               # Lanterna: Theta della nuca in z oltre cui non si premia [scelta di progetto]
BANDA_BETA = (13.0, 22.0)        # beta dell'indice di impegno (Pope et al., 1995), solo registrato
PESO_ALFA, PESO_THETA = 0.5, 0.5   # Lanterna: pesi di partenza delle due parti dell'indice, alla pari
# Pesi personali [scelte di progetto]: ogni prova del compito (e ogni blocco della prova dei compiti) dice di quanto,
# in chi gioca, l'Alfa della nuca e' scesa e la Theta della fronte e' salita rispetto al riposo (d). I pesi seguono la
# media di queste risposte, pesata per i secondi di compito puliti e tirata verso una risposta di partenza uguale per
# le due parti (PRIORE_D, che vale come PRIORE_S secondi di prove): il peso dell'Alfa e' 0,5 piu' la differenza fra
# le due stime. Con poche prove i pesi restano quasi alla pari e si spostano piano. Nessuna parte scende sotto PESO_MIN, cosi' una serie di prove storte non spegne un segnale.
PRIORE_D, PRIORE_S, PESO_MIN = 0.3, 120.0, 0.2
RISPOSTE_TENUTE = 30


def pesi_personali(risposte):
    """(peso Alfa, peso Theta, dettagli) dalle risposte passate: [{"secondi", "d_alfa_giu", "d_theta"}]."""
    st = {"alfa": [0.0, 0.0], "theta": [0.0, 0.0]}
    for r in (risposte or [])[-RISPOSTE_TENUTE:]:
        s_ = float(r.get("secondi") or 0)
        for k, c in (("alfa", "d_alfa_giu"), ("theta", "d_theta")):
            if r.get(c) is not None and s_ > 0:
                st[k][0] += s_ * float(r[c])
                st[k][1] += s_
    stima = {k: (v[0] + PRIORE_S * PRIORE_D) / (v[1] + PRIORE_S) for k, v in st.items()}
    # il peso si sposta della differenza fra le due risposte stimate (0,1 di d in piu' = 0,1 di peso in piu'), non del
    # loro rapporto: con due risposte entrambe vicine a zero un rapporto salterebbe da un estremo all'altro
    wa = min(1 - PESO_MIN, max(PESO_MIN, 0.5 + (stima["alfa"] - stima["theta"])))
    return wa, 1 - wa, {"stima_alfa": round(stima["alfa"], 3), "stima_theta": round(stima["theta"], 3),
                        "secondi_alfa": round(st["alfa"][1]), "secondi_theta": round(st["theta"][1])}
# Livelli di difficolta' [scelte di progetto]: quantili del riposo che fanno da pavimento nelle riprese 1, 2, 3 (dalla
# quarta in poi vale l'ultimo).
DIFFICOLTA = {
    "facile": {"quantili": (0.50, 0.55, 0.60)},
    "normale": {"quantili": (0.55, 0.62, 0.70)},
    "difficile": {"quantili": (0.62, 0.70, 0.80)},
}


class Soglie:
    def __init__(self, p):
        self.p = p
        self.principale, self.inib = None, []
        self.minimi = []                # Lanterna: valori che non devono scendere sotto (indice di impegno)
        self.pavimento = None

    def inibizioni_dal_riposo(self, valori):
        """Inibizioni fisse dal riposo: Temari quantile della Theta della nuca, Lanterna z fisso."""
        if self.p.get("inib_fisse"):
            self.inib = [float(x) for x in self.p["inib_fisse"]]
        else:
            self.inib = [float(np.quantile([x[1][j] for x in valori], 1 - i["sopra"]))
                         for j, i in enumerate(self.p["inibisci"])]

    def non_inibito(self, m):
        return all(x < s for x, s in zip(m[1], self.inib)) and \
            all(x >= s for x, s in zip(m[2] if len(m) > 2 else [], self.minimi))

    def alza_a(self, valore):
        """La soglia sale al valore dato se e' piu' alta; non scende mai."""
        if self.principale is None or valore > self.principale:
            self.principale = float(valore)

    def principale_ok(self, m):
        return m[0] > self.principale if self.p["verso"] == "su" else m[0] < self.principale

    def premia(self, m):
        return self.principale_ok(m) and self.non_inibito(m)


class Partita:
    def __init__(self, sorgente, modalita, imp, soglie_artefatti=None, onesta=None):
        self.sc = sorgente
        self.k = modalita
        self.p = MODALITA[modalita]
        self.imp = imp
        self.n_manche = int(imp["manche"])
        self.manche_s = float(imp["manche_minuti"]) * 60
        self.riposo_s = float(imp["riposo_s"])
        nomi = sorgente.nomi
        self.idx_post = [nomi.index(c) for c in segnale.POSTERIORI if c in nomi]
        self.idx_front = [nomi.index(c) for c in segnale.FRONTALI_OCCHI if c in nomi]
        self.idx_fz = [nomi.index(c) for c in ("Fz", "FCz") if c in nomi]
        self.bande = segnale.bande_personali(None)
        self.comp = []                  # lanterna: (fase, alfa nuca, theta frontale, theta nuca) a riposo e compito
        self.norm = None                # lanterna: medie e deviazioni del riposo
        self.sonno = False              # lanterna: Theta della nuca oltre la soglia
        self.storia_risposte = []       # lanterna: risposte delle prove passate (dai progressi), per i pesi personali
        self.risposta_nuova = None
        self.pesi = (PESO_ALFA, PESO_THETA)
        self.info_pesi = None
        self.ronzio = []                # lanterna: (t, [log10 ronzio 50 Hz su Fz, FCz]) per il controllo del contatto
        self.ronzio_base = None
        self.secondi_contatto = 0.0     # secondi di ripresa sospesi per il contatto della fronte
        self.stato_theta = None
        self.sforzo = False
        self.difficolta = imp.get("difficolta", "normale") if imp.get("difficolta") in DIFFICOLTA else "normale"
        self.rif_valori = []            # valori principali del riposo (per i pavimenti delle riprese)
        self.pavimenti = []             # (ripresa, quantile, valore)
        self.idx_impegno = [nomi.index(c) for c in ("Cz", "Fz") if c in nomi] or \
            [nomi.index(c) for c in ("FCz",) if c in nomi]
        self.soglie = Soglie(self.p)
        self.sent = segnale.Sentinella(sorgente.fs, nomi, soglie_artefatti)
        self.soglie_artefatti = self.sent.s
        self.fase = "pronto"
        self.manche = 0
        self.t_fase = self.ultimo = self.t0 = 0.0
        self.base_vals, self.compito_vals, self.recenti, self.feedback, self.manches = [], [], [], [], []
        self.liscio = []
        self.premio, self.art, self.motivo, self.m = False, False, "", None
        self.ultimo_controllo = 0.0
        self.ricalcoli = []
        self.onesta = onesta            # lista di premi registrati (prova di onesta'), o None
        self.iaf = None
        self._k_onesta = 0
        self.dati = None
        self.interrotta = False
        self.secondi_premio = 0.0

    # -------------------------------------------------------------- svolgimento
    def inizia(self):
        self.sc.inizia_registrazione()
        self.t_inizio = datetime.now()
        self.t0 = time.monotonic()
        self.sc.segna(MARC["inizio_riposo"], "inizio riposo")
        self.fase, self.t_fase = "riposo", time.monotonic()

    def tempo_fase(self):
        return time.monotonic() - self.t_fase

    def durata_fase(self):
        return {"riposo": self.riposo_s, "compito": COMPITO_S, "manche": self.manche_s}.get(self.fase, 0)

    def chiave_misura(self):
        return "theta_fz" if self.p["indice"] == "attenzione" else "alfa_post"

    def pavimento(self, k):
        """Pavimento della ripresa k: quantile dei valori del riposo, crescente con le riprese."""
        q = DIFFICOLTA[self.difficolta]["quantili"]
        qk = q[min(k, len(q)) - 1]
        v = float(np.quantile(self.rif_valori, qk)) if len(self.rif_valori) else 0.0
        return qk, v

    def inizia_manche(self):
        self.manche += 1
        self.recenti = []
        self.liscio = []
        qk, v = self.pavimento(self.manche)
        self.soglie.alza_a(v)
        self.soglie.pavimento = v
        self.pavimenti.append({"ripresa": self.manche, "quantile_riposo": qk, "valore": round(v, 4),
                               "soglia_inizio": round(self.soglie.principale, 4)})
        self.sc.segna(MARC["inizio_manche"], f"inizio manche {self.manche}")
        self.fase, self.t_fase = "manche", time.monotonic()

    def fine_manche(self):
        self.sc.segna(MARC["fine_manche"], f"fine manche {self.manche}")
        righe = [r for r in self.feedback if r["fase"] == "manche" and r["manche"] == self.manche]
        valide = [r for r in righe if not r["artefatto"]]
        km = self.chiave_misura()
        rip = [r[km] for r in self.feedback if r["fase"] == "riposo" and not r["artefatto"] and r.get(km) is not None]
        base = np.mean(rip) if rip else np.nan
        b = {"manche": self.manche,
             "premio_quota": round(float(np.mean([r["premio"] for r in righe])), 3) if righe else 0,
             "artefatti_quota": round(1 - len(valide) / max(len(righe), 1), 3),
             "variazione_da_riposo": round(float(np.mean([r[km] for r in valide]) - base), 4) if valide else None,
             "soglia": round(self.soglie.principale, 4)}
        motivi = [r["motivo"] for r in righe if r["artefatto"] and r["motivo"]]
        b["disturbo_principale"] = max(set(motivi), key=motivi.count) if motivi else None
        if self.p["indice"] == "attenzione":
            ind = [r["misura"] for r in valide if r["misura"] is not None]
            imz = [r["impegno_z"] for r in valide if r.get("impegno_z") is not None]
            pth = [r["parte_theta_z"] for r in valide if r.get("parte_theta_z") is not None]
            paz = [r["alfa_nuca_z"] for r in valide if r.get("alfa_nuca_z") is not None]
            b["indice_medio_z"] = round(float(np.mean(ind)), 3) if ind else None
            b["parte_theta_medio_z"] = round(float(np.mean(pth)), 3) if pth else None
            b["alfa_nuca_medio_z"] = round(float(np.mean(paz)), 3) if paz else None
            b["impegno_medio_z"] = round(float(np.mean(imz)), 3) if imz else None
            b["sonno_quota"] = round(float(np.mean([r["inibizioni"][0] >= self.soglie.inib[0] for r in valide
                                                     if r["inibizioni"]])), 3) if valide else None
        self.manches.append(b)
        self.premio = False
        if self.manche >= self.n_manche:
            self.termina()
        else:
            self.fase, self.t_fase = "pausa", time.monotonic()

    def continua(self):
        if self.tempo_fase() < 2:
            return False
        if self.fase == "pausa":
            self.inizia_manche()
            return True
        if self.fase == "istruzioni":
            self.sc.segna(MARC["inizio_compito"], "inizio compito")
            self.fase, self.t_fase = "compito", time.monotonic()
            return True
        return False

    def termina(self, interrotta=False):
        if self.fase == "finito":
            return
        self.interrotta = interrotta
        if self.fase != "pronto":
            self.sc.segna(MARC["interruzione"] if interrotta else MARC["fine"], "interruzione" if interrotta else "fine")
            self.dati = self.sc.termina_registrazione()
        self.fase = "finito"

    # -------------------------------------------------------------- misura
    def misura(self, eeg):
        """(valore premiato, [inibizioni]), altri valori. Potenze in log naturale di uV^2 nelle bande personali."""
        fs = self.sc.fs
        lg = lambda v: float(np.log(max(v, 1e-9)))
        media = lambda idx, banda: float(np.mean([segnale.banda_finestra(eeg[i], fs, *banda) for i in idx])) \
            if idx else 1e-9
        ap = lg(media(self.idx_post, self.bande["alfa"]))
        tp = lg(media(self.idx_post, self.bande["theta"]))
        tf = lg(media(self.idx_fz, self.bande["theta_fm"])) if self.idx_fz else None
        imp = None
        if self.idx_impegno:            # indice di impegno beta / (alfa + theta) su Cz e Fz, in log
            b = media(self.idx_impegno, BANDA_BETA)
            imp = lg(b) - lg(media(self.idx_impegno, self.bande["alfa"]) + media(self.idx_impegno, self.bande["theta_fm"]))
        extra = {"alfa_post": ap, "alfa_front": lg(media(self.idx_front, self.bande["alfa"])) if self.idx_front else None,
                 "theta_post": tp, "theta_fz": tf, "impegno": imp}
        if self.p["indice"] == "alfa":
            # inibizione del Temari: rapporto Theta/Alfa della nuca (in log). Sale con la sonnolenza (Theta su, Alfa
            # giu'), non con la quiete, in cui crescono insieme tutte le onde lente: con la sola Theta il freno
            # bloccherebbe proprio i momenti di quiete riuscita.
            return (ap, [tp - ap]), extra
        return (None, []), extra

    def ronzio_fronte(self, eeg, dt):
        """Lanterna: True se il contatto di Fz e FCz e' ancora buono (ronzio di rete non salito rispetto al riposo)."""
        if not self.idx_fz:
            return True
        x = eeg[self.idx_fz]
        x = x - x.mean(axis=1, keepdims=True)
        f = np.fft.rfftfreq(x.shape[1], 1 / self.sc.fs)
        P = np.abs(np.fft.rfft(x * np.hanning(x.shape[1]), axis=1)) ** 2
        v = np.log10(P[:, segnale.banda_rete(f)].mean(axis=1) + 1e-12)
        ora = time.monotonic() - self.t0
        self.ronzio.append((ora, self.fase, v))
        if self.fase == "riposo":
            return True
        if self.ronzio_base is None:
            rip = [r[2] for r in self.ronzio if r[1] == "riposo"]
            if len(rip) < 20:
                return True
            self.ronzio_base = np.median(np.array(rip), axis=0)
        self.ronzio = [r for r in self.ronzio if r[1] == "riposo" or r[0] >= ora - 10]
        recenti = np.array([r[2] for r in self.ronzio if r[1] != "riposo"])
        self.ronzio_su = float(np.max(np.median(recenti, axis=0) - self.ronzio_base))
        return self.ronzio_su < segnale.SOGLIA_DERIVA_LOG10

    def indice(self, tf, tp, imp=None, ap=None):
        """Lanterna: (indice di concentrazione, [z Theta della nuca], [z impegno], [parte Theta, z Alfa della nuca]),
        rispetto al riposo senza compito. Indice = PESO_THETA x (z Theta frontale - z Theta della nuca) - PESO_ALFA x
        z Alfa della nuca; senza Alfa (ap None) resta la sola parte Theta. L'impegno si registra soltanto."""
        n = self.norm
        zp = (tp - n["mp"]) / n["sp"]
        zi = [] if (imp is None or n.get("mi") is None) else [(imp - n["mi"]) / n["si"]]
        th = (tf - n["mf"]) / n["sf"] - zp
        if ap is None:
            return th, [zp], zi, [th, None]
        za = (ap - n["ma"]) / n["sa"]
        wa, wt = self.pesi
        return wt * th - wa * za, [zp], zi, [th, za]

    def prepara_indice(self):
        """Fine della prova del compito: medie del riposo, risposta dell'indice e delle sue parti, soglia iniziale."""
        rip = [c for c in self.comp if c[0] == "riposo" and c[2] is not None]
        com = [c for c in self.comp if c[0] == "compito" and c[2] is not None]
        col = lambda righe, k: np.array([c[k] for c in righe])
        sd = lambda x: max(float(np.std(x)), 1e-3)
        n = {"mf": float(col(rip, 2).mean()), "sf": sd(col(rip, 2)), "mp": float(col(rip, 3).mean()),
             "sp": sd(col(rip, 3)), "ma": float(col(rip, 1).mean()), "sa": sd(col(rip, 1)), "mi": None, "si": None}
        imp_r = [c[4] for c in rip if c[4] is not None]
        if len(imp_r) >= 20:
            n["mi"], n["si"] = float(np.mean(imp_r)), sd(np.array(imp_r))
        self.norm = n
        # risposta di oggi delle due parti, aggiunta alle prove passate per scegliere i pesi di questa partita
        th_r0 = np.array([self.indice(c[2], c[3])[0] for c in rip])
        th_c0 = np.array([self.indice(c[2], c[3])[0] for c in com])
        a_c0 = col(com, 1) if com else np.array([])
        d_sonno = float((col(com, 3).mean() - n["mp"]) / n["sp"]) if com else 0.0
        if len(com) >= 40 and d_sonno < SOGLIA_SONNO:     # una prova assonnata non dice come risponde al compito
            self.risposta_nuova = {"fonte": "prova", "secondi": round(min(COMPITO_S, len(com) * PASSO_S), 1),
                                   "d_alfa_giu": round(float(-(a_c0.mean() - n["ma"]) / n["sa"]), 3),
                                   "d_theta": round(float((th_c0.mean() - th_r0.mean()) / sd(th_r0)), 3)}
        wa, wt, info = pesi_personali(list(self.storia_risposte) + ([self.risposta_nuova] if self.risposta_nuova else []))
        self.pesi = (wa, wt)
        self.info_pesi = dict(info, alfa=round(wa, 3), theta=round(wt, 3))
        v_r = np.array([self.indice(c[2], c[3], None, c[1])[0] for c in rip])
        v_c = np.array([self.indice(c[2], c[3], None, c[1])[0] for c in com])
        th_r = np.array([self.indice(c[2], c[3])[0] for c in rip])
        th_c = np.array([self.indice(c[2], c[3])[0] for c in com])
        i_c = [self.indice(c[2], c[3], c[4])[2] for c in com]
        i_c = np.array([x[0] for x in i_c if x])
        d = lambda x, m, s_: round(float((x.mean() - m) / s_), 2) if len(com) >= 40 else None
        d_ind = d(v_c, v_r.mean(), sd(v_r))
        risposta = "dubbia" if d_ind is None else ("chiara" if d_ind >= SOGLIA_RISPOSTA_THETA else "debole")
        self.stato_theta = {"risposta_indice_d": d_ind, "risposta_parte_theta_d": d(th_c, th_r.mean(), sd(th_r)),
                            "risposta_theta_d": d(col(com, 2), n["mf"], n["sf"]),
                            "risposta_theta_nuca_d": d(col(com, 3), n["mp"], n["sp"]),
                            "risposta_alfa_d": d(col(com, 1), n["ma"], n["sa"]),
                            "risposta_impegno_d": round(float(i_c.mean()), 2) if len(i_c) >= 40 else None,
                            "risposta": risposta, "finestre_pulite_riposo": int(len(rip)),
                            "finestre_pulite_compito": int(len(com)), "soglia_d": SOGLIA_RISPOSTA_THETA,
                            "soglia_sonno_z": self.p["inib_fisse"][0],
                            "medie_riposo": {k: round(v, 4) for k, v in n.items()},
                            "pesi": self.info_pesi, "risposta_oggi": self.risposta_nuova}
        self.rif_valori = liscia_riposo([float(x) for x in v_r])
        self.soglie.inibizioni_dal_riposo([])
        self.soglie.minimi = []         # l'indice di impegno si registra soltanto: non distingueva compito e riposo

    # -------------------------------------------------------------- ciclo
    def tick(self):
        if self.fase in ("pronto", "finito"):
            return
        self.sc.leggi()
        ora = time.monotonic()
        t = ora - self.t_fase
        if self.fase == "riposo" and t >= self.riposo_s:
            self.sc.segna(MARC["fine_riposo"], "fine riposo")
            n_validi = len(self.base_vals) if self.p["indice"] == "alfa" else \
                len([c for c in self.comp if c[0] == "riposo" and c[2] is not None])
            if n_validi < max(20, (self.riposo_s - CALIBRA_S) * 0.5 / PASSO_S):
                self.t_fase = ora - self.riposo_s + 30            # troppi disturbi: altri 30 s
                self.troppi_disturbi = True
                return
            if self.k == "lanterna":
                self.fase, self.t_fase = "istruzioni", ora     # istruzioni del compito: si parte con SPAZIO
            else:
                self.soglie.inibizioni_dal_riposo(self.base_vals)
                self.rif_valori = liscia_riposo([x[0] for x in self.base_vals if self.soglie.non_inibito(x)] or
                                                [x[0] for x in self.base_vals])
                self.inizia_manche()
            return
        if self.fase == "compito" and t >= COMPITO_S:
            self.sc.segna(MARC["fine_compito"], "fine compito")
            self.prepara_indice()
            self.fase, self.t_fase = "pausa", ora              # esito della prova e compito della prima ripresa
            return
        if self.fase == "manche" and t >= self.manche_s:
            self.fine_manche()
            return
        if self.fase in ("pausa", "istruzioni"):
            return
        if ora - self.ultimo >= PASSO_S:
            dt = min(ora - self.ultimo, 0.5)
            self.ultimo = ora
            self.passo(dt)

    def passo(self, dt):
        sc = self.sc
        eeg, gyro = sc.ultimi(FINESTRA_S)
        if eeg is None or eeg.shape[1] < sc.fs * FINESTRA_S * 0.9:
            return
        acc = sc.acc_ultimi(FINESTRA_S)
        if self.sent.rif is None:
            if self.fase == "riposo" and self.tempo_fase() >= CALIBRA_S:
                e, g = sc.ultimi(CALIBRA_S)
                self.sent.calibra(e, g, acc=sc.acc_ultimi(CALIBRA_S))
                self.iaf = segnale.picco_alfa(e[self.idx_post], sc.fs) if self.idx_post else None
                self.bande = segnale.bande_personali(self.iaf)
            else:
                return
        maschera, motivo = self.sent.maschera(eeg, gyro, saturazione=sc.saturazione(FINESTRA_S), acc=acc)
        fz_ok = bool(self.idx_fz) and not maschera[self.idx_fz].any()
        post_ok = bool(self.idx_post) and not maschera[self.idx_post].any()
        self.sforzo = motivo in ("muscoli", "fronte")
        occhi_af = self.sent.ammicca(self.idx_front)
        if self.p["indice"] == "attenzione" and occhi_af:
            # AF7/AF8 sopra gli occhi fanno da sentinelle per Fz e FCz: un ammiccamento visto li' sospende la fronte
            fz_ok = False
            motivo = motivo or "occhi"
        if self.p["indice"] == "attenzione":
            # servono fronte e nuca pulite e un buon contatto della fronte; con sforzo di denti o fronte niente premio
            contatto = self.ronzio_fronte(eeg, dt)
            art = (not fz_ok) or (not post_ok) or self.sforzo or not contatto
            if not contatto:
                motivo = "contatto"
                if self.fase == "manche":
                    self.secondi_contatto += dt
        else:
            art = bool(maschera[self.idx_post].any()) if self.idx_post else bool(maschera.any())
            if not art and motivo and not self.sforzo:
                motivo = ""             # disturbo solo sulla fronte (ammiccamento): la nuca e' pulita
        m, extra = self.misura(eeg)
        if self.p["indice"] == "attenzione" and self.norm is not None and extra["theta_fz"] is not None:
            m = self.indice(extra["theta_fz"], extra["theta_post"], extra["impegno"], extra["alfa_post"])
            self.sonno = (not art) and m[1][0] >= self.soglie.inib[0]
        premio = False
        if self.fase in ("riposo", "compito") and not art:
            if self.p["indice"] == "alfa":
                (self.base_vals if self.fase == "riposo" else self.compito_vals).append(m)
            else:
                self.comp.append((self.fase, extra["alfa_post"], extra["theta_fz"], extra["theta_post"], extra["impegno"]))
        elif self.fase == "manche" and m[0] is not None:
            ora_m = time.monotonic()
            if not art:
                self.liscio.append((ora_m, m))
            self.liscio = [x for x in self.liscio if x[0] >= ora_m - LISCIO_S]
            ms = self.media_liscia()
            if self.p["indice"] == "attenzione":
                self.sonno = (not art) and ms is not None and ms[1][0] >= self.soglie.inib[0]
            premio_vero = (not art) and ms is not None and self.soglie.premia(ms)
            premio = premio_vero
            if self.onesta:
                premio = bool(self.onesta[self._k_onesta % len(self.onesta)])
                self._k_onesta += 1
            if not art and ms is not None:
                self.recenti.append((time.monotonic() - self.t0, ms, premio_vero))
            m_vis = ms
            self.adatta_soglia()
            if premio:
                self.secondi_premio += dt
        if self.fase != "manche" or m[0] is None:
            m_vis = m if m[0] is not None else None
        self.premio, self.art, self.motivo, self.m = premio, art, motivo, m_vis
        r = {"t": round(time.monotonic() - self.t0, 2), "fase": self.fase, "manche": self.manche,
             "misura": None if m[0] is None else round(m[0], 4), "inibizioni": [round(x, 4) for x in m[1]],
             "misura_liscia": round(m_vis[0], 4) if (self.fase == "manche" and m_vis is not None) else None,
             "impegno_z": round(m[2][0], 4) if len(m) > 2 and m[2] else None,
             "premio": int(premio), "artefatto": int(art), "motivo": motivo,
             "soglia": None if self.soglie.principale is None else round(self.soglie.principale, 4)}
        r.update({k: (None if v is None else round(v, 4)) for k, v in extra.items()})
        if self.p["indice"] == "attenzione":
            parti = m[3] if len(m) > 3 else [None, None]
            r["parte_theta_z"] = None if parti[0] is None else round(parti[0], 4)
            r["alfa_nuca_z"] = None if parti[1] is None else round(parti[1], 4)
            r["frontale_pulita"] = int(fz_ok)
            r["ammiccamento_af"] = int(occhi_af)
            r["ronzio_fronte_log10"] = round(getattr(self, "ronzio_su", 0.0), 3)
        if self.onesta and self.fase == "manche" and m[0] is not None:
            r["premio_vero"] = int((not art) and self.soglie.premia(m))
        self.feedback.append(r)

    def media_liscia(self):
        """Media degli ultimi LISCIO_S secondi puliti: (misura, [inibizioni], [impegno]); None se meno di meta' dei
        passi sono puliti (dopo un disturbo il premio riparte solo con abbastanza segnale buono)."""
        v = [x[1] for x in self.liscio]
        if len(v) < LISCIO_S / PASSO_S * 0.5:
            return None
        media = lambda righe: [float(np.mean(c)) for c in zip(*righe)] if righe and righe[0] else []
        out = (float(np.mean([x[0] for x in v])), media([x[1] for x in v]))
        if len(v[0]) > 2:
            out = out + (media([x[2] for x in v]),)
        return out

    def adatta_soglia(self):
        """Solo verso l'alto: se negli ultimi 30 s la misura ha superato la soglia piu' spesso dell'obiettivo + 0,15
        (contando solo i momenti non bloccati da inibizioni o impegno), la soglia sale verso il valore che darebbe
        l'obiettivo, di al massimo PASSO_SOGLIA. Non scende mai: il pavimento della ripresa resta il minimo."""
        ora = time.monotonic() - self.t0
        if ora - self.ultimo_controllo < CONTROLLO_SOGLIA_S or time.monotonic() - self.t_fase < 20:
            return
        self.ultimo_controllo = ora
        ult = [r for r in self.recenti if r[0] >= ora - 30 and self.soglie.non_inibito(r[1])]
        if len(ult) < 40:
            return
        quota = float(np.mean([self.soglie.principale_ok(r[1]) for r in ult]))
        ob = self.p["obiettivo"]
        if quota <= ob + SOPRA_OBIETTIVO:
            return
        v = np.array([r[1][0] for r in ult])
        meta = float(np.quantile(v, 1 - ob if self.p["verso"] == "su" else ob))
        prima = self.soglie.principale
        self.soglie.alza_a(prima + float(np.clip(meta - prima, 0, PASSO_SOGLIA)))
        self.ricalcoli.append({"t": round(ora, 1), "manche": self.manche, "quota_30s": round(quota, 2),
                               "soglia_prima": round(prima, 4), "soglia_dopo": round(self.soglie.principale, 4)})

    # -------------------------------------------------------------- per la grafica
    def vicino(self):
        """0-1: quanto la misura e' vicina alla soglia dal lato sbagliato (tremolio)."""
        if self.m is None or self.soglie.principale is None or self.premio:
            return 1.0 if self.premio else 0.0
        d = self.m[0] - self.soglie.principale
        d = -d if self.p["verso"] == "su" else d
        return float(np.clip(1 - d / 0.6, 0, 1))

    def riepilogo(self):
        return {"modalita": self.k, "manche": self.manches, "secondi_premio": round(self.secondi_premio, 1),
                "soglie": {"principale": self.soglie.principale, "inibizioni": self.soglie.inib,
                           "ricalcoli": self.ricalcoli, "obiettivo": self.p["obiettivo"],
                           "difficolta": self.difficolta, "pavimenti_riposo": self.pavimenti,
                           "impegno_minimo_z": self.soglie.minimi[0] if self.soglie.minimi else None,
                           "pesi_indice": self.info_pesi,
                           "impegno_elettrodi": [self.sc.nomi[i] for i in self.idx_impegno]},
                "prova_onesta": bool(self.onesta), "interrotta": self.interrotta,
                "bande_personali": self.bande, "theta_frontale": self.stato_theta,
                "contatto_fronte": None if self.ronzio_base is None else {
                    "secondi_sospesi": round(self.secondi_contatto, 1), "soglia_log10": segnale.SOGLIA_DERIVA_LOG10,
                    "ronzio_riposo_log10": [round(float(x), 2) for x in self.ronzio_base]}}
