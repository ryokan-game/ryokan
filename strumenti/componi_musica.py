# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Compone e sintetizza la musica dei menu (ryokan/risorse/suoni/musica.ogg): un brano lento in stile cinese,
scala pentatonica su re (re, mi, fa diesis, la, si), circa 87 secondi, che si ripete senza scatti.

Strumenti, tutti sintetizzati qui (nessun campione esterno; la musica e' CC BY-NC-SA 4.0 come le altre opere originali):
- guzheng (cetra cinese): corda pizzicata con l'algoritmo di Karplus-Strong, con le scivolate verso l'alto
  ("tui") e il vibrato ("rou") tipici dello strumento;
- xiao (flauto verticale di bambu'): seno con poche armoniche, vibrato lento e fiato;
- bordone basso (re e la) e un riverbero semplice (filtri a pettine e passa-tutto).

Uso: python strumenti/componi_musica.py   (serve scipy e soundfile, solo per comporre: il gioco non li usa)
"""
from pathlib import Path

import numpy as np
from scipy.signal import butter, lfilter

FS = 44100
BPM = 66
BATTITO = 60 / BPM
QUI = Path(__file__).resolve().parent.parent
RNG = np.random.default_rng(1758)              # anno di nascita di Ryokan: sempre lo stesso brano

NOTE = {"D3": 146.83, "A2": 110.0, "B2": 123.47, "E3": 164.81, "F#3": 185.0, "A3": 220.0, "B3": 246.94,
        "D4": 293.66, "E4": 329.63, "F#4": 369.99, "A4": 440.0, "B4": 493.88, "D5": 587.33, "E5": 659.25,
        "F#5": 739.99, "A5": 880.0, "B5": 987.77}


def distorci(x, rapporto):
    """Cambia l'altezza nel tempo leggendo il suono piu' o meno in fretta (rapporto 1 = invariato)."""
    pos = np.cumsum(rapporto)
    pos = pos[pos < len(x) - 1]
    return np.interp(pos, np.arange(len(x)), x)


def guzheng(f, durata, forza=1.0, scivola=0.0, vibrato=False):
    n = int(FS * (durata + 2.5))
    ritardo = FS / f - 0.5                     # la media di due campioni aggiunge mezzo campione di ritardo
    N = int(ritardo)
    fr = ritardo - N                           # parte frazionaria: interpolazione lineare, per l'intonazione
    ecc = RNG.uniform(-1, 1, N)
    b_, a_ = butter(2, min(0.95, 5 * f / (FS / 2)))
    ecc = lfilter(b_, a_, ecc)                 # plettro morbido: niente fruscio acuto all'attacco
    x = np.zeros(n)
    x[:N] = ecc
    g = 0.9965 if f < 300 else 0.998
    a = np.zeros(N + 3)
    a[0] = 1
    a[N] = -g * 0.5 * (1 - fr)
    a[N + 1] = -g * 0.5
    a[N + 2] = -g * 0.5 * fr
    y = lfilter([1], a, x)
    y *= forza / (np.max(np.abs(y[:N * 4])) + 1e-9)
    t = np.arange(len(y)) / FS
    rapp = np.ones(len(y))
    if scivola:                                # "tui": parte da sotto e sale alla nota
        k = t < 0.22
        rapp[k] = 2 ** (-scivola / 12 * (1 - t[k] / 0.22))
    if vibrato:                                # "rou": vibrato della mano sinistra sulle note lunghe
        k = t > 0.35
        rapp[k] *= 1 + 0.007 * np.sin(2 * np.pi * 5.2 * (t[k] - 0.35)) * np.minimum(1, (t[k] - 0.35) / 0.5)
    y = distorci(y, rapp)
    fine = int(FS * (durata + 0.4))            # la corda si smorza dopo la durata scritta
    inv = np.ones(len(y))
    if fine < len(y):
        inv[fine:] = np.exp(-np.arange(len(y) - fine) / (FS * 0.35))
    return y * inv


def xiao(f, durata, forza=0.5):
    n = int(FS * (durata + 0.6))
    t = np.arange(n) / FS
    vib = 1 + 0.006 * np.sin(2 * np.pi * 4.8 * t) * np.clip((t - 0.5) / 0.8, 0, 1)
    fase = 2 * np.pi * np.cumsum(f * vib) / FS
    s = np.sin(fase) + 0.22 * np.sin(2 * fase) + 0.07 * np.sin(3 * fase)
    b, a = butter(2, [f * 0.9 / (FS / 2), min(0.99, f * 1.6 / (FS / 2))], btype="band")
    fiato = lfilter(b, a, RNG.normal(0, 1, n)) * 0.06
    inv = np.clip(t / 0.35, 0, 1) * np.clip((durata + 0.6 - t) / 0.6, 0, 1)
    inv *= 1 + 0.08 * np.sin(2 * np.pi * 0.3 * t)  # respiro del suonatore
    return (s + fiato) * inv * forza / 1.3


def bordone(durata):
    n = int(FS * durata)
    t = np.arange(n) / FS
    s = np.zeros(n)
    for f, v in ((NOTE["D3"] / 2, 0.5), (NOTE["D3"], 0.35), (NOTE["A3"] / 2, 0.25)):
        f = round(f * durata) / durata          # numero intero di oscillazioni nel giro: nessuno scatto quando riparte
        s += v * np.sin(2 * np.pi * f * t + RNG.uniform(0, 6.28)) * (0.75 + 0.25 * np.sin(2 * np.pi * 4 * t / durata + f))
    return s * 0.18


def riverbero(x, misto=0.28):
    out = np.zeros_like(x)
    for d, g in ((1557, 0.82), (1617, 0.81), (1491, 0.83), (1422, 0.80), (1277, 0.79), (1356, 0.80)):
        d = int(d * FS / 25000)
        a = np.zeros(d + 1); a[0] = 1; a[d] = -g
        out += lfilter([1], a, lfilter([0.5, 0.5], [1], x))
    for d in (556, 441):
        d = int(d * FS / 25000)
        b = np.zeros(d + 1); b[0] = -0.5; b[d] = 1
        a = np.zeros(d + 1); a[0] = 1; a[d] = -0.5
        out = lfilter(b, a, out)
    out /= 6
    return (1 - misto) * x + misto * out


# ------------------------------------------------------------------ partitura (battiti; 96 battiti = 24 battute)
# guzheng: (battito, nota, durata, forza, scivolata in semitoni)
FRASE_A = [(0, "A4", 1, .8, 0), (1, "B4", .5, .6, 0), (1.5, "D5", 1.5, .9, 2), (3, "B4", 1, .6, 0), (4, "A4", 2, .8, 0),
           (6, "F#4", 1, .6, 0), (7, "E4", 1, .6, 0), (8, "D4", 2, .8, 0), (10, "E4", .5, .5, 0), (10.5, "F#4", .5, .5, 0),
           (11, "A4", 1, .7, 0), (12, "E4", 3, .8, 2)]
FRASE_A2 = [(0, "A4", 1, .8, 0), (1, "B4", .5, .6, 0), (1.5, "D5", 1.5, .9, 2), (3, "E5", 1, .7, 0), (4, "D5", 2, .8, 0),
            (6, "B4", 1, .6, 0), (7, "A4", 1, .6, 0), (8, "B4", 1, .7, 0), (9, "A4", .5, .5, 0), (9.5, "F#4", .5, .5, 0),
            (10, "E4", 1, .6, 0), (11, "F#4", 1, .6, 0), (12, "D4", 4, .9, 0)]
CODA = [(0, "D5", 2, .8, 2), (2, "B4", 1, .6, 0), (3, "A4", 1, .6, 0), (4, "F#4", 2, .7, 0), (6, "E4", 2, .7, 2),
        (8, "D4", 6, .8, 0)]
FLAUTO = [(32, "F#5", 4), (36, "E5", 2), (38, "D5", 2), (40, "E5", 3), (43, "A4", 1), (44, "B4", 4),
          (48, "A5", 3), (51, "F#5", 1), (52, "E5", 4), (56, "D5", 2), (58, "B4", 2), (60, "A4", 4)]
ARPEGGI_B = ["D4", "A4", "D5", "A4"]
RADICI = ["D3", "D3", "B2", "A2"]              # una per battuta, a giro


def partitura():
    g = [(b, n, d, f, s) for b, n, d, f, s in FRASE_A]
    g += [(b + 16, n, d, f, s) for b, n, d, f, s in FRASE_A2]
    for battuta in range(8, 16):                # parte B: il flauto canta, la cetra arpeggia piano
        for k, n in enumerate(ARPEGGI_B):
            if k % 2 == 0:
                g.append((battuta * 4 + k, n if battuta % 4 != 2 else n.replace("D", "B").replace("A4", "F#4"), 2, .22, 0))
    g += [(b + 64, n, d, f, s) for b, n, d, f, s in FRASE_A]
    g += [(b + 80, n, d, f, s) for b, n, d, f, s in CODA]
    bassi = []
    for battuta in range(24):
        r = RADICI[battuta % 4]
        quinta = {"D3": "A3", "B2": "F#3", "A2": "E3"}[r]
        bassi += [(battuta * 4, r, 2, .55), (battuta * 4 + 1.5, quinta, 1.5, .3), (battuta * 4 + 2.5, r.replace("3", "4").replace("2", "3"), 1, .22)]
    return g, bassi


def componi():
    durata = 96 * BATTITO
    coda = 6.0
    n = int(FS * (durata + coda))
    mix = np.zeros(n)

    def aggiungi(x, t, vol):
        i = max(0, int(t * FS))
        m = min(len(x), n - i)
        mix[i:i + m] += vol * x[:m]

    g, bassi = partitura()
    for b, nota, d, f, s in g:
        umano = RNG.normal(0, 0.012)           # piccole imprecisioni di tempo, come un musicista
        aggiungi(guzheng(NOTE[nota], d * BATTITO, f, s, vibrato=d >= 2), b * BATTITO + umano, 0.55)
    for b, nota, d, f in bassi:
        aggiungi(guzheng(NOTE[nota], d * BATTITO, f), b * BATTITO, 0.35)
    for b, nota, d in FLAUTO:
        aggiungi(xiao(NOTE[nota], d * BATTITO), b * BATTITO, 0.24)
    mix[:int(FS * durata)] += bordone(durata)
    mix = riverbero(mix)
    # anello senza scatti: la coda (riverbero e ultime note) si somma all'inizio del giro successivo
    giro = mix[:int(FS * durata)].copy()
    resto = mix[int(FS * durata):]
    giro[:len(resto)] += resto
    giro = lfilter(*butter(1, 40 / (FS / 2), btype="high"), giro)
    giro *= 0.6 / np.max(np.abs(giro))        # circa -4,4 dB di picco: musica di sottofondo
    return giro


if __name__ == "__main__":
    import soundfile as sf
    x = componi()
    dest = QUI / "ryokan" / "risorse" / "suoni" / "musica.ogg"
    with sf.SoundFile(dest, "w", FS, 1, format="OGG", subtype="VORBIS") as f:
        for i in range(0, len(x), 16384):       # a pezzi: in un colpo solo alcune versioni di libsndfile si bloccano
            f.write(x[i:i + 16384].astype(np.float32))
    print(dest, round(len(x) / FS, 1), "s,", dest.stat().st_size // 1024, "KB")
