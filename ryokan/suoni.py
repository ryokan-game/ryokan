# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Suoni: campana, ambiente della stagione, nel Temari vento e campana a ciotola che seguono la mente, nella Lanterna
un tono continuo che cresce con la luce, note per le campanelle, bip della taratura, guida del respiro. Tutto con pygame.mixer; se l'audio non parte il gioco va avanti
in silenzio."""

import numpy as np
import pygame

from .config import RISORSE

FS = 22050
SCALA = [0, 2, 4, 7, 9, 12, 14, 16]       # pentatonica (semitoni dal la)


def _suono(onda, volume=1.0):
    # i suoni sono sintetizzati a FS; si portano alla frequenza vera del mixer (vedi _ricampiona), altrimenti con il
    # mixer a 44100 Hz suonerebbero un'ottava sopra e al doppio della velocita'
    onda = _ricampiona(np.asarray(onda, float), (pygame.mixer.get_init() or (FS,))[0])
    dati = (onda / max(1e-9, np.abs(onda).max()) * volume * 32000).astype(np.int16)
    if pygame.mixer.get_init() and pygame.mixer.get_init()[2] == 2:
        dati = np.column_stack([dati, dati])
    return pygame.sndarray.make_sound(np.ascontiguousarray(dati))


def _pizzico(freq, durata=1.6):
    """Nota pizzicata morbida (un po' koto): armoniche che si spengono a velocita' diverse."""
    t = np.arange(int(FS * durata)) / FS
    onda = sum(a * np.sin(2 * np.pi * freq * k * t) * np.exp(-t * d) for k, a, d in ((1, 1, 2.2), (2, 0.5, 4), (3, 0.25, 6),
                                                                                       (4.2, 0.08, 9)))
    onda[:int(0.004 * FS)] *= np.linspace(0, 1, int(0.004 * FS))
    return onda


def _tocco(durata=0.07):
    """Tocco leggero di legno per i pulsanti dei menu: un colpo breve, due parziali gravi e un po' di fruscio."""
    t = np.arange(int(FS * durata)) / FS
    rng = np.random.default_rng(3)
    onda = (np.sin(2 * np.pi * 620 * t) * 0.6 + np.sin(2 * np.pi * 1180 * t) * 0.25) * np.exp(-t * 70)
    onda += rng.normal(0, 1, len(t)) * np.exp(-t * 160) * 0.15
    onda[:int(0.002 * FS)] *= np.linspace(0, 1, int(0.002 * FS))
    return onda


def _campana_lontana(f0=130.81, durata=5.0):
    """Campana grave e lontana: attacco lento, parziali non armoniche, lunga coda."""
    t = np.arange(int(FS * durata)) / FS
    onda = sum(a * np.sin(2 * np.pi * f0 * k * t) * np.exp(-t * d) for k, a, d in ((1, 1, 0.7), (2.76, 0.28, 1.4),
                                                                                     (5.4, 0.07, 2.5)))
    onda *= np.minimum(1.0, t / 0.35)
    return onda


def _tono_ciclico(freq=196.0):
    """Tono continuo tipo campana tibetana strofinata: 2 s esatti, si ripete senza scatti."""
    n = 2 * FS
    t = np.arange(n) / FS
    onda = (np.sin(2 * np.pi * freq * t) + 0.45 * np.sin(2 * np.pi * freq * 2.0 * t + 1)
            + 0.18 * np.sin(2 * np.pi * freq * 3.0 * t + 2)) * (1 + 0.12 * np.sin(2 * np.pi * 0.5 * t))
    return onda


def _ciotola(f0=220.0, secondi=4.0):
    """Campana a ciotola strofinata, in loop di 4 s senza scatti: le parziali della ciotola (circa 1 : 2,7 : 5,1),
    ognuna doppia, con due frequenze vicine che battono piano (il tremolio tipico della ciotola), e un'ottava sotto
    appena accennata. Ogni frequenza fa un numero intero di oscillazioni nel giro."""
    n = int(FS * secondi)
    t = np.arange(n) / FS
    onda = 0.35 * np.sin(2 * np.pi * round(f0 / 2 * secondi) / secondi * t)
    for k, a, b in ((1.0, 1.0, 0.5), (2.71, 0.32, 0.75), (5.15, 0.09, 1.0)):
        f = round(f0 * k * secondi) / secondi
        onda += a * (np.sin(2 * np.pi * f * t + k) + 0.8 * np.sin(2 * np.pi * (f + b) * t + 2 * k)) / 1.8
    return onda


def _accordo(note, secondi=4.0):
    """Accordo morbido che si ripete senza scatti (ogni frequenza fa un numero intero di oscillazioni nel giro): per
    ogni nota la fondamentale con due armoniche deboli e una seconda voce piu' alta di 0,25 Hz, che da' un lento
    battimento, come un coro. note: [(frequenza, volume)]."""
    n = int(FS * secondi)
    t = np.arange(n) / FS
    onda = np.zeros(n)
    for f, v in note:
        f = round(f * secondi) / secondi
        for k, a in ((1, 1.0), (2, 0.18), (3, 0.05)):
            onda += v * a * (np.sin(2 * np.pi * f * k * t) + np.sin(2 * np.pi * (f + 0.25) * k * t + 1.0)) / 2
    return onda


def _giro(secondi=4.0):
    return np.arange(int(FS * secondi)) / FS


def _f(f, secondi=4.0):
    return round(f * secondi) / secondi          # numero intero di oscillazioni nel giro: niente scatti


def _campana(f0):
    """Campana tibetana strofinata: parziali non armoniche che respirano piano."""
    t = _giro()
    onda = np.zeros_like(t)
    for k, a in ((1.0, 1.0), (2.76, 0.35), (5.4, 0.12)):
        f = _f(f0 * k)
        onda += a * np.sin(2 * np.pi * f * t) * (1 + 0.25 * np.sin(2 * np.pi * 0.5 * t + k))
    return onda


def _flauto(f0):
    """Nota sola, rotonda, con un vibrato leggero (5 al secondo)."""
    t = _giro()
    f = _f(f0)
    ph = 2 * np.pi * f * t + 0.004 * f / 5 * np.sin(2 * np.pi * 5 * t)
    return np.sin(ph) + 0.12 * np.sin(2 * ph)


def _basso(f0):
    """Ottava bassa e morbida, con un lento tremolo: piu' una presenza che una nota."""
    t = _giro()
    f = _f(f0)
    return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t)) * (1 + 0.15 * np.sin(2 * np.pi * 0.5 * t))


# timbri del respiro guidato: (inspirazione, espirazione), l'espirazione sempre piu' grave
TIMBRI_RESPIRO = {
    "accordo": lambda: (_accordo([(261.63, 1.0), (392.0, 0.5)]), _accordo([(174.61, 1.0), (261.63, 0.5)])),
    "campana": lambda: (_campana(220.0), _campana(164.81)),
    "flauto": lambda: (_flauto(392.0), _flauto(293.66)),
    "basso": lambda: (_basso(110.0), _basso(73.42)),
}


# Vento del Temari e del Respiro. Tre caratteri, tutti con rumore caldo (fra rosa e marrone: piu' energia nei gravi,
# niente fruscio acuto), un passa-basso morbido con una leggera risonanza e raffiche lente di 4-16 s, che cambiano
# insieme forza e chiarezza del suono. Il giro e' costruito con la trasformata di Fourier su tutta la sua durata,
# quindi e' periodico per costruzione: fine e inizio combaciano e non serve sfumare (prima la sfumatura di 1 s ai
# bordi faceva un "buco" ogni 8 s).
#   A "brezza": morbida, raffiche contenute (il volume resta guidato soprattutto dal gioco); la scelta di default
#   B "raffiche": piu' viva, il filtro si apre molto nelle raffiche, come il vento fra i pini
#   C "lontano": molto scuro e quasi fermo, un soffio grave in lontananza
VENTO = "C"
VENTO_TEMARI = 1.15     # il vento del Temari un poco piu' forte
_VENTI = {
    # alfa: pendenza del rumore (1 rosa, 2 marrone); hp: sotto questa frequenza si toglie, perche' gli altoparlanti
    # di un portatile non la rendono e farebbe solo rimbombare le cuffie; scuro/chiaro: taglio del passa-basso fra le
    # raffiche e nel pieno di una raffica (Hz); ris: risonanza sul taglio; prof: quanto la raffica alza il volume;
    # apre: quanto la raffica apre il filtro
    "A": dict(alfa=1.0, hp=110.0, scuro=320.0, chiaro=650.0, ris=0.40, prof=0.30, apre=0.80),
    "B": dict(alfa=0.9, hp=100.0, scuro=340.0, chiaro=1000.0, ris=0.60, prof=0.50, apre=1.00),
    "C": dict(alfa=1.4, hp=80.0, scuro=200.0, chiaro=380.0, ris=0.30, prof=0.20, apre=0.50),
}


def _vento(secondi=16, variante=None, seme=4):
    """Vento in loop di `secondi` s, senza scatti al punto di ripresa. variante: 'A', 'B' o 'C' (vedi VENTO)."""
    p = _VENTI[variante or VENTO]
    rng = np.random.default_rng(seme)
    n = int(secondi * FS)
    f = np.fft.rfftfreq(n, 1 / FS)
    fs = np.maximum(f, 1.0)
    X = np.fft.rfft(rng.normal(0, 1, n))
    X *= fs ** (-p["alfa"] / 2)                                   # rumore caldo: potenza come 1/f^alfa
    X *= 1 / (1 + (p["hp"] / fs) ** 4)                            # niente rombo sotto hp

    def passa_basso(fc):
        # pendenza dolce (2 poli) con un piccolo rigonfiamento sul taglio, come una cavita' che risuona appena
        return (1 / np.sqrt(1 + (f / fc) ** 4)) * (1 + p["ris"] * np.exp(-((f - fc) / (0.35 * fc)) ** 2))

    scuro = np.fft.irfft(X * passa_basso(p["scuro"]), n)
    chiaro = np.fft.irfft(X * passa_basso(p["chiaro"]), n)
    chiaro *= np.std(scuro) / max(1e-12, np.std(chiaro))
    # raffiche: rumore lentissimo (componenti fra 1/16 e 1/4 Hz), anch'esso periodico sul giro
    G = np.fft.rfft(rng.normal(0, 1, n))
    G[(f < 1 / 16.5) | (f > 0.25)] = 0
    g = np.fft.irfft(G, n)
    g = (g - g.min()) / max(1e-12, g.max() - g.min())             # 0-1
    g = g * g * (3 - 2 * g)                                       # salite e discese morbide
    b = p["apre"] * g
    y = ((1 - b) * scuro + b * chiaro) * (1 - p["prof"] + p["prof"] * g)
    return y / max(1e-12, np.abs(y).max())


def _ricampiona(onda, fs):
    """Porta un giro sintetizzato a FS alla frequenza vera del mixer. pygame.init() (chiamato dall'app prima di
    Suoni) apre il mixer a 44100 Hz, e allora pre_init(FS) non conta piu': un suono fatto a 22050 Hz suonerebbe al
    doppio della velocita', un'ottava sopra. Si ricampiona con la trasformata di Fourier, che lascia il giro
    periodico (nessuno scatto alla ripresa)."""
    if not fs or int(fs) == FS:
        return onda
    n = len(onda)
    m = int(round(n * fs / FS))
    X = np.fft.rfft(onda)
    Y = np.zeros(m // 2 + 1, complex)
    k = min(len(X), len(Y))
    Y[:k] = X[:k]
    return np.fft.irfft(Y, m) * m / n


class Suoni:
    def __init__(self, volume=0.7, ambiente=True):
        self.ok = False
        self.musica_attiva = False
        self.volume = volume
        self.ambiente_attivo = ambiente
        try:
            pygame.mixer.pre_init(FS, -16, 2, 1024)
            pygame.mixer.init()
            pygame.mixer.set_num_channels(16)
            self.ok = True
        except Exception:
            return
        self.file = {}
        for nome in ("campana", "usignolo", "campanelli", "stagno"):
            try:
                self.file[nome] = pygame.mixer.Sound(str(RISORSE / "suoni" / f"{nome}.ogg"))
            except Exception:
                pass
        # tutti i suoni sintetizzati passano da _suono, che li porta alla frequenza vera del mixer
        self.fs = (pygame.mixer.get_init() or (FS,))[0]
        self.file["vento"] = _suono(_vento(), 0.5)
        self.note = [_suono(_pizzico(220 * 2 ** (k / 12)), 0.6) for k in SCALA]
        self.acuto = _suono(_pizzico(880, 0.5), 0.5)
        self.grave = _suono(_pizzico(440, 0.6), 0.5)
        self.tono = _suono(_tono_ciclico(), 0.5)
        self.lontana = _suono(_campana_lontana(), 0.5)
        self.ciotola = _suono(_ciotola(), 0.5)
        self.tocco = _suono(_tocco(), 0.5)
        self.ch_tvento = self.ch_tciotola = None
        # guida del respiro: due accordi in loop, che app.Respiro alza e abbassa a ogni fotogramma seguendo la luna
        self._timbri = {}
        self.ch_su = self.ch_giu = None
        self.ch_tono = self.ch_amb = None
        self.ch_tvento = self.ch_tciotola = None
        self.amb2 = None

    def suona(self, nome, vol=1.0):
        if not self.ok:
            return
        s = {"acuto": self.acuto, "grave": self.grave}.get(nome) or self.file.get(nome)
        if s:
            s.set_volume(self.volume * vol)
            s.play()

    def clic(self):
        """Suono dei pulsanti nei menu, molto basso."""
        if self.ok and getattr(self, "tocco", None):
            self.tocco.set_volume(self.volume * 0.22)
            self.tocco.play()

    def nota(self, k, vol=0.8):
        if self.ok:
            n = self.note[k % len(self.note)]
            n.set_volume(self.volume * vol)
            n.play()

    def ambiente(self, stagione):
        """Suono d'ambiente fisso e basso (costante: non disturba la misura)."""
        if not self.ok or not self.ambiente_attivo:
            return
        self.ferma_ambiente()
        # d'inverno nessun ambiente fisso: il vento e' un segnale (Temari e Respiro), non uno sfondo
        nome = {"primavera": "campanelli", "estate": "stagno", "autunno": "campanelli", "inverno": None}[stagione]
        s = self.file.get(nome) if nome else None
        if s:
            s.set_volume(self.volume * 0.18)
            self.ch_amb = s.play(loops=-1, fade_ms=3000)
        if stagione == "primavera" and "usignolo" in self.file:
            self.amb2 = self.file["usignolo"]

    def ogni_tanto(self, dt):
        """Il canto dell'usignolo in primavera, raro."""
        if self.ok and self.amb2 is not None and np.random.random() < dt / 40:
            self.amb2.set_volume(self.volume * 0.22)
            self.amb2.play()

    def respiro_avvia(self, timbro="accordo"):
        """Fa partire i due suoni del respiro, muti: il volume lo decide respiro_volumi a ogni fotogramma."""
        if not self.ok or self.ch_su is not None:
            return
        if timbro not in TIMBRI_RESPIRO:
            timbro = "accordo"
        if timbro not in self._timbri:
            su, giu = TIMBRI_RESPIRO[timbro]()
            self._timbri[timbro] = (_suono(su, 0.3), _suono(giu, 0.3))
        su, giu = self._timbri[timbro]
        self.ch_su = su.play(loops=-1)
        self.ch_giu = giu.play(loops=-1)
        for ch in (self.ch_su, self.ch_giu):
            if ch is not None:
                ch.set_volume(0.0)

    def respiro_volumi(self, su, giu):
        """Volume (0-1) dell'accordo dell'inspirazione e di quello dell'espirazione."""
        if not self.ok:
            return
        if self.ch_su is not None:
            self.ch_su.set_volume(max(0.0, min(1.0, su)) * self.volume * 0.4)
        if self.ch_giu is not None:
            self.ch_giu.set_volume(max(0.0, min(1.0, giu)) * self.volume * 0.45)

    def respiro_ferma(self):
        if not self.ok:
            return
        for ch in (self.ch_su, self.ch_giu):
            if ch is not None:
                ch.fadeout(400)
        self.ch_su = self.ch_giu = None

    def paesaggio_avvia(self):
        """Paesaggio sonoro del Respiro, che segue il battito: vento (battito sopra il riposo) e stagno (battito calmo).
        Partono muti; il volume lo decide paesaggio(agitazione) a ogni fotogramma."""
        if not self.ok or not self.ambiente_attivo or getattr(self, "ch_vento", None) is not None:
            return
        self.ch_vento = self.file["vento"].play(loops=-1) if "vento" in self.file else None
        self.ch_stagno = self.file["stagno"].play(loops=-1) if "stagno" in self.file else None
        self.paesaggio(0.0)

    def paesaggio(self, agitazione):
        """agitazione 0-1: 0 = battito al riposo o sotto (stagno quieto), 1 = molto sopra (vento forte)."""
        if not self.ok:
            return
        a = max(0.0, min(1.0, agitazione))
        if getattr(self, "ch_vento", None) is not None:
            self.ch_vento.set_volume(self.volume * (0.04 + 0.42 * a ** 1.3))
        if getattr(self, "ch_stagno", None) is not None:
            self.ch_stagno.set_volume(self.volume * (0.05 + 0.2 * (1 - a)))

    def paesaggio_ferma(self):
        if not self.ok:
            return
        for ch in (getattr(self, "ch_vento", None), getattr(self, "ch_stagno", None)):
            if ch is not None:
                ch.fadeout(1200)
        self.ch_vento = self.ch_stagno = None

    def stella(self):
        """Campana lontana per una stella (battito tenuto al riposo): piu' grave e piu' piano delle lucciole."""
        if self.ok:
            self.lontana.set_volume(self.volume * 0.38)
            self.lontana.play()

    def lucciola(self, tipo="minimo"):
        """Nota leggera per una lucciola: acuta per un battito piu' basso, un po' piu' grave per un ritorno giu'."""
        if self.ok:
            da, a = (len(self.note) // 2, len(self.note)) if tipo == "minimo" else (2, len(self.note) // 2 + 1)
            n = self.note[np.random.randint(da, a)]
            n.set_volume(self.volume * 0.44)
            n.play()

    def musica(self, accesa):
        """Musica dei menu (risorse/suoni/musica.ogg, in streaming): entra e esce sfumando."""
        if not self.ok or accesa == self.musica_attiva:
            return
        try:
            if accesa:
                pygame.mixer.music.load(str(RISORSE / "suoni" / "musica.ogg"))
                pygame.mixer.music.set_volume(self.volume * 0.45)
                pygame.mixer.music.play(loops=-1, fade_ms=2500)
            else:
                pygame.mixer.music.fadeout(1500)
            self.musica_attiva = accesa
        except Exception:
            self.musica_attiva = False

    def aggiorna(self, imp):
        """Volume e ambiente cambiati nelle Impostazioni."""
        self.volume, self.ambiente_attivo = imp["volume"], imp["ambiente"]
        if self.ok and self.musica_attiva:
            pygame.mixer.music.set_volume(self.volume * 0.45)

    def ferma_ambiente(self):
        if self.ok and self.ch_amb is not None:
            self.ch_amb.fadeout(1500)
            self.ch_amb = None
        self.amb2 = None

    def tono_continuo(self, livello):
        """livello 0-1: volume del tono che accompagna l'altezza della palla."""
        if not self.ok:
            return
        if self.ch_tono is None:
            self.tono.set_volume(0.0)
            self.ch_tono = self.tono.play(loops=-1)
        self.tono.set_volume(self.volume * (0.02 + 0.33 * max(0.0, min(1.0, livello))))

    def ferma_tono(self):
        if self.ok and self.ch_tono is not None:
            self.ch_tono.fadeout(800)
            self.ch_tono = None
        self.temari_ferma()

    def temari_volumi(self, agitazione, colore):
        """Suono del Temari, a ogni fotogramma. agitazione 0-1: il vento, quasi muto con la mente quieta e forte con la
        mente agitata. colore 0-1 (la palla grigia o a colori): la campana a ciotola, che risuona solo mentre la palla
        e' a colori. I due suoni partono muti alla prima chiamata."""
        if not self.ok:
            return
        if self.ch_tvento is None and "vento" in self.file:
            self.ch_tvento = self.file["vento"].play(loops=-1)
            self.ch_tciotola = self.ciotola.play(loops=-1)
            for ch in (self.ch_tvento, self.ch_tciotola):
                if ch is not None:
                    ch.set_volume(0.0)
        a = max(0.0, min(1.0, agitazione))
        c = max(0.0, min(1.0, colore))
        if self.ch_tvento is not None:
            self.ch_tvento.set_volume(VENTO_TEMARI * (self.volume * (0.02 + 0.42 * a ** 1.3)))
        if self.ch_tciotola is not None:
            self.ch_tciotola.set_volume(self.volume * 0.4 * c ** 1.5)

    def temari_ferma(self):
        if not self.ok:
            return
        for ch in (self.ch_tvento, self.ch_tciotola):
            if ch is not None:
                ch.fadeout(1200)
        self.ch_tvento = self.ch_tciotola = None

    def ferma_tutto(self):
        if self.ok:
            pygame.mixer.fadeout(600)
            pygame.mixer.music.fadeout(600)
            self.musica_attiva = False
        self.ch_tono = self.ch_amb = None
