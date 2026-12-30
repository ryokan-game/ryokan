# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Sorgenti del segnale con la stessa interfaccia:

  KnightBoard   la scheda NeuroPawn Knight Board IMU via BrainFlow (porta seriale)
  Dimostrazione segnale finto per provare il gioco senza casco: la barra spaziatrice tenuta premuta fa "rilassare"
                (Alfa posteriore piu' alta), il tasto F fa "guardare fuori" (Alfa piu' bassa)
  Rigioco       rilegge una registrazione salvata (CSV + JSON) alla velocita' reale

Tutte producono dati con le stesse righe della Knight Board IMU (specifiche NeuroPawn):
1-8 EEG (unita' di BrainFlow: dividere per 'fattore' per avere microvolt), 11-13 accelerometro, 14-16 giroscopio
(rad/s), 20 tempo, 21 marcatori.
"""
import json
import threading
import time
from datetime import datetime
from importlib.metadata import version as versione_pacchetto
from pathlib import Path

import numpy as np

from . import segnale

N_RIGHE = 22
RIGHE_EEG = list(range(1, 9))
RIGHE_ACC = [11, 12, 13]
RIGHE_GYRO = [14, 15, 16]
RIGA_TEMPO = 20
RIGA_MARCATORI = 21
FS = 125
# Con BrainFlow 5.23.0 i valori EEG della Knight Board vanno divisi per 79,57 (confermato dal fondatore di
# NeuroPawn, ottobre 2026). Con un'altra versione il gioco avvisa: la scala va verificata.
VERSIONI_SENZA_CORREZIONE = {"5.23.0": 79.57}


class Sorgente:
    tipo = "?"
    simulazione = True

    def __init__(self, montaggio):
        self.montaggio = dict(montaggio)           # {canale: posizione}
        self.nomi = list(self.montaggio.values())
        self.righe_eeg = [RIGHE_EEG[ch - 1] for ch in self.montaggio]
        self.fs = FS
        self.fattore = 79.57
        self.blocchi, self.n_tot = [], 0
        self.registra, self.registrati = False, []
        self.marcatori = []
        self.pronta = False
        self.errore = None
        self.info = {}

    # ---- da ridefinire
    def collega(self, stato=lambda s: None):
        self.pronta = True

    def _preleva(self):
        return np.zeros((N_RIGHE, 0))

    def _marcatore(self, codice):
        pass

    def chiudi(self):
        self.pronta = False

    # ---- comuni
    def leggi(self):
        if not self.pronta:
            return 0
        d = self._preleva()
        if d.shape[1] == 0:
            return 0
        self.t_ultimo_dato = time.monotonic()        # per accorgersi se il cavo si stacca o la scheda si spegne
        self.blocchi.append(d)
        self.n_tot += d.shape[1]
        if self.registra:
            self.registrati.append(d)
        tieni = int(60 * self.fs)
        while len(self.blocchi) > 1 and self.n_tot - self.blocchi[0].shape[1] >= tieni:
            self.n_tot -= self.blocchi[0].shape[1]
            self.blocchi.pop(0)
        return d.shape[1]

    def _recenti(self, secondi):
        if not self.blocchi:
            return None
        d = np.concatenate(self.blocchi, axis=1) if len(self.blocchi) > 1 else self.blocchi[0]
        return d[:, -int(secondi * self.fs):]

    def ultimi(self, secondi):
        d = self._recenti(secondi)
        if d is None:
            return None, None
        return d[self.righe_eeg] / self.fattore, segnale.giroscopio_gradi(d[RIGHE_GYRO])

    def acc_ultimi(self, secondi):
        d = self._recenti(secondi)
        return None if d is None else d[RIGHE_ACC]

    def saturazione(self, secondi):
        d = self._recenti(secondi)
        if d is None:
            return np.zeros(len(self.nomi))
        return (np.abs(d[self.righe_eeg]) >= 333000).mean(axis=1)

    def inizia_registrazione(self):
        self.leggi()
        self.registrati, self.marcatori, self.registra = [], [], True

    def segna(self, codice, evento):
        self._marcatore(codice)
        tt = time.time()
        self.marcatori.append({"codice": codice, "evento": evento,
                               "ora": datetime.fromtimestamp(tt).isoformat(timespec="seconds"),
                               "tempo_unix": round(tt, 3)})

    def termina_registrazione(self):
        fine = time.time() + 1.0          # l'ultimo marcatore arriva nel flusso con un po' di ritardo
        while time.time() < fine:
            self.leggi(); time.sleep(0.05)
        self.leggi()
        self.registra = False
        return np.concatenate(self.registrati, axis=1) if self.registrati else None

    def meta(self):
        return {"sorgente": self.tipo, "simulazione": self.simulazione, "dividere_eeg_per": self.fattore,
                "frequenza_campionamento": self.fs, "montaggio": {str(k): v for k, v in self.montaggio.items()},
                "righe": {"eeg": self.righe_eeg, "accelerometro": RIGHE_ACC, "giroscopio": RIGHE_GYRO,
                          "tempo": RIGA_TEMPO, "marcatori": RIGA_MARCATORI}, **self.info}


# ====================================================================== scheda vera
class KnightBoard(Sorgente):
    tipo = "knight_board_imu"
    simulazione = False

    def __init__(self, montaggio, porta, guadagno=6):
        super().__init__(montaggio)
        self.porta, self.guadagno = porta, int(guadagno)
        self.board = None

    def collega(self, stato=lambda s: None):
        from brainflow.board_shim import BoardShim, BrainFlowInputParams, BoardIds, LogLevels
        v = versione_pacchetto("brainflow")
        if v not in VERSIONI_SENZA_CORREZIONE:
            raise RuntimeError(f"brainflow {v}")
        self.fattore = VERSIONI_SENZA_CORREZIONE[v]
        bid = BoardIds.NEUROPAWN_KNIGHT_BOARD_IMU
        BoardShim.set_log_level(LogLevels.LEVEL_ERROR.value)
        self.fs = BoardShim.get_sampling_rate(bid)
        params = BrainFlowInputParams()
        params.serial_port = self.porta
        params.other_info = f'{{"gain": {self.guadagno}}}'
        pronta = None
        for tentativo in range(1, 4):
            stato(("tentativo", tentativo))
            b = BoardShim(bid, params)
            b.prepare_session()
            b.start_stream(450000)
            for _ in range(8):
                time.sleep(1)
                if b.get_board_data_count() > 50:
                    pronta = b
                    break
            if pronta is not None:
                break
            b.stop_stream(); b.release_session(); time.sleep(3)
        if pronta is None:
            raise RuntimeError("nessun dato")
        for ch in self.montaggio:          # comandi distanziati: troppo vicini si perdono
            stato(("canale", ch, self.montaggio[ch]))
            pronta.config_board(f"chon_{ch}_{self.guadagno}"); time.sleep(1)
            pronta.config_board(f"rldadd_{ch}"); time.sleep(1)
        time.sleep(2)
        pronta.get_board_data()
        self.board = pronta
        self.info = {"versione_brainflow": v, "guadagno": self.guadagno, "porta": self.porta}
        self.pronta = True

    def _preleva(self):
        return self.board.get_board_data()

    def _marcatore(self, codice):
        if self.board is not None:
            self.board.insert_marker(codice)

    def chiudi(self):
        self.pronta = False
        if self.board is not None:
            for f in (self.board.stop_stream, self.board.release_session):
                try:
                    f()
                except Exception:
                    pass
            self.board = None


# ====================================================================== sorgenti a tempo (dimostrazione, rigioco)
class _ATempo(Sorgente):
    def __init__(self, montaggio):
        super().__init__(montaggio)
        self.t0 = None
        self.prodotti = 0
        self._marc = []

    def collega(self, stato=lambda s: None):
        self.t0 = time.monotonic()
        self.prodotti = 0
        self.pronta = True

    def _genera(self, n):
        raise NotImplementedError

    def _preleva(self):
        dovuti = int((time.monotonic() - self.t0) * self.fs)
        n = dovuti - self.prodotti
        if n <= 0:
            return np.zeros((N_RIGHE, 0))
        d = self._genera(n)
        d[RIGA_TEMPO] = time.time() - (n - 1 - np.arange(n)) / self.fs
        d[RIGA_MARCATORI] = 0
        k = min(len(self._marc), n)          # piu' marcatori nello stesso blocco: campioni diversi, in ordine
        for j, c in enumerate(self._marc[-k:] if k else []):
            d[RIGA_MARCATORI, n - k + j] = c
        self._marc = self._marc[:-k] if k else self._marc
        self.prodotti += n
        return d

    def _marcatore(self, codice):
        self._marc.append(codice)


class Dimostrazione(_ATempo):
    """Segnale finto ma plausibile: fondo 1/f, Alfa a 10 Hz dietro la testa che segue 'rilassamento' (0-1),
    Theta a 6 Hz su Fz e FCz che cresce quando il rilassamento scende, ammiccamenti rari sui frontali, IMU fermo.
    'sonno' (0-1) aggiunge Theta lenta a 5 Hz su tutta la testa, piu' forte dietro (sonnolenza, mente che vaga).
    Solo per provare grafica e flusso."""
    tipo = "dimostrazione"

    def __init__(self, montaggio):
        super().__init__(montaggio)
        self.rng = np.random.default_rng()
        self.rilassamento = 0.5          # mosso dalla tastiera nel gioco
        self.sonno = 0.0                 # tasto S nel gioco
        self._sonno = 0.0
        self._fase_s = 0.0
        self._alfa = 0.5
        self._fase = 0.0
        self._fase_t = 0.0
        self._rosa = np.zeros(len(self.nomi))
        self.ammicca = 0.0               # >0: ammiccamento in corso (s)
        # Gesti della taratura simulati quando arrivano i loro marcatori, per provare il giudizio
        # automatico. pigro=True: i gesti non si fanno (tasto N nella taratura della dimostrazione).
        self.pigro = False
        self._colpi = []                 # gesti brevi in attesa: "ammicca", "deglutisci"
        self._tratti = set()             # gesti lunghi in corso: "denti", "fronte", "testa"
        self._onde = []                  # [onda per canale, campioni gia' usati]

    def _genera(self, n):
        d = np.zeros((N_RIGHE, n))
        t = np.arange(n) / self.fs
        self._alfa += (self.rilassamento - self._alfa) * min(1.0, n / self.fs * 0.8)
        amp = 3 + 14 * self._alfa                               # uV dell'Alfa posteriore
        ph = self._fase + 2 * np.pi * 10 * t
        self._fase = (ph[-1] + 2 * np.pi * 10 / self.fs) % (2 * np.pi)
        fase_t = self._fase_t
        self._sonno += (self.sonno - self._sonno) * min(1.0, n / self.fs * 0.5)
        fase_s = self._fase_s
        self._fase_s = (fase_s + 2 * np.pi * 5 * n / self.fs) % (2 * np.pi)
        self._fase_t = (fase_t + 2 * np.pi * 6 * n / self.fs) % (2 * np.pi)
        for i, pos in enumerate(self.nomi):
            bianco = self.rng.normal(0, 1, n)
            rosa = np.empty(n)
            r = self._rosa[i]
            for k in range(n):          # rumore "marrone" leggero: fondo con piu' potenza alle basse frequenze
                r = 0.97 * r + bianco[k]
                rosa[k] = r
            self._rosa[i] = r
            x = 1.2 * rosa + 2.5 * self.rng.normal(0, 1, n) + 6 * np.sin(2 * np.pi * 6 * t + i)  * 0.15
            peso = 1.0 if pos in segnale.POSTERIORI else 0.35
            x += peso * amp * np.sin(ph + 0.3 * i) * (1 + 0.2 * self.rng.normal(0, 1))
            if pos in ("Fz", "FCz"):     # Theta frontale mediana: cresce con l'attenzione (rilassamento basso)
                x += (2 + 7 * (1 - self._alfa)) * np.sin(2 * np.pi * 6 * t + fase_t)
            if pos in ("Cz", "Fz", "FCz"):   # beta (impegno): cresce anche lei con l'attenzione
                x += (1.0 + 10.0 * (1 - self._alfa)) * np.sin(2 * np.pi * 17 * t + 1.3 * i) * \
                    (1 + 0.3 * self.rng.normal(0, 1))
            if self._sonno > 0.01:          # Theta lenta diffusa, piu' forte dietro
                x += self._sonno * (9 if pos in segnale.POSTERIORI else 5) * np.sin(2 * np.pi * 5 * t + fase_s + 0.2 * i)
            d[RIGHE_EEG[i]] = x * self.fattore
        if self.rng.random() < n / self.fs / 6:                  # un ammiccamento ogni ~6 s
            k0 = self.rng.integers(0, n)
            onda = 120 * np.exp(-((np.arange(n) - k0) / (0.08 * self.fs)) ** 2)
            for i, pos in enumerate(self.nomi):
                if pos in ("AF7", "AF8", "Fz", "FCz"):
                    d[RIGHE_EEG[i]] += onda * (1.0 if pos.startswith("AF") else 0.4) * self.fattore
        d[RIGHE_ACC] = np.array([[0.05], [0.02], [0.99]]) + 0.002 * self.rng.normal(0, 1, (3, n))
        d[RIGHE_GYRO] = 0.004 * self.rng.normal(0, 1, (3, n))
        self._gesti(d, n)
        return d

    def _marcatore(self, codice):
        super()._marcatore(codice)
        if self.pigro:
            return
        if codice == 20:
            self._colpi.append("ammicca")
        elif codice == 50:
            self._colpi.append("deglutisci")
        elif codice in (30, 40, 60, 70):
            self._tratti.add({30: "denti", 40: "fronte", 60: "testa", 70: "testa"}[codice])
        elif codice in (31, 41, 61, 71):
            self._tratti.discard({31: "denti", 41: "fronte", 61: "testa", 71: "testa"}[codice])

    def _gesti(self, d, n):
        # gesti brevi: un'onda di 0,6 s che puo' stare su piu' blocchi di dati (ogni blocco e' di pochi campioni)
        for c in self._colpi:
            L = int(0.6 * self.fs)
            k = np.arange(L)
            onda = np.exp(-((k - L / 2) / (0.1 * self.fs)) ** 2)
            pesi = np.array([(150 if p.startswith("AF") else 60 if p in ("Fz", "FCz") else 10) if c == "ammicca"
                             else 70 for p in self.nomi], float)
            self._onde.append([pesi[:, None] * onda[None, :], 0])
        resto = []
        for o in self._onde:
            pezzo = o[0][:, o[1]:o[1] + n]
            for i in range(len(self.nomi)):
                d[RIGHE_EEG[i], :pezzo.shape[1]] += pezzo[i] * self.fattore
            o[1] += n
            if o[1] < o[0].shape[1]:
                resto.append(o)
        self._onde = resto
        self._colpi = []
        for c in self._tratti:
            for i, pos in enumerate(self.nomi):
                if c == "denti":
                    d[RIGHE_EEG[i]] += 25 * self.rng.normal(0, 1, n) * self.fattore
                elif c == "fronte" and pos in ("AF7", "AF8", "Fz"):
                    d[RIGHE_EEG[i]] += 30 * self.rng.normal(0, 1, n) * self.fattore
            if c == "testa":
                d[RIGHE_GYRO] += 0.6 + 0.05 * self.rng.normal(0, 1, (3, n))


class Rigioco(_ATempo):
    """Rilegge una registrazione (CSV grezzo di BrainFlow + JSON con lo stesso nome)."""
    tipo = "rigioco"

    def __init__(self, csv, montaggio_gioco):
        self.csv = Path(csv)
        meta = {}
        try:
            meta = json.load(open(self.csv.with_suffix(".json"), encoding="utf-8"))
        except Exception:
            pass
        dati = np.loadtxt(self.csv, delimiter=",").T
        mont_file = {int(k): v for k, v in (meta.get("montaggio") or {}).items()}
        # il gioco usa le posizioni del proprio montaggio che si trovano nella registrazione
        pos_a_riga = {v: RIGHE_EEG[k - 1] for k, v in mont_file.items()} if mont_file else \
            {v: RIGHE_EEG[k - 1] for k, v in montaggio_gioco.items()}
        usate = {k: v for k, v in montaggio_gioco.items() if v in pos_a_riga}
        super().__init__(usate)
        self.righe_eeg = [RIGHE_EEG[i] for i in range(len(usate))]
        self.sorgente = np.zeros((N_RIGHE, dati.shape[1]))
        for i, (ch, pos) in enumerate(usate.items()):
            self.sorgente[RIGHE_EEG[i]] = dati[pos_a_riga[pos]]
        for r in RIGHE_ACC + RIGHE_GYRO:
            if r < dati.shape[0]:
                self.sorgente[r] = dati[r]
        self.fattore = float(meta.get("dividere_eeg_per") or 79.57)
        self.fs = int(meta.get("frequenza_campionamento") or FS)
        self.info = {"file_rigiocato": self.csv.name}
        self.pos = 0

    def _genera(self, n):
        N = self.sorgente.shape[1]
        idx = (self.pos + np.arange(n)) % N           # alla fine ricomincia
        self.pos = (self.pos + n) % N
        return self.sorgente[:, idx].copy()


def porte_seriali():
    try:
        from serial.tools import list_ports
        return [(p.device, p.description) for p in list_ports.comports()]
    except Exception:
        return []


class Collegamento(threading.Thread):
    """Collega una sorgente in un thread, cosi' la finestra resta viva; la scheda diventa usabile solo alla fine."""

    def __init__(self, sorgente):
        super().__init__(daemon=True)
        self.s = sorgente
        self.stato = None
        self.finito = False
        self.errore = None

    def run(self):
        try:
            self.s.collega(lambda x: setattr(self, "stato", x))
        except Exception as e:
            self.errore = f"{type(e).__name__}: {e}"
        self.finito = True
