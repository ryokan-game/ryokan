# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Le tre scene di gioco. Non sanno niente di EEG: ricevono a ogni fotogramma premio (bool), dt e vicino (0-1)."""
import bisect
import math
import random

import pygame

from . import grafica as g

STACCO, ATTERRAGGIO = 0.55, 0.35        # isteresi: si stacca sopra 0,55 di carica, ricade sotto 0,35


class Palla:
    """Fisica comune: la carica sale con il premio, la palla si stacca solo sopra STACCO e ricade sotto ATTERRAGGIO;
    trema quando il segnale si avvicina alla soglia. La carica sale e scende alla stessa velocita' (3 s da vuota a
    piena e ritorno): se scendesse piu' piano, un premio acceso anche solo un terzo del tempo la terrebbe in volo.
    'lenta': la palla scende piano quando atterra (zen)."""

    def __init__(self, lenta=True):
        self.carica = self.alt = self.t = self.tremolio = 0.0
        self.in_aria = False
        self.lenta = lenta

    def passo(self, premio, dt, vicino):
        self.t += dt
        if premio:
            self.carica = min(1.0, self.carica + dt / 3.0)
        else:
            self.carica = max(0.0, self.carica - dt / 3.0)
        if not self.in_aria and self.carica > STACCO:
            self.in_aria = True
        elif self.in_aria and self.carica < ATTERRAGGIO:
            self.in_aria = False
        obiettivo = max(0.0, (self.carica - ATTERRAGGIO) / (1 - ATTERRAGGIO)) if self.in_aria else 0.0
        vel = 1.2 if (obiettivo > self.alt or self.lenta) else 2.2
        self.alt += (obiettivo - self.alt) * min(1.0, dt * vel)
        self.tremolio = vicino * (1 - self.alt) if not premio else 0.25 * (1 - self.alt)
        return self.alt > 0.05


class ScenaTemari:
    """Zen: la temari di Ryokan resta ferma sul prato davanti alla capanna, con il centro sulla linea dell'orizzonte,
    dove lo sguardo si posa diritto. Non si muove mai, perche' seguire un oggetto con gli occhi abbassa l'Alfa della
    nuca e disturba gli elettrodi: quando la mente si quieta la palla si colora piano, quando il premio manca torna
    grigia come la neve. Il paesaggio fa da specchio, piano: quando la mente e' agitata cade piu' neve e l'albero
    ondeggia un poco; quando si quieta la neve si dirada e l'albero sta fermo. I movimenti restano lenti e piccoli
    (le cose che si muovono nel campo visivo abbassano l'Alfa); il segnale piu' chiaro e' il suono, vento e campana.
    'agitazione' 0-1 guida neve, albero e vento: 1 meno il colore della palla o la vicinanza alla soglia, la piu'
    alta delle due, con un ritardo di qualche secondo; fuori dalle riprese resta ferma a un valore medio.
    'volo' conta i secondi con la palla accesa (la carica sopra la soglia di accensione), come prima i secondi in aria."""

    AGIT_RIPOSO = 0.35

    def __init__(self, area, stagione, progressi, secondi_per_punto, punti_per_palla):
        self.area = pygame.Rect(area)
        self.stagione = stagione
        self.palla = Palla(lenta=True)
        self.pr = progressi
        self.spp, self.ppp = secondi_per_punto, punti_per_palla
        self.volo = 0.0                   # secondi in volo in questa partita
        self.nuovi_punti = 0
        self.consumati = 0
        self.palle_nuove = 0
        self.palla_finita = False
        r = int(self.area.h * 0.095)
        self.temari = g.Temari(r, self.pr["palle_finite"], self.pr["punti"], punti_per_palla)
        self.fondo = None
        self.evento = None                # "punto", "palla" per i suoni
        self.agitazione = self.AGIT_RIPOSO
        self._vicino = 0.0
        self.t = 0.0
        self.fiocchi = self._albero = None

    def ridimensiona(self, area):
        self.area = pygame.Rect(area)
        self.fondo = None

    def anima(self, dt, in_gioco):
        """A ogni fotogramma, in tutte le fasi: neve, albero e agitazione."""
        self.t += dt
        if in_gioco:
            meta = 1.0 - max(max(0.0, min(1.0, self.palla.alt)), 0.8 * self._vicino)
        else:
            meta = self.AGIT_RIPOSO
        self.agitazione += (meta - self.agitazione) * min(1.0, dt / 4.0)
        if self.fiocchi is not None:
            self.fiocchi.passo(dt, self.agitazione)

    def passo(self, premio, dt, vicino):
        self.evento = None
        self._vicino = vicino
        if self.palla.passo(premio, dt, vicino):
            self.volo += dt
            tot = self.pr["secondi_volo"] + self.volo
            punti_tot = int(tot // self.spp)
            punti_prima = int((self.pr["secondi_volo"] + self.volo - dt) // self.spp)
            if punti_tot > punti_prima:
                self.nuovi_punti += 1
                self.evento = "punto"
                if self.punti_correnti() >= self.ppp:      # palla finita: una nuova, con un'altra tavolozza
                    self.consumati += self.ppp
                    self.palle_nuove += 1
                    self.temari = g.Temari(self.temari.r, self.pr["palle_finite"] + self.palle_nuove, 0, self.ppp)
                    self.palla_finita = True
                    self.evento = "palla"
                self.temari.imposta(self.punti_correnti())

    def punti_correnti(self):
        return self.pr["punti"] + self.nuovi_punti - self.consumati

    def disegna(self, sup, avanzamento_giorno=0.0):
        a = self.area
        if self.fondo is None or self.fondo.get_size() != a.size:
            self.fondo = g.paesaggio(a.w, a.h, self.stagione, con_albero=False)
            self._albero = g.strato_albero(a.w, a.h, self.stagione)
            self.fiocchi = g.Fiocchi(a.w, a.h, self.stagione)
        sup.blit(self.fondo, a)
        clip = sup.get_clip()
        sup.set_clip(a)
        # l'albero ondeggia attorno al piede: quasi fermo con la mente quieta, un poco di piu' quando e' agitata
        img_a, (px, py) = self._albero
        ag = self.agitazione
        ang = (0.25 + 1.5 * ag) * math.sin(self.t * 0.5) + 0.5 * ag * math.sin(self.t * 1.13 + 1.0)
        ruot = pygame.transform.rotozoom(img_a, -ang, 1.0)
        sup.blit(ruot, ruot.get_rect(center=(a.x + px, a.y + py)))
        self.fiocchi.disegna(sup, a.x, a.y)
        sup.set_clip(clip)
        if avanzamento_giorno > 0:            # la sera che scende, piano e uniforme
            v = pygame.Surface(a.size, pygame.SRCALPHA)
            v.fill((70, 60, 90, int(55 * avanzamento_giorno)))
            sup.blit(v, a)
        p = self.palla
        img = self.temari.immagine()
        if getattr(self, "_grigia", (None,))[0] is not img:
            self._grigia = (img, pygame.transform.grayscale(img))
        cx, cy = a.x + a.w * 0.5, a.y + a.h * 0.594         # il fondo della palla alla punta dei petali
        terra = cy + img.get_height() * 0.5
        om = g.ombra_morbida(img.get_width() * 1.1, 14, 100, 5)
        sup.blit(om, (cx - om.get_width() / 2, terra - om.get_height() / 2))
        viva = max(0.0, min(1.0, p.alt))                 # 0 grigia, 1 a colori pieni; segue la carica senza scatti
        if viva > 0.03:                                   # un alone caldo appena percettibile, che non si muove
            if getattr(self, "_alone", (None,))[0] != img.get_size():
                import numpy as np
                lato = img.get_width() * 2
                yy, xx = np.mgrid[0:lato, 0:lato].astype(np.float32) - lato / 2
                al = (np.clip(1 - np.hypot(xx, yy) / (lato / 2), 0, 1) ** 2 * 255).astype(np.uint8)
                alone = pygame.Surface((lato, lato), pygame.SRCALPHA)
                alone.fill((255, 214, 150, 0))
                pygame.surfarray.pixels_alpha(alone)[:] = al.T
                self._alone = (img.get_size(), alone)
            alone = self._alone[1]
            alone.set_alpha(int(110 * viva))
            sup.blit(alone, alone.get_rect(center=(cx, cy)))
        sup.blit(self._grigia[1], self._grigia[1].get_rect(center=(cx, cy)))
        col = img.copy()
        col.set_alpha(int(255 * viva))
        sup.blit(col, col.get_rect(center=(cx, cy)))

    def livello_tono(self):
        return 0.05 + 0.9 * self.palla.alt


class ScenaLanterna:
    """Lanterna (concentrazione). Una sola schermata ferma: e' sera, una lanterna di carta
    sta al centro e non si muove mai, cosi' gli occhi possono restare fermi o socchiusi.
    - Il momento: finche' la concentrazione regge (premio) la fiamma si alza e l'alone si allarga, quando cala la luce
      si raccoglie in pochi secondi. Con la sonnolenza (Theta della nuca alta) la luce scende quasi a una brace.
    - I progressi della ripresa: ogni secondo di premio scalda il colore della carta e allarga la pozza di luce sul
      terreno, che non torna indietro. Ogni TAPPA_S secondi di premio suona una campanella, ogni volta una nota piu' alta
      della scala pentatonica, e si accende uno dei campanelli appesi sotto la lanterna: cinque = scala completa.
    - Lo sforzo (denti o fronte stretti) alza una folata di vento: la fiamma vacilla e la luce cala per un momento
      (la "lanterna nel vento")."""
    TAPPA_S = 15.0                      # secondi di premio per una campanella
    TAPPE = 5                           # campanelle per completare la scala in una ripresa
    POSTO = (0.5, 0.80)                 # base della lanterna, frazioni dell'area: non cambia mai

    def __init__(self, area, stagione, seme=None):
        self.area = pygame.Rect(area)
        self.stagione = stagione
        self.rnd = random.Random(seme)
        self.fondo = None
        self.t = 0.0
        self.vento = 0.0
        self.luce = 0.3                 # 0-1: fiamma e alone, seguono il premio in pochi secondi
        self.sonno = False
        self.evento = None
        self.tappe_tot = 0
        self.nuova_ripresa()

    def fondo_visibile(self):
        """Il paesaggio senza lanterna (per la prova dell'attenzione)."""
        if self.fondo is None or self.fondo.get_size() != self.area.size:
            self._prepara()
        return self.fondo

    def nuova_ripresa(self):
        self.progresso = 0.0            # secondi di premio nella ripresa
        self.tappe = 0

    def calore(self):
        """0-1: quanto e' avanti la ripresa (colore della carta, pozza di luce)."""
        return min(1.0, self.progresso / (self.TAPPA_S * self.TAPPE))

    def ridimensiona(self, area):
        self.area = pygame.Rect(area)
        self.fondo = None

    def passo(self, premio, dt, vicino=0.0, sforzo=False, sonno=False):
        self.evento = None
        self.t += dt
        self.sonno = sonno
        if sforzo and self.vento < 0.3:
            self.vento = 1.0
        self.vento = max(0.0, self.vento - dt / 2.0)
        meta = 1.0 if premio else (0.06 if sonno else 0.25)
        self.luce += (meta - self.luce) * min(1.0, dt * 1.0)     # sale e scende alla stessa velocita'
        if self.vento > 0.5:
            self.luce = max(0.1, self.luce - dt * 0.8)        # il vento piega e abbassa la fiamma
        if premio:
            self.progresso += dt
            if self.progresso >= (self.tappe + 1) * self.TAPPA_S:
                self.evento = ("tappa", self.tappe)
                self.tappe += 1
                self.tappe_tot += 1

    # ------------------------------------------------------------ disegno
    def _prepara(self):
        import numpy as np
        a = self.area
        self.fondo = g.paesaggio(a.w, a.h, self.stagione, seme=5, capanna_x=0.80)
        # luce additiva (si somma ai colori della scena): nero ai bordi, caldo al centro
        ra = max(20, int(a.h * 0.26))
        yy, xx = np.mgrid[-ra:ra, -ra:ra].astype(np.float32)
        q = np.exp(-(xx ** 2 + yy ** 2) / (ra * 0.48) ** 2)
        rgb = np.stack([q * 120, q * 92, q * 46], axis=-1).clip(0, 255).astype(np.uint8)
        self._alone = pygame.surfarray.make_surface(rgb.transpose(1, 0, 2))
        # pozza di luce sul terreno: ellisse morbida, schiacciata
        rx, ry = max(20, int(a.w * 0.40)), max(8, int(a.h * 0.10))
        yy, xx = np.mgrid[-ry:ry, -rx:rx].astype(np.float32)
        q = np.exp(-((xx / rx) ** 2 + (yy / ry) ** 2) * 2.4)
        rgb = np.stack([q * 70, q * 52, q * 24], axis=-1).clip(0, 255).astype(np.uint8)
        self._pozza = pygame.surfarray.make_surface(rgb.transpose(1, 0, 2))
        self._buio = pygame.Surface(a.size, pygame.SRCALPHA)

    def disegna(self, sup, avanzamento_giorno=0.0):
        a = self.area
        if self.fondo is None or self.fondo.get_size() != a.size:
            self._prepara()
        sup.blit(self.fondo, a)
        clip = sup.get_clip()
        sup.set_clip(a)
        sc = a.h / 700
        x, y = a.x + a.w * self.POSTO[0], a.y + a.h * self.POSTO[1]
        # buio della sera: piu' fitto quando la lanterna si raccoglie, ancora di piu' con la sonnolenza
        scuro = 55 + 80 * (1 - self.luce) + (35 if self.sonno else 0)
        self._buio.fill((28, 26, 40, int(min(170, scuro))))
        sup.blit(self._buio, a)
        # pozza di luce: cresce con i progressi della ripresa e non torna indietro
        c = self.calore()
        if c > 0.01:
            pw, ph = self._pozza.get_size()
            k = 0.25 + 0.75 * c
            pz = pygame.transform.smoothscale(self._pozza, (max(4, int(pw * k)), max(2, int(ph * k))))
            v = int(255 * (0.3 + 0.7 * c))
            pz.fill((v, v, v), special_flags=pygame.BLEND_RGB_MULT)
            sup.blit(pz, pz.get_rect(center=(x, y + 4 * sc)), special_flags=pygame.BLEND_RGB_ADD)
        if self.vento > 0.02:                               # folata: righe di vento attorno alla lanterna
            for k in range(5):
                yk = y - 200 * sc + k * 40 * sc
                xk = x - 300 * sc + ((self.t * 420 + k * 137) % (600 * sc))
                pygame.draw.aaline(sup, (250, 248, 240), (xk, yk), (xk + 70 * sc * self.vento, yk - 4 * sc))
        self._lanterna(sup, x, y, sc * 1.6)
        if getattr(self, "scritta", None):
            # promemoria del compito sulla carta: tenue, piu' marcato per qualche secondo quando cambia
            cx, cy = self._centro
            f = g.font(max(14, int(26 * sc * 1.6 * 0.6)), "titolo")
            img = f.render(self.scritta, True, g.INK2)
            img.set_alpha(int(110 + 120 * getattr(self, "enfasi", 0.0)))
            sup.blit(img, img.get_rect(center=(cx, cy)))
        sup.set_clip(clip)

    def _lanterna(self, sup, x, y, sc):
        """Lanterna di carta (chochin) su un palo basso: x, y = base. Fiamma e alone dalla luce, colore della carta
        dai progressi, campanelli accesi per le campanelle suonate."""
        luce, t = self.luce, self.t
        oscilla = (0.05 * math.sin(t * 2.1) + 0.35 * self.vento * math.sin(t * 9.0)) * (1 + 0.5 * self.vento)
        palo = 60 * sc
        alto = 78 * sc
        cy = y - palo - alto * 0.5
        self._centro = (x, cy)
        # alone
        k = (0.45 + 0.75 * luce) * (1 + 0.08 * math.sin(t * 5.3) * self.vento)
        d = max(8, int(self._alone.get_width() * k))
        alone = pygame.transform.smoothscale(self._alone, (d, d))
        v = int(255 * (0.25 + 0.75 * luce))
        alone.fill((v, v, v), special_flags=pygame.BLEND_RGB_MULT)
        sup.blit(alone, alone.get_rect(center=(x, cy)), special_flags=pygame.BLEND_RGB_ADD)
        # palo e braccio
        legno = (58, 48, 42)
        pygame.draw.line(sup, legno, (x, y), (x, cy - alto * 0.5 - 8 * sc), max(2, int(3 * sc)))
        pygame.draw.rect(sup, legno, (x - 14 * sc, y - 5 * sc, 28 * sc, 5 * sc))
        # corpo di carta: il colore si scalda con i progressi, la luminosita' segue la fiamma
        corpo = pygame.Rect(0, 0, 50 * sc, alto - 16 * sc)
        corpo.center = (x + oscilla * 6 * sc, cy)
        pallido, ambra = (214, 206, 190), (255, 196, 112)
        base = g.mescola(pallido, ambra, self.calore())
        carta = g.mescola((92, 86, 80), base, 0.3 + 0.7 * luce)
        pygame.draw.ellipse(sup, carta, corpo)
        for j in range(1, 5):                                 # costole di bambu'
            yj = corpo.y + corpo.h * j / 5
            mezza = corpo.w / 2 * math.sqrt(max(0.0, 1 - ((yj - corpo.centery) / (corpo.h / 2)) ** 2))
            pygame.draw.aaline(sup, g.mescola(carta, (120, 80, 50), 0.35), (corpo.centerx - mezza, yj),
                               (corpo.centerx + mezza, yj))
        fh = (6 + 22 * luce) * sc
        fx = corpo.centerx + oscilla * 10 * sc
        fy = corpo.centery + 12 * sc
        punta = (fx + oscilla * 8 * sc, fy - fh)
        g.poligono_aa(sup, (255, 190, 80), [(fx - 5.5 * sc, fy), punta, (fx + 5.5 * sc, fy)])
        g.cerchio_aa(sup, (255, 230, 150), (fx, fy - 1 * sc), max(2, int(5 * sc * (0.5 + 0.5 * luce))))
        for yy_ in (corpo.y, corpo.bottom - 4 * sc):          # anelli scuri sopra e sotto
            pygame.draw.rect(sup, (52, 44, 40), (corpo.centerx - 15 * sc, yy_, 30 * sc, 6 * sc), border_radius=2)
        # campanelli: uno per ogni campanella della ripresa
        yb = corpo.bottom + 12 * sc
        for i in range(self.TAPPE):
            bx = corpo.centerx + (i - (self.TAPPE - 1) / 2) * 11 * sc
            pygame.draw.aaline(sup, (90, 76, 64), (bx, corpo.bottom + 2 * sc), (bx, yb - 3 * sc))
            acceso = i < self.tappe
            g.cerchio_aa(sup, (232, 182, 80) if acceso else (96, 88, 80), (bx, yb), max(2, int(3.5 * sc)))

    def livello_tono(self):
        return 0.1 + 0.8 * self.luce


class ScenaRespiro:
    """Respiro guidato: la luna si allarga inspirando e si stringe espirando; sotto, il battito nel tempo con l'onda
    del respiro guida, e per ogni ciclo l'ampiezza dell'oscillazione del battito. Durante l'ascolto la luna sta ferma.
    Quando arriva il premio la luna si circonda di un alone dorato. Il consiglio del momento sta dentro la luna
    (testi["messaggio"]); testi["riga_bpm"], se c'e', traccia nel pannello una riga tratteggiata a quel battito."""

    def __init__(self, area, ritmo, quota_inspira):
        self.area = pygame.Rect(area)
        self.periodo = 60.0 / ritmo
        self.qi = quota_inspira
        self.fondo = None
        # Ritmo che cambia da un respiro all'altro (guida con la fascia): prossimo() da' (periodo,
        # quota d'inspirazione) del ciclo che comincia; piano = [(inizio, periodo, quota)] in secondi dalla guida.
        self.prossimo = None
        self.piano = []

    def avvia_piano(self, prossimo):
        self.prossimo = prossimo
        p, q = prossimo()
        self.piano = [(0.0, p, q)]

    def ridimensiona(self, area):
        self.area = pygame.Rect(area)
        self.fondo = None

    def ciclo(self, t, estendi=True):
        """(inizio, periodo, quota) del ciclo che contiene t; con il piano variabile aggiunge i cicli nuovi.
        estendi=False per chi legge da un altro thread (battito simulato): non tocca il piano."""
        if not self.piano or t < 0:
            return (t - t % self.periodo, self.periodo, self.qi)
        if not estendi:
            for c in reversed(self.piano):
                if t >= c[0]:
                    k = int((t - c[0]) // c[1])
                    return (c[0] + k * c[1], c[1], c[2])
        while t >= self.piano[-1][0] + self.piano[-1][1]:
            fine = self.piano[-1][0] + self.piano[-1][1]
            p, q = self.prossimo()
            self.piano.append((fine, p, q))
        i = bisect.bisect_right([c[0] for c in self.piano], t) - 1
        return self.piano[max(0, i)]

    def fase(self, t, estendi=True):
        """(fase 0-1 nel ciclo, apertura 0-1 della luna, True se si inspira)."""
        inizio, periodo, qi = self.ciclo(t, estendi)
        f = (t - inizio) / periodo
        if f < qi:
            u = f / qi
            return f, 0.5 - 0.5 * math.cos(math.pi * u), True
        u = (f - qi) / (1 - qi)
        return f, 0.5 + 0.5 * math.cos(math.pi * u), False

    def fascia_scritta(self, sup, testo_, dim, centro, grassetto):
        f = g.font(dim, "titolo", grassetto)
        fascia = f.render(testo_, True, (0, 0, 0)).get_rect(center=centro).inflate(44, 14)
        fondo = pygame.Surface(fascia.size, pygame.SRCALPHA)
        pygame.draw.rect(fondo, (24, 30, 52, 235), fondo.get_rect(), border_radius=fascia.h // 2)
        sup.blit(fondo, fascia)
        g.testo(sup, testo_, dim, (250, 246, 236), centro=fascia.center, tipo="titolo", grassetto=grassetto)

    # paesaggio: frazioni dell'altezza dell'area (il pannello del battito copre da 0,70 in giu')
    STAGNO_Y, STAGNO_RY, STAGNO_RX = 0.652, 0.046, 0.30

    def _terra(self, a):
        """Colline lontane, prato e conca dello stagno: la parte ferma del paesaggio, calcolata una volta."""
        if getattr(self, "_terra_cache", None) is not None and self._terra_cache[0] == a.size:
            return self._terra_cache[1:]
        w, h = a.size
        terra = pygame.Surface((w, h), pygame.SRCALPHA)
        def cresta(x):                                  # valle al centro, sotto la luna; colline ai lati
            u = abs(x / w - 0.5) * 2
            return h * (0.585 - 0.085 * u ** 1.6 + 0.010 * math.sin(x / w * 9.0) + 0.005 * math.sin(x / w * 23.0))
        pygame.draw.polygon(terra, (44, 54, 82), [(0, h)] + [(x, cresta(x)) for x in range(0, w + 8, 8)] + [(w, h)])
        def prato(x):
            return h * (0.600 + 0.006 * math.sin(x / w * 13.0 + 1.0))
        pts = [(x, prato(x)) for x in range(0, w + 8, 8)]
        pygame.draw.polygon(terra, (30, 40, 50), [(0, h)] + pts + [(w, h)])
        # forma dello stagno (maschera) e acqua che riflette il cielo
        rx, ry, yc = w * self.STAGNO_RX, h * self.STAGNO_RY, h * self.STAGNO_Y
        stagno = pygame.Rect(0, 0, int(rx * 2), int(ry * 2))
        stagno.center = (w // 2, int(yc))
        maschera = pygame.Surface(stagno.size, pygame.SRCALPHA)
        pygame.draw.ellipse(maschera, (255, 255, 255, 255), maschera.get_rect())
        acqua = g.gradiente(stagno.w, stagno.h, (58, 70, 104), (40, 50, 80)).convert_alpha()
        acqua.blit(maschera, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        terra.blit(acqua, stagno)
        pygame.draw.ellipse(terra, (22, 30, 40), stagno.inflate(4, 3), 2)        # la riva
        # canne ai due capi dello stagno e ciuffi d'erba sul prato: (x, y, altezza, inclinazione)
        rng = random.Random(5)
        self._canne = []
        for lato in (-1, 1):
            bx = w / 2 + lato * rx * 0.86
            for k in range(9):
                x = bx + rng.uniform(-rx * 0.10, rx * 0.10)
                y = yc + rng.uniform(-ry * 0.35, ry * 0.45)
                self._canne.append((x, y, rng.uniform(h * 0.05, h * 0.10), rng.uniform(-0.15, 0.15)))
        for _ in range(26):
            x = rng.uniform(0, w)
            if abs(x - w / 2) < rx * 1.05:
                continue
            y = h * rng.uniform(0.615, 0.70)
            self._canne.append((x, y, rng.uniform(h * 0.015, h * 0.03), rng.uniform(-0.3, 0.3)))
        self._terra_cache = (a.size, terra, stagno, maschera)
        return terra, stagno, maschera

    def disegna_paesaggio(self, sup, t, cx, R, testi):
        """Colline, prato e stagno sotto la luna, canne e lucciole: il biofeedback del battito.
        testi["agitazione"] (0-1): quanto il battito e' sopra il riposo; il vento piega le canne, lo stagno si increspa
        e il riflesso della luna si spezza, poi tutto torna fermo quando il battito si calma. testi["lucciole"]:
        [(x, y, nascita, tipo)] in frazioni dell'area: gialle ("minimo") per un battito piu' basso degli ultimi minuti,
        verdi ("ritorno") per un ritorno giu' dopo una salita; volano piano sopra il prato e si accendono a
        intermittenza. testi["stella"]: tempo del ritorno al battito di riposo (una stella grande in
        alto), o None."""
        a = self.area
        ag = max(0.0, min(1.0, testi.get("agitazione") or 0.0))
        terra, stagno, maschera = self._terra(a)
        sup.blit(terra, a)
        # increspature e riflesso, disegnati a parte e ritagliati sulla forma dello stagno
        acqua = pygame.Surface(stagno.size, pygame.SRCALPHA)
        amp = 0.5 + 4.0 * ag
        for k in range(6):
            yk = 5 + k * (stagno.h - 10) / 5
            pts = []
            for i in range(0, stagno.w + 1, 14):
                ph = i * (0.015 + 0.01 * k) + t * (0.6 + 2.4 * ag) + k
                pts.append((i, yk + amp * math.sin(ph)))
            pygame.draw.aalines(acqua, (86, 102, 138), False, pts)
        for k in range(8):
            yk = 3 + k * (stagno.h - 6) / 7
            larg = R * (0.9 - 0.08 * k)
            dx = ag * 14 * math.sin(t * 3.1 + k * 1.7)
            pygame.draw.line(acqua, (236, 226, 190), (stagno.w / 2 - larg / 2 + dx, yk),
                             (stagno.w / 2 + larg / 2 + dx, yk), 2 if ag > 0.4 else 3)
        acqua.blit(maschera, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
        sup.blit(acqua, (a.x + stagno.x, a.y + stagno.y))
        # canne ed erba: il vento le piega e le fa oscillare
        vento = ag * (0.35 + 0.15 * math.sin(t * 2.3))
        for (x, y, alt, incl) in self._canne:
            osc = (0.04 + 0.25 * ag) * math.sin(t * (1.1 + 2.0 * ag) + x * 0.05)
            ang = incl + vento + osc
            px, py = a.x + x, a.y + y
            mx, my = px + math.sin(ang * 0.4) * alt * 0.5, py - alt * 0.5
            tx, ty = px + math.sin(ang) * alt, py - math.cos(ang) * alt
            pygame.draw.aalines(sup, (20, 28, 36), False, [(px, py), (mx, my), (tx, ty)])
            if alt > a.h * 0.05:                         # la spiga delle canne alte
                pygame.draw.line(sup, (20, 28, 36), (tx, ty), (tx + math.sin(ang) * 6, ty - math.cos(ang) * 6), 3)
        # lucciole: volano piano attorno al punto in cui sono nate e lampeggiano, ognuna col suo ritmo
        for (fx, fy, nasce, tipo) in testi.get("lucciole") or []:
            gialla = tipo == "minimo"
            eta = t - nasce
            ritmo = 3.2 + (fx * 97.0 % 1.0) * 2.4
            fase = eta % ritmo
            lampo = math.sin(math.pi * fase / 0.9) if fase < 0.9 else 0.0
            luce = max(0.10, lampo) * min(1.0, eta / 0.3)
            ph = fx * 31.0 + fy * 17.0
            px = a.x + fx * a.w + 22 * math.sin(eta * 0.33 + ph) + 8 * math.sin(eta * 0.87 + ph * 2)
            py = a.y + fy * a.h + 10 * math.sin(eta * 0.27 + ph * 3) + 4 * math.sin(eta * 1.10 + ph)
            if luce > 0.15:
                alone = pygame.Surface((48, 48), pygame.SRCALPHA)
                pygame.draw.circle(alone, (255, 224, 96, int(175 * luce)) if gialla else (170, 232, 90, int(140 * luce)),
                                   (24, 24), 14)
                sup.blit(g.sfocato(alone, 4), (px - 24, py - 24))
            c = ((int(130 + 125 * luce), int(110 + 130 * luce), int(40 + 100 * luce)) if gialla else
                 (int(110 + 120 * luce), int(130 + 125 * luce), int(50 + 90 * luce)))
            pygame.draw.circle(sup, c, (int(px), int(py)), 2)
        # stelline: una per ogni tratto di battito tenuto al riposo; si accendono piano e scintillano appena
        for (sx_, sy_, nasce) in testi.get("stelle") or []:
            eta = t - nasce
            luce = min(1.0, eta / 2.5) * (0.85 + 0.15 * math.sin(eta * 1.7 + sx_ * 40))
            px, py = a.x + sx_ * a.w, a.y + sy_ * a.h
            alone = pygame.Surface((40, 40), pygame.SRCALPHA)
            pygame.draw.circle(alone, (230, 236, 255, int(110 * luce)), (20, 20), 9)
            sup.blit(g.sfocato(alone, 4), (px - 20, py - 20))
            for ang in (0, 90, 45, 135):
                L = (7 if ang in (0, 90) else 3.5) * luce
                dx_, dy_ = L * math.cos(math.radians(ang)), L * math.sin(math.radians(ang))
                pygame.draw.aaline(sup, (244, 246, 255), (px - dx_, py - dy_), (px + dx_, py + dy_))
            pygame.draw.circle(sup, (250, 250, 255), (int(px), int(py)), 2)
        if testi.get("stella") is not None:
            eta = t - testi["stella"]
            luce = min(1.0, eta / 2.0)
            px, py = a.x + a.w * 0.86, a.y + a.h * 0.12
            alone = pygame.Surface((120, 120), pygame.SRCALPHA)
            pygame.draw.circle(alone, (255, 236, 180, int(120 * luce)), (60, 60), 30)
            sup.blit(g.sfocato(alone, 8), (px - 60, py - 60))
            for ang in range(0, 360, 45):
                L = (16 if ang % 90 == 0 else 8) * luce
                pygame.draw.aaline(sup, (255, 246, 214), (px, py),
                                   (px + L * math.cos(math.radians(ang)), py + L * math.sin(math.radians(ang))))

    def disegna(self, sup, t, battiti, ampiezze, testi, premio=False):
        a = self.area
        if self.fondo is None or self.fondo.get_size() != a.size:
            s = g.carta(a.w, a.h, (226, 228, 232), seme=11).copy()
            v = g.gradiente(a.w, a.h, (40, 52, 80), (92, 100, 124))
            v.set_alpha(200)
            s.blit(v, (0, 0))
            self.fondo = s
        sup.blit(self.fondo, a)
        ascolto = testi.get("ascolto")
        _, ap, inspira = self.fase(t)
        if ascolto or testi.get("luna_ferma"):
            ap = 0.45                                       # ascolto: la luna sta ferma, si respira come viene
        cx, cy = a.x + a.w * 0.5, a.y + a.h * 0.29
        R = a.h * (0.10 + 0.13 * ap)
        self._oro = getattr(self, "_oro", 0.0)
        self._oro += ((1.0 if premio else 0.0) - self._oro) * 0.05
        if self._oro > 0.02:                                # premio: alone dorato attorno alla luna
            ra = int(R * 3.2)
            oro = pygame.Surface((ra * 2, ra * 2), pygame.SRCALPHA)
            pygame.draw.circle(oro, (255, 206, 120, int(120 * self._oro)), (ra, ra), int(R * 2.1))
            sup.blit(g.sfocato(oro, 10), (cx - ra, cy - ra))
        alone = pygame.Surface((int(R * 4), int(R * 4)), pygame.SRCALPHA)
        alone.fill((250, 240, 210, 0))
        pygame.draw.circle(alone, (250, 240, 210, 50), (int(R * 2), int(R * 2)), int(R * 1.5))
        sup.blit(g.sfocato(alone, 6), (cx - R * 2, cy - R * 2))
        g.cerchio_aa(sup, (246, 238, 214), (cx, cy), R)
        g.cerchio_aa(sup, (236, 226, 198), (cx + R * 0.25, cy - R * 0.15), R * 0.18)
        g.cerchio_aa(sup, (238, 228, 202), (cx - R * 0.3, cy + R * 0.25), R * 0.12)
        self.disegna_paesaggio(sup, t, cx, R, testi)
        if testi.get("messaggio") and not ascolto:          # consiglio del momento, dentro la luna
            k = testi.get("messaggio_alfa", 1.0)       # dissolvenza: l'inchiostro sfuma nel colore della luna
            col = tuple(int(c1 * k + c2 * (1 - k)) for c1, c2 in zip(g.INCHIOSTRO, (243, 236, 214)))
            g.testo(sup, testi["messaggio"], 17, col, centro=(cx, cy), larghezza=int(a.h * 0.19),
                    interlinea=1.05)
        # le scritte sotto la luna stanno su una fascia scura e opaca, sulla linea delle colline, sopra lo stagno
        # un testo chiaro senza fondo non si legge
        if ascolto:
            self.fascia_scritta(sup, ascolto, 22, (cx, a.y + a.h * 0.57), False)
        elif not testi.get("luna_ferma"):
            self.fascia_scritta(sup, testi["inspira"] if inspira else testi["espira"], 30, (cx, a.y + a.h * 0.57), True)
        # pannello del battito
        r = pygame.Rect(a.x + 40, a.y + a.h * 0.70, a.w - 80, a.h * 0.25)
        pan = pygame.Surface(r.size, pygame.SRCALPHA)
        pan.fill((250, 246, 236, 215))
        sup.blit(pan, r)
        finestra = 60.0
        # tre zone che non si sovrappongono: a sinistra le barre dell'onda, in alto a destra i numeri, sotto la curva
        sx_bar = 10 * 16 + 24
        zona_bar = pygame.Rect(r.x + 10, r.y + 26, sx_bar - 20, r.h - 34)
        zona_cur = pygame.Rect(r.x + sx_bar, r.y + 30, r.w - sx_bar - 10, r.h - 38)
        if battiti:
            tt = [v[0] for v in battiti]
            t_fine = tt[-1]
            vv = [v for v in battiti if v[0] >= t_fine - finestra and v[2]]
            if len(vv) > 2:
                bpm = [v[1] for v in vv]
                rb = testi.get("riga_bpm")
                lo, hi = min(bpm + ([rb] if rb else [])) - 3, max(bpm + ([rb] if rb else [])) + 3

                def ypos(val):
                    return zona_cur.bottom - zona_cur.h * (val - lo) / (hi - lo)
                if rb:                                      # battito dell'ascolto: il riferimento da scendere
                    yr = ypos(rb)
                    for xk in range(int(zona_cur.x), int(zona_cur.right), 14):
                        pygame.draw.line(sup, (120, 120, 130), (xk, yr), (xk + 7, yr), 2)
                if not ascolto and not testi.get("luna_ferma"):     # onda del respiro guida, tratteggiata
                    prec = None
                    for k in range(120):
                        tk = t_fine - finestra + k * finestra / 119
                        _, apk, _ = self.fase(tk - testi["t0"])
                        pt = (zona_cur.x + zona_cur.w * k / 119, zona_cur.bottom - zona_cur.h * apk)
                        if prec is not None and k % 2:
                            pygame.draw.aaline(sup, (120, 120, 140), prec, pt)
                        prec = pt
                pts = [(zona_cur.x + zona_cur.w * (v[0] - (t_fine - finestra)) / finestra, ypos(v[1])) for v in vv]
                pygame.draw.lines(sup, g.VERMIGLIO, False, pts, 3)
                destra = f"{bpm[-1]:.0f} bpm"
                if testi.get("riferimento"):
                    destra = testi["riferimento"] + "   ·   " + destra
                g.testo(sup, destra, 16, g.INCHIOSTRO, dx=(r.right - 10, r.y + 5))
        else:
            g.testo(sup, testi["senza_battito"], 17, g.INK2, centro=zona_cur.center)
        # onda per ciclo (ultimi 10 respiri), nella sua colonna con l'etichetta sopra
        g.testo(sup, testi["onda"], 15, g.INK2, sx=(r.x + 10, r.y + 5))
        if ampiezze:
            ult = ampiezze[-10:]
            mx = max(12.0, max(x for _, x in ult))
            for k, (_, amp) in enumerate(ult):
                h = zona_bar.h * amp / mx
                x = zona_bar.x + k * 16
                pygame.draw.rect(sup, g.ORO, (x, zona_bar.bottom - h, 10, h), border_radius=3)
            g.testo(sup, f"{ult[-1][1]:.0f}", 15, g.INCHIOSTRO, sx=(zona_bar.x + len(ult) * 16, zona_bar.bottom - 20))
        pygame.draw.line(sup, (210, 204, 192), (r.x + sx_bar - 8, r.y + 26), (r.x + sx_bar - 8, r.bottom - 8), 1)
