# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Guida del Respiro «Calmarsi»: cerca, per ogni persona, il respiro con cui il battito segue meglio il respiro.

Che cosa varia: il ritmo (respiri al minuto, fra RITMO_MIN e RITMO_MAX) e la proporzione fra inspirazione ed
espirazione (quota d'inspirazione fra QUOTA_MIN, cioe' 1:2, e QUOTA_MAX, cioe' 1:1: l'espirazione non e' mai piu'
corta dell'inspirazione).

Che cosa misura: l'onda del battito, cioe' quanto il battito sale inspirando e scende espirando (massimo meno minimo
in ogni respiro, mediana sul blocco). Un'onda ampia vuol dire che il freno del nervo vago sul cuore lavora molto a
ogni respiro. Il battito medio non serve da misura: in pochi minuti cambia poco e per tanti motivi.

Come cerca [scelte di progetto, non un metodo provato in uno studio]:
1. avvicinamento: la luna parte un po' piu' veloce del respiro migliore conosciuto (la prima volta da 9 al minuto) e
   rallenta di PASSO_AVVICINA a ogni respiro fino al migliore;
2. blocchi di circa BLOCCO_S secondi in sequenza riferimento / prova / riferimento / prova / riferimento: il
   riferimento e' il migliore conosciuto, la prova e' un vicino (ritmo +-0,5 oppure quota +-0,05). L'onda di un
   blocco si misura negli ultimi MISURA_S secondi (il cuore impiega qualche respiro ad adattarsi). Il guadagno di una
   prova e' la sua onda meno la media dei due riferimenti accanto;
3. una prova vince se guadagna almeno VINCE battiti al minuto d'onda; diventa il nuovo migliore solo dopo CONFERME
   vittorie (nella stessa sessione o nelle seguenti) e con un guadagno medio di almeno VINCE_MEDIA. L'onda dello
   stesso respiro varia molto da un tratto all'altro (20-33 bpm in una sessione con la Polar H10): con una vittoria
   sola si inseguirebbe il caso; e la misura (massimo meno minimo in ogni respiro) cresce un po' anche solo perche'
   un respiro piu' lento dura di piu', quindi senza conferme la ricerca scivolerebbe verso il respiro piu' lento;
4. se durante una prova il battito medio sale di FRENO_BPM sopra il riferimento, la prova si chiude subito (respiro
   forzato, fame d'aria) e conta come perdente;
5. si esplora solo nella prima parte della sessione (ESPLORA_S secondi, al massimo meta' della durata); poi la luna
   tiene il respiro migliore fino alla fine, perche' il battito abbia tempo di assestarsi. Quando il migliore e'
   rimasto lo stesso per SESSIONI_STABILE sessioni di fila, si fa al massimo una prova per sessione.
La memoria (stato()) si salva nei progressi della persona; la volta dopo si parte dal migliore trovato.
Motivi: l'onda e' l'aritmia sinusale respiratoria; e' piu' ampia vicino al ritmo di risonanza, che varia da persona
a persona intorno ai 6 respiri al minuto (Lehrer & Gevirtz, 2014; Shaffer & Meehan, 2020), da cui la ricerca
individuale.
"""
import time

import numpy as np

from .cuore import onda_fra

RITMO_MIN, RITMO_MAX = 4.5, 7.5
QUOTA_MIN, QUOTA_MAX = 1 / 3, 0.5
PASSO_RITMO, PASSO_QUOTA = 0.5, 0.05
PARTENZA_PRIMA = 9.0
PASSO_AVVICINA = 0.25
BLOCCO_S = 40.0
MISURA_S = 30.0
VINCE = 4.0
CONFERME = 2
VINCE_MEDIA = 2.0
ESPLORA_S = 240.0
SESSIONI_STABILE = 2
FRENO_BPM = 4.0


def chiave(r, q):
    return f"{r:.1f}|{q:.2f}"


def media_fra(valori, a, b):
    v = [x for tt, x, ok in valori if ok and a <= tt <= b]
    return float(np.mean(v)) if len(v) >= 5 else None


class GuidaCalma:
    def __init__(self, memoria, ritmo, quota, cuore, adesso=time.time, durata=None):
        """memoria: dizionario dai progressi (o {}); ritmo e quota: valori scelti nella schermata, usati la prima volta;
        durata: secondi di respiro guidato previsti (limita l'esplorazione a meta')."""
        self.mem = {"migliore": None, "punti": {}, "sessioni": 0, "vittorie": {}, "stabile": 0}
        self.mem.update(memoria or {})
        self.mem.setdefault("vittorie", {})
        self.t_inizio = adesso()
        self.esplora_s = ESPLORA_S if not durata else min(ESPLORA_S, 0.5 * durata)
        self.prove_max = 1 if self.mem.get("stabile", 0) >= SESSIONI_STABILE else None
        self.cambiato = False
        if self.mem["migliore"]:
            r0, q0 = self.mem["migliore"]
            self.partenza = min(RITMO_MAX + 1.5, r0 + 1.0)
        else:
            r0 = float(np.clip(ritmo, RITMO_MIN, RITMO_MAX))
            q0 = float(np.clip(quota, QUOTA_MIN, QUOTA_MAX))
            self.partenza = PARTENZA_PRIMA
        self.migliore = [r0, q0]
        self.cuore = cuore
        self.adesso = adesso
        self.ritmo_ora, self.quota_ora = self.partenza + PASSO_AVVICINA, max(q0, 0.45)
        self.fase = "avvicina"          # avvicina, riferimento, prova
        self.blocco = None              # (fase, inizio, ritmo, quota)
        self.misure = []                # (fase, ritmo, quota, onda, battito medio)
        self.prova = None
        self.esiti = []                 # {"prova": [r, q], "guadagno": g, "vince": bool, "chiusa": bool}
        self.messaggio = None
        self.log = []

    # ------------------------------------------------------------ vicini da provare
    def candidati(self):
        r, q = self.migliore
        c = [(r - PASSO_RITMO, q), (r + PASSO_RITMO, q), (r, q - PASSO_QUOTA), (r, q + PASSO_QUOTA)]
        c = [(round(a, 2), round(b, 3)) for a, b in c if RITMO_MIN - 1e-6 <= a <= RITMO_MAX + 1e-6
             and QUOTA_MIN - 1e-6 <= b <= QUOTA_MAX + 1e-6]
        vit = self.mem["vittorie"]
        # in questa sessione non si riprova un vicino che ha perso, ne' uno gia' provato due volte
        fatti = {}
        for e in self.esiti:
            k = tuple(e["prova"])
            fatti[k] = fatti.get(k, []) + [bool(e["vince"])]
        c = [x for x in c if not (x in fatti and (not fatti[x][-1] or len(fatti[x]) >= 2))]
        # prima i promettenti (una vittoria, da confermare), poi i meno provati, poi quelli con il guadagno medio piu' alto
        punti = self.mem["punti"]
        c.sort(key=lambda x: (-vit.get(chiave(*x), 0), punti.get(chiave(*x), [0, 0])[0],
                              -punti.get(chiave(*x), [0, 0])[1]))
        return c

    # ------------------------------------------------------------ un respiro alla volta
    def prossimo(self):
        """Chiamata all'inizio di ogni respiro: restituisce (durata in secondi, quota d'inspirazione)."""
        ora = self.adesso()
        if self.fase == "avvicina":
            r0, q0 = self.migliore
            if self.ritmo_ora > r0 + 1e-6:
                self.ritmo_ora = max(r0, self.ritmo_ora - PASSO_AVVICINA)
                self.quota_ora = q0 + (self.quota_ora - q0) * 0.85
                self.messaggio = ("rallenta", self.ritmo_ora, self.quota_ora)
            else:
                self.ritmo_ora, self.quota_ora = r0, q0
                self.inizia("riferimento", ora)
        elif self.fase != "tieni":
            self.controlla(ora)
        self.log.append([round(ora, 2), round(self.ritmo_ora, 2), round(self.quota_ora, 3), self.fase])
        return 60.0 / self.ritmo_ora, self.quota_ora

    def inizia(self, fase, ora):
        self.fase = fase
        if fase == "riferimento":
            self.ritmo_ora, self.quota_ora = self.migliore
        else:
            self.ritmo_ora, self.quota_ora = self.prova
        self.blocco = (fase, ora, self.ritmo_ora, self.quota_ora)
        self.messaggio = (fase, self.ritmo_ora, self.quota_ora)

    def misura_blocco(self, ora, r):
        v = self.cuore.valori(ora - MISURA_S - 2) if self.cuore else []
        return onda_fra(v, ora - MISURA_S, ora, 60.0 / r), media_fra(v, ora - MISURA_S, ora)

    def controlla(self, ora):
        fase, t0, r, q = self.blocco
        dur = ora - t0
        # freno: durante una prova il battito sale troppo sopra l'ultimo riferimento
        if fase == "prova" and dur > 15 and self.misure:
            rif = [m[4] for m in self.misure if m[0] == "riferimento" and m[4] is not None]
            recente = media_fra(self.cuore.valori(ora - 17) if self.cuore else [], ora - 15, ora)
            if rif and recente is not None and recente - rif[-1] >= FRENO_BPM:
                self.misure.append(("prova", r, q, None, recente))
                self.chiudi_prova(ora, chiusa=True)
                return
        if dur < BLOCCO_S:
            return
        self.misure.append((fase, r, q, *self.misura_blocco(ora, r)))
        if fase == "prova":
            self.inizia("riferimento", ora)
            return
        # fine di un riferimento: se c'era una prova prima, la si giudica; poi la prossima prova
        if len(self.misure) >= 3 and self.misure[-2][0] == "prova" and self.prova is not None:
            self.giudica()
        fatte = len(self.esiti)
        if ora - self.t_inizio >= self.esplora_s or (self.prove_max is not None and fatte >= self.prove_max):
            self.tieni()
            return
        cand = self.candidati()
        if cand:
            self.prova = cand[0]
            self.inizia("prova", ora)
        else:
            self.inizia("riferimento", ora)

    def tieni(self):
        """Fine dell'esplorazione: il respiro migliore resta fino alla fine della sessione."""
        self.fase = "tieni"
        self.ritmo_ora, self.quota_ora = self.migliore
        self.messaggio = ("tieni", self.ritmo_ora, self.quota_ora)

    def chiudi_prova(self, ora, chiusa):
        self.esiti.append({"prova": list(self.prova), "guadagno": None, "vince": False, "chiusa": chiusa})
        self.registra(self.prova, -FRENO_BPM)
        self.prova = None
        self.messaggio = ("freno", *self.migliore)
        self.inizia("riferimento", ora)
        self.messaggio = ("freno", *self.migliore)

    def giudica(self):
        a, p, b = self.misure[-3], self.misure[-2], self.misure[-1]
        if None in (a[3], p[3], b[3]):
            self.esiti.append({"prova": list(self.prova), "guadagno": None, "vince": False, "chiusa": False})
            self.prova = None
            return
        g = p[3] - (a[3] + b[3]) / 2
        n, media = self.registra(self.prova, g)
        k = chiave(*self.prova)
        vince = g >= VINCE
        if vince:
            self.mem["vittorie"][k] = self.mem["vittorie"].get(k, 0) + 1
        confermata = vince and self.mem["vittorie"].get(k, 0) >= CONFERME and media >= VINCE_MEDIA
        self.esiti.append({"prova": list(self.prova), "guadagno": round(g, 2), "vince": bool(vince),
                           "confermata": bool(confermata), "chiusa": False})
        if confermata:
            self.migliore = list(self.prova)
            self.mem["migliore"] = list(self.prova)
            self.mem["vittorie"] = {}               # il nuovo migliore ha altri vicini: le vittorie ricominciano
            self.cambiato = True
        msg = "vince" if confermata else "promettente" if vince else "perde"
        self.messaggio = (msg, self.prova[0], self.prova[1], g)
        self.prova = None

    def registra(self, prova, g):
        k = chiave(*prova)
        n, media = self.mem["punti"].get(k, [0, 0.0])
        n, media = n + 1, (media * n + g) / (n + 1)
        self.mem["punti"][k] = [n, round(media, 3)]
        return n, media

    def stato(self):
        """Memoria da salvare nei progressi della persona."""
        m = dict(self.mem)
        m["migliore"] = [round(self.migliore[0], 2), round(self.migliore[1], 3)]
        m["sessioni"] = int(m.get("sessioni", 0)) + 1
        m["stabile"] = 0 if self.cambiato else int(m.get("stabile", 0)) + 1
        return m
