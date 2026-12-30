# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Calcoli sul segnale: spettro, bande, sentinella degli artefatti, controllo del contatto, contatto nel tempo.

Elaborazione del segnale per il gioco, con le soglie del montaggio predefinito (O1, O2, Pz, Cz, Fz, FCz, AF7, AF8).
Solo numpy.
"""
import numpy as np

# ------------------------------------------------------------------ montaggio predefinito
# canale della scheda -> posizione del sistema 10-20
MONTAGGIO = {1: "O1", 2: "O2", 3: "Pz", 4: "Cz", 5: "Fz", 6: "AF7", 7: "AF8", 8: "FCz"}
POSTERIORI = ["O1", "O2", "Pz"]           # Alfa che muove la palla
FRONTALI_OCCHI = ["AF7", "AF8"]           # sentinelle e confronto fronte-nuca
NOME_MONTAGGIO = "meditazione-telecinesi"  # nome del montaggio nell'archivio delle tarature: non cambiarlo

# Posizioni viste dall'alto (naso in alto), raggio 1: solo per disegnare lo schema.
POSIZIONI_1020 = {
    "Fp1": (-0.31, 0.95), "Fp2": (0.31, 0.95), "AF7": (-0.59, 0.81), "AF8": (0.59, 0.81), "AFz": (0.0, 0.75),
    "F7": (-0.81, 0.59), "F3": (-0.40, 0.53), "Fz": (0.0, 0.50), "F4": (0.40, 0.53), "F8": (0.81, 0.59),
    "FCz": (0.0, 0.25), "T7": (-1.0, 0.0), "C5": (-0.75, 0.0), "C3": (-0.50, 0.0), "Cz": (0.0, 0.0),
    "C4": (0.50, 0.0), "C6": (0.75, 0.0), "T8": (1.0, 0.0), "P7": (-0.81, -0.59), "P3": (-0.40, -0.53),
    "Pz": (0.0, -0.50), "P4": (0.40, -0.53), "P8": (0.81, -0.59), "O1": (-0.31, -0.95), "Oz": (0.0, -1.0),
    "O2": (0.31, -0.95)}
COMFORT = ["F5", "F6", "C5", "C6"]       # cuscinetti senza punta: reggono il casco, non registrano
POSIZIONI_1020.update({"F5": (-0.60, 0.56), "F6": (0.60, 0.56)})

# ------------------------------------------------------------------ rete elettrica
RETE_HZ = 50                              # 50 Hz in Europa, Africa, gran parte dell'Asia; 60 Hz nelle Americhe


def imposta_rete(hz):
    """Frequenza della rete elettrica (50 o 60 Hz), dalle Impostazioni. Con 125 campioni al secondo il limite e'
    62,5 Hz: anche il ronzio a 60 Hz si vede."""
    global RETE_HZ
    RETE_HZ = 60 if int(hz) == 60 else 50


def rete_altra(x, fs):
    """True se nel segnale a riposo il ronzio dell'altra frequenza di rete (60 se e' scelta 50, e viceversa) e'
    molto piu' forte di quello della frequenza scelta sulla maggior parte degli elettrodi: la rete e' l'altra."""
    x = x - x.mean(axis=1, keepdims=True)
    f, P = spettro(x, fs)
    altra = 60 if RETE_HZ == 50 else 50
    a = P[:, (f >= altra - 2) & (f <= altra + 2)].mean(axis=1)
    b = P[:, banda_rete(f)].mean(axis=1)
    return bool(np.mean(a > 4 * b) > 0.6 and np.median(a) > 1.0)


def banda_rete(f):
    """Maschera delle frequenze del ronzio di rete (+-2 Hz)."""
    return (f >= RETE_HZ - 2) & (f <= RETE_HZ + 2)


# ------------------------------------------------------------------ spettro
def spettro(x, fs):
    """Spettro di potenza (ultima dimensione = tempo), finestra di Hann, uV^2/Hz."""
    x = np.asarray(x, float)
    x = x - x.mean(axis=-1, keepdims=True)
    n = x.shape[-1]
    w = np.hanning(n)
    X = np.fft.rfft(x * w, axis=-1)
    P = (np.abs(X) ** 2) / (fs * (w ** 2).sum())
    P[..., 1:-1] *= 2
    return np.fft.rfftfreq(n, 1 / fs), P


def potenza(f, P, lo, hi):
    sel = (f >= lo) & (f < hi)
    df = f[1] - f[0]
    return P[..., sel].sum(axis=-1) * df


def banda_finestra(x, fs, lo, hi):
    """Potenza in una banda nell'ultima finestra, tolta la deriva lenta (retta)."""
    x = np.asarray(x, float)
    t = np.arange(x.shape[-1])
    tc = t - t.mean()
    pend = ((x - x.mean(-1, keepdims=True)) * tc).sum(-1, keepdims=True) / (tc ** 2).sum()
    f, P = spettro(x - pend * tc, fs)
    return potenza(f, P, lo, hi)


def pulisci(x, fs, lo=1.0, hi=40.0):
    """Toglie sotto 'lo', sopra 'hi' e il ronzio di rete (dominio delle frequenze)."""
    x = np.asarray(x, float)
    X = np.fft.rfft(x - x.mean(axis=-1, keepdims=True), axis=-1)
    f = np.fft.rfftfreq(x.shape[-1], 1 / fs)
    X[..., (f < lo) | (f > hi) | banda_rete(f)] = 0
    return np.fft.irfft(X, n=x.shape[-1], axis=-1)


def giroscopio_gradi(g, gia_in_gradi=False):
    """Giroscopio in gradi/s; valori assurdi (non finiti o oltre 2000 gradi/s) diventano 0 (capita con la scheda)."""
    g = np.asarray(g, float)
    g = g if gia_in_gradi else np.degrees(g)
    return np.where(np.isfinite(g) & (np.abs(g) <= 2000), g, 0.0)


def inclinazione(acc):
    acc = np.asarray(acc, float).mean(axis=1)
    roll = np.degrees(np.arctan2(acc[1], acc[2]))
    pitch = np.degrees(np.arctan2(acc[0], np.hypot(acc[1], acc[2])))
    return float(roll), float(pitch)


# ------------------------------------------------------------------ sentinella degli artefatti
# Soglie in "volte il valore tipico a riposo". Tabella del montaggio, misurata su registrazioni
# di prova: si usa quando la taratura del giorno viene saltata.
TABELLA_ARTEFATTI = {
    "lenta": {"Fz": 3, "AF7": 3, "AF8": 3}, "lenta_altri": 4,
    "muscoli_diffusi": 5, "muscoli_locali": 8, "giroscopio": 3,
    "fonte": "tabella del montaggio (registrazioni di prova)"}
SOGLIA_POSTURA_GRADI = 12


def picco_alfa(eeg, fs, secondi=2.0):
    """Picco Alfa individuale (IAF, "individual alpha frequency") sui canali dati, a riposo.

    Spettro medio su finestre di 2 s (mediana, robusta ai disturbi), tolto l'andamento di fondo 1/f stimato con una
    retta in scala log-log fuori da 7-14 Hz (idea di specparam, Donoghue et al. 2020); il picco e' il massimo del
    residuo fra 7 e 13,5 Hz, accettato solo se sporge almeno di 0,15 (in log10, cioe' circa +40%) e non sta sul bordo. None se non c'e'."""
    eeg = np.asarray(eeg, float)
    n = int(secondi * fs)
    if eeg.ndim != 2 or eeg.shape[1] < 3 * n:
        return None
    seg = [eeg[:, i:i + n] for i in range(0, eeg.shape[1] - n + 1, n // 2)]
    f, P = spettro(np.stack(seg), fs)             # (segmenti, canali, frequenze)
    P = np.median(P, axis=0).mean(axis=0)
    k = (f >= 2) & (f <= 40) & ((f < 7) | (f > 14))
    if k.sum() < 5:
        return None
    a, b = np.polyfit(np.log10(f[k]), np.log10(P[k] + 1e-12), 1)
    sel = (f >= 7) & (f <= 13.5)
    res = np.log10(P[sel] + 1e-12) - (a * np.log10(f[sel]) + b)
    i = int(np.argmax(res))
    if res[i] - np.median(res) < 0.15 or i in (0, len(res) - 1):   # niente picco, o solo il bordo della banda
        return None
    if 0 < i < len(res) - 1:                      # interpolazione parabolica fra i tre punti attorno al massimo
        y0, y1, y2 = res[i - 1], res[i], res[i + 1]
        d = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2) if (y0 - 2 * y1 + y2) != 0 else 0.0
        return float(f[sel][i] + d * (f[1] - f[0]))
    return float(f[sel][i])


def bande_personali(iaf):
    """Bande dal picco Alfa personale (schema di Klimesch, adattato): Alfa IAF-2..IAF+2, Theta della nuca
    IAF-6..IAF-3 (non sotto 3,5 Hz), Theta frontale 4..min(8, IAF-2). Senza picco: 8-12, 4-7, 4-8."""
    if iaf is None:
        return {"alfa": (8.0, 12.0), "theta": (4.0, 7.0), "theta_fm": (4.0, 8.0), "iaf": None}
    iaf = float(np.clip(iaf, 7.5, 13.0))
    return {"alfa": (round(iaf - 2, 2), round(iaf + 2, 2)), "theta": (round(max(3.5, iaf - 6), 2), round(iaf - 3, 2)),
            "theta_fm": (4.0, round(min(8.0, iaf - 2), 2)), "iaf": round(iaf, 2)}


class Sentinella:
    """Riconosce gli artefatti in una finestra (1 s), in volte il riposo della stessa partita: onda lenta
    (ammiccamenti, deglutizioni), attivita' 25-45 Hz (muscoli), giroscopio (testa), accelerometro (postura)."""

    def __init__(self, fs, nomi, soglie=None):
        self.fs = fs
        self.nomi = list(nomi)
        self.rif = None
        tab = dict(TABELLA_ARTEFATTI)
        self.s = {**tab, **soglie} if isinstance(soglie, dict) and "lenta" in soglie else tab

    def _soglie_lenta(self, n):
        return np.array([self.s["lenta"].get(x, self.s["lenta_altri"]) for x in self.nomi[:n]], float)

    def misure(self, eeg, gyro):
        f, P = spettro(eeg, self.fs)
        emg = potenza(f, P, 25, 45)
        lenta = pulisci(eeg, self.fs, 0.5, 6)
        esc = lenta.max(-1) - lenta.min(-1)
        mov = float(np.sqrt((np.asarray(gyro, float) ** 2).sum(0)).mean()) if gyro is not None and gyro.size else 0.0
        return emg, esc, mov

    def calibra(self, eeg, gyro, secondi=1.0, acc=None):
        n = int(secondi * self.fs)
        k = max(1, eeg.shape[1] // n)
        emg, esc, mov = [], [], []
        for i in range(k):
            e, s_, m = self.misure(eeg[:, i * n:(i + 1) * n], None if gyro is None else gyro[:, i * n:(i + 1) * n])
            emg.append(e); esc.append(s_); mov.append(m)
        self.rif = {"emg": np.median(emg, 0), "esc": np.median(esc, 0), "mov": float(np.median(mov)),
                    "postura": inclinazione(acc) if acc is not None and np.size(acc) else None}

    def scarto_postura(self, acc):
        if self.rif is None or self.rif.get("postura") is None or acc is None or not np.size(acc):
            return 0.0
        r, p = inclinazione(acc)
        r0, p0 = self.rif["postura"]
        return float(np.hypot(r - r0, p - p0))

    def maschera(self, eeg, gyro, saturazione=None, acc=None):
        """(canali disturbati, codice del motivo). Codici: saturo, testa, postura, muscoli, fronte, occhi."""
        n = eeg.shape[0]
        self.lente_ultima = None        # escursioni lente per canale nell'ultima finestra (ammiccamenti)
        if self.rif is None:
            return np.zeros(n, bool), ""
        m = np.zeros(n, bool)
        motivo = ""
        if saturazione is not None and np.any(np.asarray(saturazione) > 0.01):
            m |= np.asarray(saturazione) > 0.01; motivo = "saturo"
        emg, esc, mov = self.misure(eeg, gyro)
        emg_rel = emg / np.maximum(self.rif["emg"], 1e-9)
        esc_rel = esc / np.maximum(self.rif["esc"], 1e-9)
        if mov > max(self.s["giroscopio"] * self.rif["mov"], self.rif["mov"] + 2.0) and mov > 1.0:
            return np.ones(n, bool), "testa"
        if self.scarto_postura(acc) > SOGLIA_POSTURA_GRADI:
            return np.ones(n, bool), "postura"
        if (emg_rel > self.s["muscoli_diffusi"]).sum() >= max(1, n / 2):
            return np.ones(n, bool), "muscoli"
        loc = np.array([self.s.get("muscoli_locali_canale", {}).get(x, self.s["muscoli_locali"])
                        for x in self.nomi[:n]], float)
        if np.any(emg_rel > loc):
            m |= emg_rel > loc; motivo = motivo or "fronte"
        lente = esc_rel > self._soglie_lenta(n)
        self.lente_ultima = lente
        if lente.any():
            m |= lente; motivo = motivo or "occhi"
        return m, motivo

    def ammicca(self, canali):
        """True se nell'ultima finestra giudicata c'e' un'escursione lenta (ammiccamento) su uno di questi canali.
        Serve a usare AF7 e AF8, sopra gli occhi, come sentinelle per Fz e FCz, dove lo stesso ammiccamento arriva
        piu' debole e puo' restare sotto la soglia del canale."""
        lente = getattr(self, "lente_ultima", None)
        return bool(lente is not None and len(canali) and np.asarray(lente)[canali].any())

    def giudica(self, eeg, gyro, canali=None, saturazione=None, acc=None):
        m, motivo = self.maschera(eeg, gyro, saturazione, acc)
        idx = list(range(eeg.shape[0])) if canali is None else list(canali)
        return bool(m[idx].any()), motivo if m[idx].any() else ""


# ------------------------------------------------------------------ controllo del contatto
SOGLIA_RMS = {"AF7": 150, "AF8": 150}     # coppette frontali: ammiccamenti nel segnale
SOGLIA_RMS_ALTRI = 60
SOGLIA_RONZIO_UV = 35
SOGLIA_MASCELLA = {"O1": 1.5, "O2": 1.5}  # lontani dalla mascella
SOGLIA_MASCELLA_ALTRI = 3


def esito_contatto(x, xm, sat, satm, fs, nomi, simulazione=False):
    """x: 10 s a riposo, xm: 3 s a denti stretti (uV). Restituisce (ok, righe, canali identici).
    Esiti: buono, saturo, grande, mascella, ronzio."""
    x = x - x.mean(axis=1, keepdims=True)
    xm = xm - xm.mean(axis=1, keepdims=True)
    fa, Pa = spettro(x, fs)
    fb, Pb = spettro(xm, fs)
    reazione = potenza(fb, Pb, 25, 45) / np.maximum(potenza(fa, Pa, 25, 45), 1e-9)
    f = np.fft.rfftfreq(x.shape[1], 1 / fs)
    X = np.fft.rfft(x, axis=1)
    rete = banda_rete(f)
    pulito = np.fft.irfft(np.where(rete | (f < 1), 0, X), n=x.shape[1], axis=1)
    solo50 = np.fft.irfft(np.where(rete, X, 0), n=x.shape[1], axis=1)
    rms, rms50 = pulito.std(axis=1), solo50.std(axis=1)
    righe, ok = [], True
    for i, pos in enumerate(nomi):
        soglia_m = SOGLIA_MASCELLA.get(pos, SOGLIA_MASCELLA_ALTRI)
        soglia_r = SOGLIA_RMS.get(pos, SOGLIA_RMS_ALTRI)
        if sat[i] > 0.01 or satm[i] > 0.2:
            esito = "saturo"
        elif rms[i] > soglia_r:
            esito = "grande"
        elif rms50[i] > SOGLIA_RONZIO_UV:          # prima del ronzio: se e' alto, e' l'informazione piu' utile
            esito = "ronzio"
        elif reazione[i] < soglia_m and not simulazione:
            esito = "mascella"
        else:
            esito = "buono"
        ok = ok and esito == "buono"
        righe.append({"posizione": pos, "segnale_uV": round(float(rms[i]), 1), "ronzio50_uV": round(float(rms50[i]), 1),
                      "saturato": round(float(sat[i]), 3), "mascella_x": round(float(reazione[i]), 1),
                      "soglia_segnale_uV": soglia_r, "soglia_ronzio_uV": SOGLIA_RONZIO_UV,
                      "soglia_mascella_x": soglia_m, "esito": esito})
    identici = False
    if x.shape[0] > 1 and not simulazione:
        r = np.corrcoef(pulito)
        identici = bool(np.nanmin(r[np.triu_indices(len(x), 1)]) > 0.98)
        ok = ok and not identici
    return ok, righe, identici


# ------------------------------------------------------------------ contatto durante la partita
SOGLIA_DERIVA_LOG10 = 0.6    # ronzio a 50 Hz salito di almeno 4 volte rispetto all'inizio


def deriva_contatto(eeg, fs, nomi, inizio=0, fine=None, finestra_s=60):
    """Ogni minuto la potenza del ronzio di rete per elettrodo: un elettrodo che aderisce meno raccoglie piu' rete."""
    fine = eeg.shape[1] if fine is None else fine
    n = int(finestra_s * fs)
    seg = int(4 * fs)
    f = np.fft.rfftfreq(seg, 1 / fs)
    sel = banda_rete(f)
    serie = {c: [] for c in nomi}
    for a in range(inizio, fine - seg + 1, n):
        if min(a + n, fine) - a < n // 2:          # l'ultimo pezzo troppo corto darebbe un valore ballerino
            break
        vals = []
        for b in range(a, min(a + n, fine) - seg + 1, seg):
            x = eeg[:, b:b + seg]
            x = x - x.mean(axis=1, keepdims=True)
            P = np.abs(np.fft.rfft(x * np.hanning(seg), axis=1)) ** 2
            vals.append(np.log10(P[:, sel].mean(axis=1) + 1e-12))
        if not vals:
            continue
        v = np.median(np.array(vals), axis=0)
        for c, val in zip(nomi, v):
            serie[c].append(float(val))
    out = {}
    for c, s in serie.items():
        if len(s) < 3:
            continue
        base = min(s[:2])
        oltre = [i for i, v in enumerate(s) if v - base >= SOGLIA_DERIVA_LOG10]
        out[c] = {"serie_log10": [round(v, 2) for v in s], "aumento_max_volte": round(10 ** (max(s) - base), 1),
                  "peggiorato_dal_minuto": oltre[0] if oltre else None}
    return out
