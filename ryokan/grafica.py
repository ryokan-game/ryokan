# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Disegno: carta washi, paesaggi a inchiostro per stagione, la palla temari ricamata, la lanterna, la luna,
pulsanti e testi. Tutto generato dal programma, salvo le stampe di Hiroshige e la calligrafia di Ryokan (risorse).

Scelte: nella modalita' zen niente lampi ne' effetti che crescono con il premio,
perche' l'Alfa posteriore cala anche solo guardando qualcosa di luminoso e in movimento; movimenti lenti e
uniformi; il crescendo lo fa il suono. Anche nella Lanterna (concentrazione) la scena e' ferma: cambia solo la
luce, perche' gli occhi in movimento disturbano Fz e FCz.
"""
import math
import random

import numpy as np
import pygame
import pygame.gfxdraw

from .config import RISORSE

# ------------------------------------------------------------------ colori (inchiostro e carta)
CARTA = (241, 234, 219)
CARTA2 = (232, 223, 204)
INCHIOSTRO = (34, 32, 36)
INK2 = (78, 72, 70)
GRIGIO = (104, 96, 88)          # 4,5:1 sul fondo carta (WCAG AA)
VERMIGLIO = (184, 58, 40)       # il timbro rosso delle stampe
ORO = (186, 146, 72)
ORO_TESTO = (122, 84, 24)        # oro scuro per testi e simboli: 5:1 sul fondo carta
INDACO = (44, 62, 96)
BIANCO = (252, 250, 245)
VERDE_OK = (56, 104, 60)

STAGIONI = {
    "primavera": {"cielo": ((246, 232, 230), (236, 224, 214)), "monti": (120, 120, 132), "terra": (196, 204, 170),
                  "accento": (222, 160, 170)},
    "estate": {"cielo": ((226, 238, 232), (232, 232, 214)), "monti": (92, 116, 108), "terra": (168, 190, 140),
               "accento": (96, 140, 96)},
    "autunno": {"cielo": ((246, 228, 200), (238, 214, 186)), "monti": (126, 104, 96), "terra": (196, 168, 120),
                "accento": (190, 76, 44)},
    "inverno": {"cielo": ((226, 230, 236), (238, 238, 236)), "monti": (110, 116, 128), "terra": (236, 236, 234),
                "accento": (150, 160, 180)},
}

_FONT = {}


def font(dim, tipo="testo", grassetto=False):
    """tipo: 'testo' (Source Sans 3) o 'titolo' (Shippori Mincho, anche per il giapponese)."""
    k = (dim, tipo, grassetto)
    if k in _FONT:
        try:
            _FONT[k].size("a")         # dopo pygame.quit() i caratteri non valgono piu'
        except pygame.error:
            _FONT.clear()
    if k not in _FONT:
        if not pygame.font.get_init():
            pygame.font.init()
        nome = {("testo", False): "SourceSans3-Regular.ttf", ("testo", True): "SourceSans3-SemiBold.ttf",
                ("titolo", False): "ShipporiMincho-Regular.ttf", ("titolo", True): "ShipporiMincho-Bold.ttf"}
        try:
            _FONT[k] = pygame.font.Font(str(RISORSE / "fonti" / nome[(tipo, grassetto)]), dim)
        except Exception:
            _FONT[k] = pygame.font.SysFont("segoeui,dejavusans,arial", dim, bold=grassetto)
    return _FONT[k]


def testo_largo(sup, s, dim, colore, sx, tipo="testo", grassetto=False):
    """Scrive una riga e restituisce la sua larghezza (per mettere qualcosa subito dopo)."""
    testo(sup, s, dim, colore, sx=sx, tipo=tipo, grassetto=grassetto)
    return font(dim, tipo, grassetto).size(str(s))[0]


def righe_a_capo(s, f, larghezza):
    out = []
    for par in str(s).split("\n"):
        riga = ""
        for parola in par.split(" "):
            prova = (riga + " " + parola).strip()
            if f.size(prova)[0] > larghezza and riga:
                out.append(riga); riga = parola
            else:
                riga = prova
        out.append(riga)
    return out


def testo(sup, s, dim, colore=INCHIOSTRO, centro=None, sx=None, dx=None, tipo="testo", grassetto=False,
          larghezza=None, interlinea=1.0, alfa=255):
    """Scrive del testo (a capo se c'e' larghezza). Restituisce l'altezza occupata."""
    f = font(dim, tipo, grassetto)
    righe = righe_a_capo(s, f, larghezza) if larghezza else str(s).split("\n")
    h = int(f.get_linesize() * interlinea)
    for i, r in enumerate(righe):
        img = f.render(r, True, colore)
        if alfa < 255:
            img.set_alpha(alfa)
        if centro:
            sup.blit(img, img.get_rect(center=(centro[0], centro[1] + (i - (len(righe) - 1) / 2) * h)))
        elif dx:
            sup.blit(img, img.get_rect(topright=(dx[0], dx[1] + i * h)))
        else:
            sup.blit(img, (sx[0], sx[1] + i * h))
    return h * len(righe)


def mescola(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))


def gradiente(w, h, alto, basso):
    s = pygame.Surface((max(1, int(w)), max(1, int(h))))
    for y in range(s.get_height()):
        pygame.draw.line(s, mescola(alto, basso, y / max(1, s.get_height() - 1)), (0, y), (s.get_width(), y))
    return s


def sfocato(sup, k=6):
    w, h = sup.get_size()
    piccola = pygame.transform.smoothscale(sup, (max(1, w // k), max(1, h // k)))
    return pygame.transform.smoothscale(piccola, (w, h))


def cerchio_aa(sup, colore, centro, raggio):
    x, y, r = int(centro[0]), int(centro[1]), int(raggio)
    if r >= 1:
        pygame.gfxdraw.filled_circle(sup, x, y, r, colore)
        pygame.gfxdraw.aacircle(sup, x, y, r, colore)


def poligono_aa(sup, colore, punti):
    p = [(int(x), int(y)) for x, y in punti]
    if len(p) >= 3:
        pygame.gfxdraw.filled_polygon(sup, p, colore)
        pygame.gfxdraw.aapolygon(sup, p, colore)


def ombra_morbida(w, h, alfa=90, k=5, colore=(60, 50, 40)):
    s = pygame.Surface((int(w) + 40, int(h) + 40), pygame.SRCALPHA)
    s.fill(colore + (0,))
    pygame.draw.ellipse(s, colore + (alfa,), (20, 20, int(w), int(h)))
    return sfocato(s, k)


# ------------------------------------------------------------------ carta washi
_CARTA = {}


def carta(w, h, base=CARTA, seme=1):
    """Carta washi: colore di fondo, leggere variazioni e fibre."""
    k = (w, h, base, seme)
    if k in _CARTA:
        return _CARTA[k]
    rnd = np.random.default_rng(seme)
    piccola = rnd.normal(0, 1, (max(2, h // 24), max(2, w // 24)))
    s = pygame.Surface((w, h))
    s.fill(base)
    rumore = pygame.Surface(piccola.shape[::-1])
    arr = np.clip(128 + piccola * 10, 0, 255).astype(np.uint8)
    pygame.surfarray.blit_array(rumore, np.stack([arr.T] * 3, axis=-1))
    rumore = pygame.transform.smoothscale(rumore, (w, h))
    rumore.set_alpha(28)
    s.blit(rumore, (0, 0))
    fibre = pygame.Surface((w, h), pygame.SRCALPHA)
    r = random.Random(seme)
    for _ in range(int(w * h / 2600)):
        x, y = r.uniform(0, w), r.uniform(0, h)
        a = r.uniform(0, math.pi)
        l = r.uniform(6, 26)
        c = (255, 255, 250, r.randint(30, 70)) if r.random() < 0.6 else (150, 130, 100, r.randint(12, 28))
        pygame.draw.aaline(fibre, c, (x, y), (x + l * math.cos(a), y + l * math.sin(a)))
    s.blit(fibre, (0, 0))
    _CARTA[k] = s
    return s


# ------------------------------------------------------------------ paesaggio a inchiostro
def _crinale(w, base, ampiezza, rnd, n=9, ondine=40):
    xs = np.linspace(-0.05 * w, 1.05 * w, n)
    ys = [base - rnd.uniform(0.3, 1.0) * ampiezza for _ in xs]
    xf = np.linspace(-0.05 * w, 1.05 * w, max(220, int(w / 6)))
    yf = np.interp(xf, xs, ys)
    k = np.ones(15) / 15
    yf = np.convolve(np.pad(yf, 7, mode="edge"), k, mode="valid")
    yf += 3 * np.sin(xf / ondine)
    return list(zip(xf, yf))


def _velatura(sup, colore, punti, h, alfa, sfuma=4):
    """Una velatura d'inchiostro: poligono traslucido con il bordo superiore piu' scuro e sfumato in basso."""
    w = sup.get_width()
    s = pygame.Surface((w, h), pygame.SRCALPHA)
    s.fill(colore + (0,))
    poligono_aa(s, colore + (alfa,), punti + [(w * 1.05, h), (-0.05 * w, h)])
    s = sfocato(s, sfuma)
    # sfumatura verso il basso (la nebbia sotto i monti)
    nebbia = pygame.Surface((w, h), pygame.SRCALPHA)
    ytop = int(min(p[1] for p in punti))
    for y in range(ytop, h):
        a = int(255 * min(1, max(0, (y - ytop) / max(1, (h - ytop) * 0.9))) ** 1.3)
        pygame.draw.line(nebbia, (255, 255, 255, a), (0, y), (w, y))
    s.blit(nebbia, (0, 0), special_flags=pygame.BLEND_RGBA_SUB)
    sup.blit(s, (0, 0))


def capanna(sup, x, y, scala, colore=INCHIOSTRO, neve=False):
    """La capanna Gogo-an: tetto di paglia spiovente, due pali, una porta scura."""
    s = scala
    l = pygame.Surface((int(200 * s), int(150 * s)), pygame.SRCALPHA)
    l.fill(colore + (0,))
    c = colore + (210,)
    # tetto
    poligono_aa(l, (88, 76, 60, 230), [(10 * s, 70 * s), (100 * s, 10 * s), (190 * s, 70 * s), (170 * s, 78 * s),
                                      (30 * s, 78 * s)])
    for k in range(9):
        xx = 30 * s + k * 18 * s
        pygame.draw.aaline(l, (60, 50, 40, 160), (xx, 76 * s), (100 * s + (xx - 100 * s) * 0.2, 16 * s))
    if neve:
        poligono_aa(l, (250, 250, 252, 240), [(14 * s, 66 * s), (100 * s, 8 * s), (186 * s, 66 * s), (150 * s, 60 * s),
                                              (100 * s, 26 * s), (50 * s, 60 * s)])
    # pareti
    pygame.draw.rect(l, (214, 200, 176, 230), (40 * s, 78 * s, 120 * s, 60 * s))
    pygame.draw.rect(l, (60, 52, 46, 235), (90 * s, 92 * s, 28 * s, 46 * s))
    for xx in (40, 160):
        pygame.draw.line(l, c, (xx * s, 78 * s), (xx * s, 140 * s), max(2, int(4 * s)))
    pygame.draw.line(l, c, (36 * s, 140 * s), (166 * s, 140 * s), max(2, int(3 * s)))
    sup.blit(l, (x - 100 * s, y - 140 * s))


def _ramo_inchiostro(l, rnd, x, y, ang, lung, sp, liv, k, punte, segmenti):
    """Un ramo a pennello: qualche tratto spezzato, come i rami del susino, che si assottiglia; a ogni nodo nascono
    rami piu' sottili, rivolti verso l'alto. Coordinate gia' moltiplicate per k (si disegna in grande e poi si
    rimpicciolisce, per avere bordi morbidi)."""
    passi = 3 if liv > 1 else 2
    for p in range(passi):
        ang += rnd.uniform(-0.32, 0.32)
        ang = min(-0.25, max(-math.pi + 0.25, ang))          # mai verso il basso
        l_ = lung / passi
        x2, y2 = x + l_ * math.cos(ang), y + l_ * math.sin(ang)
        sp2 = sp * 0.88
        nx, ny = -math.sin(ang), math.cos(ang)
        pygame.draw.polygon(l, INCHIOSTRO + (255,),
                    [(x + nx * sp / 2, y + ny * sp / 2), (x2 + nx * sp2 / 2, y2 + ny * sp2 / 2),
                     (x2 - nx * sp2 / 2, y2 - ny * sp2 / 2), (x - nx * sp / 2, y - ny * sp / 2)])
        pygame.draw.circle(l, INCHIOSTRO + (255,), (x2, y2), max(1, sp2 / 2))
        segmenti.append((x, y, x2, y2, sp))
        x, y, sp = x2, y2, sp2
    if liv <= 0 or sp < 0.9 * k:
        punte.append((x, y, ang))
        return
    figli = rnd.choice((2, 3, 3))
    for f in range(figli):
        da = (f - (figli - 1) / 2) * rnd.uniform(0.55, 0.85) + rnd.uniform(-0.25, 0.25)
        _ramo_inchiostro(l, rnd, x, y, ang + da, lung * rnd.uniform(0.6, 0.76), sp * rnd.uniform(0.55, 0.72), liv - 1,
                         k, punte, segmenti)


def albero(sup, x, y, scala, stagione, rnd):
    """Un albero a inchiostro (un susino, come nelle pitture a pennello): tronco piegato, rami che si dividono e si
    assottigliano. In inverno la neve si posa sul lato alto dei rami, in primavera fiori rosa, in autunno foglie
    rosse, d'estate chiome verdi a macchie. Si disegna al doppio e si rimpicciolisce, per avere bordi morbidi.
    Restituisce l'immagine dell'albero e il punto del piede nell'immagine."""
    k = 2
    s = scala
    W, H = int(460 * s * k), int(420 * s * k)
    l = pygame.Surface((W, H), pygame.SRCALPHA)
    l.fill(INCHIOSTRO + (0,))
    bx, by = W * 0.42, H - 4
    punte, segmenti = [], []
    _ramo_inchiostro(l, rnd, bx, by, -math.pi / 2 + 0.22, 150 * s * k, 24 * s * k, 5, k * s, punte, segmenti)
    for x1, y1, x2, y2, sp in segmenti:   # pennello secco: un filo appena piu' chiaro lungo i tratti grossi
        if sp > 8 * k * s:
            nx, ny = -(y2 - y1), (x2 - x1)
            n = math.hypot(nx, ny) or 1
            o = 0.18 * sp / n
            pygame.draw.line(l, (64, 60, 62, 255), (x1 + nx * o, y1 + ny * o), (x2 + nx * o, y2 + ny * o), max(1, int(k)))
    if stagione == "inverno":           # neve sul lato alto dei rami quasi orizzontali, e qualche fiocco sui nodi
        for x1, y1, x2, y2, sp in segmenti:
            a = math.atan2(y2 - y1, x2 - x1)
            piano = abs(math.cos(a))
            if piano < 0.3 or sp < 3 * k * scala:
                continue
            sn = sp * (0.4 + 0.6 * piano)
            dy = -sp * 0.2
            pygame.draw.polygon(l, (252, 252, 254, 245), [(x1, y1 + dy), (x2, y2 + dy), (x2, y2 + dy - sn * 0.7),
                                                  (x1, y1 + dy - sn)])
    elif stagione in ("primavera", "autunno"):
        col = (236, 170, 184) if stagione == "primavera" else (198, 82, 46)
        for px, py, _a in punte:
            for _ in range(rnd.randint(2, 4)):
                cx, cy = px + rnd.uniform(-14, 14) * s * k, py + rnd.uniform(-12, 10) * s * k
                r = rnd.uniform(3.5, 6.5) * s * k
                cerchio_aa(l, col + (rnd.randint(170, 235),), (cx, cy), r)
                if stagione == "primavera":
                    cerchio_aa(l, (150, 60, 70, 220), (cx, cy), max(1, r * 0.25))
    else:                               # estate: chiome a macchie
        for px, py, _a in punte:
            for _ in range(3):
                cerchio_aa(l, (84, 120, 84, rnd.randint(90, 150)), (px + rnd.uniform(-16, 16) * s * k,
                                                                    py + rnd.uniform(-14, 8) * s * k),
                           rnd.uniform(12, 22) * s * k)
    l = pygame.transform.smoothscale(l, (W // k, H // k))
    sup.blit(l, (x - bx / k, y - by / k))
    return l, (bx / k, by / k)


def strato_albero(w, h, stagione, seme=3):
    """L'albero del paesaggio su uno strato a parte, per farlo ondeggiare: (immagine, punto di rotazione nell'immagine,
    punto di rotazione sullo schermo). L'immagine ha la base dell'albero al centro, cosi' ruota attorno al piede."""
    rnd = random.Random(seme * 7 + 1)
    s = h / 700
    vuoto = pygame.Surface((2, 2), pygame.SRCALPHA)
    img, (px, py) = albero(vuoto, 0, 0, s, stagione, rnd)
    lw, lh = img.get_size()
    lato_w, lato_h = int(max(px, lw - px) * 2) + 4, int(max(py, lh - py) * 2) + 4
    c = pygame.Surface((lato_w, lato_h), pygame.SRCALPHA)
    c.blit(img, (lato_w / 2 - px, lato_h / 2 - py))
    return c, (w * 0.12, h * 0.66 + h * 0.12)


class Fiocchi:
    """Neve che cade (petali in primavera, foglie in autunno, semi leggeri d'estate). agitazione 0-1: con 0 cadono
    pochi fiocchi, lenti; con 1 molti di piu' e un po' piu' rapidi, spinti di lato dal vento. Movimenti sempre lenti
    e regolari, perche' le cose che si muovono nel campo visivo abbassano l'Alfa della nuca."""

    N = 180

    def __init__(self, w, h, stagione, seme=11):
        self.w, self.h, self.sc = w, h, h / 700
        rnd = random.Random(seme)
        self.p = [[rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(0.35, 1.0), rnd.uniform(0, 6.28)]
                  for _ in range(self.N)]
        self.p.sort(key=lambda q: q[2])            # i fiocchi lontani prima, quelli vicini sopra
        self.ordine = list(range(self.N))
        rnd.shuffle(self.ordine)                   # quali fiocchi si accendono per primi, sparsi su tutto lo schermo
        self.rango = {i: r for r, i in enumerate(self.ordine)}
        col, forma = {"inverno": ((252, 252, 255), "tondo"), "primavera": ((240, 180, 192), "ovale"),
                      "autunno": ((196, 96, 52), "ovale"), "estate": ((248, 244, 226), "tondo")}[stagione]
        self.sprite = []
        for r in (1.4, 2.2, 3.2):
            r *= max(0.8, self.sc)
            d = int(r * 4) + 2
            sp = pygame.Surface((d, d), pygame.SRCALPHA)
            sp.fill(col + (0,))
            if forma == "tondo":
                pygame.draw.circle(sp, col + (255,), (d // 2, d // 2), max(1, int(r)))
            else:
                pygame.draw.ellipse(sp, col + (255,), (d / 2 - r * 1.3, d / 2 - r * 0.6, r * 2.6, r * 1.2))
            self.sprite.append(sfocato(sp, 2) if r > 2 else sp)
        self.dens = self.vento = 0.3
        self.t = 0.0

    def passo(self, dt, agitazione):
        a = max(0.0, min(1.0, agitazione))
        self.dens += (0.08 + 0.92 * a - self.dens) * min(1.0, dt / 3.0)
        self.vento += (a - self.vento) * min(1.0, dt / 3.0)
        self.t += dt
        sc, w, h = self.sc, self.w, self.h
        for q in self.p:
            x, y, z, f = q
            q[1] = y + (10 + 26 * z) * sc * (0.7 + 0.6 * self.vento) * dt
            q[0] = x + (math.sin(self.t * 0.6 + f) * 7 * z + self.vento * 34 * z) * sc * dt
            if q[1] > h + 6:
                q[1] -= h + 12
            if q[0] > w + 6:
                q[0] -= w + 12

    def disegna(self, sup, ox, oy):
        quanti = self.dens * self.N
        for i, (x, y, z, f) in enumerate(self.p):
            r = self.rango[i]
            if r >= quanti + 1:
                continue
            a = min(1.0, quanti + 1 - r) * (90 + 140 * z)
            sp = self.sprite[0 if z < 0.55 else (1 if z < 0.8 else 2)]
            sp.set_alpha(int(a))
            sup.blit(sp, (ox + x, oy + y))


def paesaggio(w, h, stagione, seme=3, capanna_x=0.78, onde=1.0, con_albero=True):
    """Sfondo fermo della scena: carta, cielo tenue, tre catene di monti a velature, prato, capanna, alberi.
    onde: quante volte e' piu' largo di uno schermo (piu' cime e piu' ciuffi d'erba, stessa densita')."""
    st = STAGIONI[stagione]
    rnd = random.Random(seme)
    s = carta(w, h, seme=seme).copy()
    cielo = gradiente(w, h * 0.7, *st["cielo"])
    cielo.set_alpha(150)
    s.blit(cielo, (0, 0))
    orizzonte = h * 0.66
    for k, (amp, alfa) in enumerate(((h * 0.30, 70), (h * 0.22, 105), (h * 0.12, 150))):
        col = mescola(st["monti"], INCHIOSTRO, k * 0.25)
        _velatura(s, col, _crinale(w, orizzonte - (2 - k) * h * 0.05, amp, rnd, n=int((7 + 2 * k) * onde)), int(orizzonte + h * 0.12),
                  alfa)
    terra = gradiente(w, h - orizzonte, st["terra"], mescola(st["terra"], CARTA2, 0.5))
    terra.set_alpha(200)
    s.blit(terra, (0, orizzonte))
    if stagione == "inverno":                           # cumuli di neve morbidi, con l'ombra azzurrina sotto
        cumuli = pygame.Surface((w, h), pygame.SRCALPHA)
        cumuli.fill((255, 255, 255, 0))
        for _ in range(int(9 * onde)):
            y = rnd.uniform(orizzonte + h * 0.05, h * 0.97)
            prof = (y - orizzonte) / (h - orizzonte)                      # piu' larghi e piu' alti in primo piano
            lw, lh = (0.25 + 0.35 * prof) * w / max(1.0, onde ** 0.5), (0.01 + 0.035 * prof) * h
            x = rnd.uniform(-0.1 * w, w * onde - lw * 0.5)
            pygame.draw.ellipse(cumuli, (168, 178, 198, 34), (x + lw * 0.04, y + lh * 0.45, lw, lh))
            pygame.draw.ellipse(cumuli, (255, 255, 255, 95), (x, y, lw, lh))
        s.blit(sfocato(cumuli, 10), (0, 0))
    else:
        for _ in range(int(70 * onde)):                 # ciuffi d'erba, fermi: fili curvi, piu' alti in primo piano
            x, y = rnd.uniform(0, w), rnd.uniform(orizzonte + 10, h - 6)
            prof = 0.6 + 0.8 * (y - orizzonte) / (h - orizzonte)
            col = mescola(st["terra"], INCHIOSTRO, rnd.uniform(0.35, 0.55))
            for _f in range(rnd.randint(3, 5)):
                alto, piega = rnd.uniform(6, 15) * prof, rnd.uniform(-5, 7) * prof
                punti = [(x + piega * (q / 3) ** 2 + _f * 1.5, y - alto * q / 3) for q in range(4)]
                pygame.draw.aalines(s, col, False, punti)
    if con_albero:
        albero(s, w * 0.12, orizzonte + h * 0.12, h / 700, stagione, random.Random(seme * 7 + 1))
    capanna(s, w * capanna_x, orizzonte + h * 0.08, h / 620, neve=stagione == "inverno")
    return s


# ------------------------------------------------------------------ la palla temari
# Colori tradizionali giapponesi, smorzati per stare sulla carta: (nome, fondo, filo 1, filo 2).
# Le prime 8 sono le tavolozze di sempre, nello stesso ordine: le palle gia' finite non cambiano.
_COLORI_TEMARI = [
    ("rosso", (178, 44, 46), (246, 236, 214), (214, 170, 72)),
    ("indaco", (36, 56, 104), (240, 226, 200), (196, 92, 82)),
    ("avorio", (236, 226, 204), (176, 48, 52), (40, 70, 120)),
    ("verde pino", (44, 90, 74), (240, 230, 206), (220, 150, 70)),
    ("viola", (96, 52, 98), (244, 222, 196), (120, 170, 186)),
    ("ocra", (206, 150, 60), (60, 40, 40), (250, 244, 232)),
    ("nero", (30, 30, 34), (220, 180, 90), (200, 70, 60)),
    ("azzurro", (176, 196, 214), (60, 70, 120), (230, 120, 110)),
    ("rosa", (222, 158, 156), (44, 62, 96), (248, 238, 222)),             # toki-iro
    ("verde acqua", (64, 136, 146), (244, 234, 214), (176, 52, 40)),      # asagi-iro
    ("porpora", (136, 46, 68), (214, 170, 72), (244, 232, 212)),          # suou
    ("glicine", (150, 138, 184), (66, 44, 88), (248, 240, 226)),          # fuji-iro
    ("cachi", (194, 98, 52), (38, 54, 88), (246, 234, 210)),              # kaki-iro
    ("verde oliva", (110, 108, 56), (242, 232, 206), (224, 150, 146)),    # uguisu-iro
    ("rosa cenere", (222, 198, 188), (172, 52, 46), (44, 40, 46)),        # haizakura
    ("marrone", (100, 64, 46), (216, 176, 86), (156, 184, 126)),          # cha-iro
]
TAVOLOZZE = [c[1:] for c in _COLORI_TEMARI]  # (fondo, filo 1, filo 2)
MOTIVI_TEMARI = ("kiku", "stella", "fasce", "spirale", "squame", "kiku doppio")
# spostamento del motivo per ogni colore: palle vicine cambiano sia colore sia motivo, e in 96 palle nessuna coppia
# (colore, motivo) si ripete; poi i due fili si scambiano e si hanno altre 96 palle
_SPOSTA = (0, 0, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4)
_DISEGNI = {}


def disegno_temari(indice):
    """Il disegno della palla numero `indice` (0, 1, 2...): (fondo, filo 1, filo 2, motivo). Sempre lo stesso per lo
    stesso numero; 192 palle diverse prima di ripetersi. Le palle 0 e 1 sono quelle di prima (kiku rosso e blu)."""
    indice = max(0, int(indice))
    if indice not in _DISEGNI:
        nc, nm = len(_COLORI_TEMARI), len(MOTIVI_TEMARI)
        k = indice % (2 * nc * nm)
        colore = k % nc
        motivo = MOTIVI_TEMARI[(k // nc + _SPOSTA[colore]) % nm]
        _nome, fondo, f1, f2 = _COLORI_TEMARI[colore]
        if k >= nc * nm:
            f1, f2 = f2, f1
        _DISEGNI[indice] = (fondo, f1, f2, motivo)
    return _DISEGNI[indice]


def nome_temari(indice):
    """Breve descrizione italiana della palla, per esempio «kiku su rosso»."""
    k = max(0, int(indice)) % (2 * len(_COLORI_TEMARI) * len(MOTIVI_TEMARI))
    return "%s su %s" % (disegno_temari(indice)[3], _COLORI_TEMARI[k % len(_COLORI_TEMARI)][0])


class Temari:
    """Palla ricamata: il ricamo si completa con i punti guadagnati giocando. Il disegno (colori e motivo: kiku,
    stella, fasce, spirale, squame, kiku doppio) dipende dal numero della palla. self.tav contiene tutto il disegno:
    copiarlo su un'altra palla ne copia anche il motivo."""

    def __init__(self, raggio, tavolozza=0, punti=0, tot=48):
        self.r = int(raggio)
        self.tav = disegno_temari(tavolozza)
        self.punti, self.tot = punti, tot
        self._cache = None

    def imposta(self, punti):
        if punti != self.punti:
            self.punti = punti
            self._cache = None

    def immagine(self):
        if self._cache is not None:
            return self._cache
        r = self.r
        d = 2 * r + 4
        s = pygame.Surface((d, d), pygame.SRCALPHA)
        s.fill((0, 0, 0, 0))
        fondo, f1, f2 = self.tav[:3]
        motivo = self.tav[3] if len(self.tav) > 3 else "kiku"
        c = (r + 2, r + 2)
        # sfera ombreggiata pixel per pixel (luce in alto a sinistra), bordo sfumato
        yy, xx = np.mgrid[0:d, 0:d].astype(float)
        nx, ny = (xx - c[0]) / r, (yy - c[1]) / r
        q = nx ** 2 + ny ** 2
        nz = np.sqrt(np.clip(1 - q, 0, 1))
        luce = np.array([-0.45, -0.55, 0.70]) / np.linalg.norm([-0.45, -0.55, 0.70])
        # ombreggiatura morbida e poco contrastata, come le sfumature (bokashi) delle stampe, non una sfera lucida
        ombra = 0.45 + 0.55 * np.clip(nx * luce[0] + ny * luce[1] + nz * luce[2], 0, 1) ** 0.6
        chiaro, scuro = np.array(mescola(fondo, BIANCO, 0.10), float), np.array(mescola(fondo, INCHIOSTRO, 0.30), float)
        rgb = scuro[None, None] + (chiaro - scuro)[None, None] * ombra[..., None]
        alfa = np.clip((1 - np.sqrt(q)) * r, 0, 1) * 255
        px = pygame.surfarray.pixels3d(s)
        px[...] = np.transpose(rgb, (1, 0, 2)).astype(np.uint8)
        del px
        pa = pygame.surfarray.pixels_alpha(s)
        pa[...] = alfa.T.astype(np.uint8)
        del pa
        # fili di base: i meridiani e l'"obi" (la fascia all'equatore), morbidi. Fasce e squame coprono l'equatore
        # con il loro ricamo e non hanno l'obi.
        fili = pygame.Surface((d, d), pygame.SRCALPHA)
        for a in range(8):
            ang = a * math.pi / 8 + math.pi / 16
            pts = [(c[0] + r * 0.97 * math.cos(ang) * math.cos(u), c[1] + r * 0.97 * math.sin(u))
                   for u in np.linspace(-math.pi / 2, math.pi / 2, 40)]
            pygame.draw.lines(fili, (*f1, 70), False, pts, max(1, r // 40))
        if motivo not in ("fasce", "squame"):
            for dy in (-0.05, 0.0, 0.05):
                pygame.draw.lines(fili, (*f2, 150), False, [(c[0] + r * 0.985 * math.cos(u), c[1] + r * (0.10 * math.sin(u) + dy))
                                                            for u in np.linspace(0, math.pi, 50)], max(1, r // 30))
        s.blit(fili, (0, 0))
        n = min(self.punti, self.tot)
        if motivo == "kiku":
            self._kiku(s, c, r, n, f1, f2)
        elif n > 0:
            # gli altri motivi si disegnano al doppio della misura e poi si riducono: bordi morbidi senza scalini
            k = 2
            m = pygame.Surface((d * k, d * k), pygame.SRCALPHA)
            m.fill((0, 0, 0, 0))
            quota = n / max(1, self.tot)
            getattr(self, "_" + motivo.replace(" ", "_"))(m, (c[0] * k, c[1] * k), r * k, quota, fondo, f1, f2)
            m = pygame.transform.smoothscale(m, (d, d))
            # la stessa sfumatura morbida della palla, piu' leggera, perche' il ricamo segua la sfera
            mp = pygame.surfarray.pixels3d(m)
            mp[...] = (mp * (0.70 + 0.30 * ombra.T)[..., None]).astype(np.uint8)
            del mp
            # il ricamo resta dentro la sfera: si moltiplica per la trasparenza del bordo
            ma = pygame.surfarray.pixels_alpha(m)
            ma[...] = (ma.astype(np.uint16) * alfa.T.astype(np.uint16) // 255).astype(np.uint8)
            del ma
            s.blit(m, (0, 0))
        # niente riflesso lucido: la palla resta piatta come le figure della stampa
        self._cache = s
        return s

    # -------------------------------------------------------------- i motivi del ricamo
    @staticmethod
    def _kiku(s, c, r, n, f1, f2):
        """Petali del crisantemo, uno per punto guadagnato (4 giri da 12 petali)."""
        for i in range(n):
            giro, j = divmod(i, 12)
            ang = j * 2 * math.pi / 12 + giro * math.pi / 12
            r0, r1 = r * (0.12 + giro * 0.05), r * (0.55 + giro * 0.1)
            col = f1 if giro % 2 == 0 else f2
            w = 0.16 - giro * 0.02
            punta = (c[0] + r1 * math.cos(ang), c[1] + r1 * math.sin(ang))
            sx_ = (c[0] + (r0 + r1) / 2 * math.cos(ang - w), c[1] + (r0 + r1) / 2 * math.sin(ang - w))
            dx_ = (c[0] + (r0 + r1) / 2 * math.cos(ang + w), c[1] + (r0 + r1) / 2 * math.sin(ang + w))
            base = (c[0] + r0 * math.cos(ang), c[1] + r0 * math.sin(ang))
            poligono_aa(s, col, [base, sx_, punta, dx_])
            pygame.draw.aaline(s, mescola(col, INCHIOSTRO, 0.4), base, punta)
        if n:
            cerchio_aa(s, f2, c, max(2, int(r * 0.1)))

    @staticmethod
    def _polo(c, r, teta, fi):
        """Punto della sfera vista dal polo: teta distanza angolare dal centro, fi angolo attorno."""
        return (c[0] + r * math.sin(teta) * math.cos(fi), c[1] + r * math.sin(teta) * math.sin(fi))

    @staticmethod
    def _equatore(c, r, lat, u, incl=0.10):
        """Punto della sfera vista di fianco, appena dall'alto (come l'obi): lat latitudine, u da 0 a pi da destra
        a sinistra sul davanti."""
        return (c[0] + r * math.cos(lat) * math.cos(u),
                c[1] - r * math.sin(lat) * math.cos(incl) + r * math.cos(lat) * math.sin(u) * incl)

    @staticmethod
    def _filo_scuro(col):
        return mescola(col, INCHIOSTRO, 0.35)

    def _stella(self, s, c, r, quota, fondo, f1, f2):
        """Stella a 8 punte dal polo, fatta di tre fasce concentriche di fili, come le stelle (hoshi) dei temari:
        16 lati per fascia, dall'esterno all'interno."""
        punte, fasce = 8, 3
        tot = 2 * punte * fasce
        n = int(math.ceil(quota * tot - 1e-9))
        cols = (f1, f2, mescola(f1, fondo, 0.35))

        def vertice(v, scala):
            teta = (1.12 if v % 2 == 0 else 0.50) * scala
            return self._polo(c, r, teta, v * math.pi / punte - math.pi / 2)

        for i in range(n):
            fascia, lato = divmod(i, 2 * punte)
            s0, s1 = 1 - fascia * 0.24, 1 - (fascia + 1) * 0.24 + 0.02
            col = cols[fascia]
            quad = [vertice(lato, s0), vertice(lato + 1, s0), vertice(lato + 1, s1), vertice(lato, s1)]
            poligono_aa(s, col, quad)
            pygame.draw.aaline(s, self._filo_scuro(col), quad[0], quad[1])
        if n >= tot:
            cerchio_aa(s, f2, c, max(2, int(r * 0.09)))
            cerchio_aa(s, f1, c, max(1, int(r * 0.04)))

    def _fasce(self, s, c, r, quota, fondo, f1, f2, incl=0.10):
        """Fasce orizzontali di fili (obi larghi): 48 giri di filo dall'equatore verso i poli, uno sopra e uno sotto,
        a gruppi di 6 per colore con una riga di fondo fra un gruppo e l'altro. Si colora pixel per pixel secondo
        la latitudine, con la stessa inclinazione dell'obi."""
        tot = 48
        n = int(math.ceil(quota * tot - 1e-9))
        cols = np.array((f2, f1, mescola(f2, fondo, 0.45), f1), np.uint8)
        h, gruppo, stacco = 0.036, 6, 0.07
        d = s.get_width()
        yy, xx = np.mgrid[0:d, 0:d].astype(float)
        X, Y = (xx - c[0]) / r, (yy - c[1]) / r
        Z = np.sqrt(np.clip(1 - X ** 2 - Y ** 2, 0, 1))
        lat = np.arcsin(np.clip(-Y * math.cos(incl) + Z * math.sin(incl), -1, 1))
        a = np.abs(lat) - 0.02
        g = np.floor(a / (gruppo * h + stacco))                         # gruppo di fili
        resto = a - g * (gruppo * h + stacco)
        j = g * gruppo + np.floor(resto / h)                            # numero del filo nel suo lato
        filo = (a >= 0) & (resto < gruppo * h) & (X ** 2 + Y ** 2 < 1)
        ordine = 2 * j + (lat < 0)                                      # sopra e sotto alternati
        dentro = filo & (ordine < n)
        rgb = cols[(g.astype(int) % len(cols)).clip(0)]
        # un filo scuro sottile al bordo di ogni gruppo, come il filo che chiude la fascia
        bordo = (resto < 0.006) | ((resto > gruppo * h - 0.006) & (resto < gruppo * h))
        rgb = np.where(bordo[..., None], (rgb * 0.65).astype(np.uint8), rgb)
        px = pygame.surfarray.pixels3d(s)
        px[...] = np.transpose(rgb, (1, 0, 2))
        del px
        pa = pygame.surfarray.pixels_alpha(s)
        pa[...] = (dentro * 255).T.astype(np.uint8)
        del pa

    def _spirale(self, s, c, r, quota, fondo, f1, f2):
        """Sei bracci a spirale dal polo (uzumaki), che crescono insieme verso il bordo."""
        bracci, tratti = 6, 8
        tot = bracci * tratti
        n = int(math.ceil(quota * tot - 1e-9))

        def punto(b, t, lato):
            teta = 0.10 + 1.10 * t
            fi = b * 2 * math.pi / bracci + 2.2 * t
            larg = (0.06 + 0.16 * t) * (1 if lato else -1) / max(0.3, math.sin(teta) * 2)
            return self._polo(c, r, teta, fi + larg)

        for i in range(n):
            tratto, b = divmod(i, bracci)
            col = f1 if b % 2 == 0 else f2
            ts = np.linspace(tratto / tratti, (tratto + 1) / tratti + 0.01, 6)
            pts = [punto(b, t, 0) for t in ts] + [punto(b, t, 1) for t in ts[::-1]]
            poligono_aa(s, col, pts)
        if n:
            cerchio_aa(s, f2, c, max(2, int(r * 0.10)))
            cerchio_aa(s, f1, c, max(1, int(r * 0.05)))

    def _squame(self, s, c, r, quota, fondo, f1, f2):
        """Squame (uroko): due file di triangoli a incastro sopra e sotto l'equatore, che insieme fanno una fascia di
        rombi (hishi); crescono dal centro verso i lati e a palla finita due fili ne chiudono i bordi."""
        colonne = 12
        tot = 4 * colonne
        n = int(math.ceil(quota * tot - 1e-9))
        basso, alto = 0.0, 0.46
        ordine = sorted(range(colonne), key=lambda k: abs(k + 0.5 - colonne / 2))
        for i in range(n):
            k, quale = ordine[i // 4], i % 4
            fascia, su = divmod(quale, 2)
            segno = 1 if fascia == 0 else -1
            lo, hi = segno * basso, segno * alto
            u0, u1 = k * math.pi / colonne, (k + 1) * math.pi / colonne
            if su:      # triangolo con la base sul bordo interno e la punta verso il polo
                col = f1
                tri = [self._equatore(c, r, lo, u) for u in np.linspace(u0, u1, 4)]
                tri.append(self._equatore(c, r, hi, (u0 + u1) / 2))
            else:       # triangolo rovesciato fra due punte, mezza colonna piu' in la'
                col = f2
                mezzo = (u1 - u0) / 2
                tri = [self._equatore(c, r, hi, u) for u in np.clip(np.linspace(u0 - mezzo, u0 + mezzo, 4), 0, math.pi)]
                tri.append(self._equatore(c, r, lo, u0))
            poligono_aa(s, col, tri)
        if n >= tot:
            us = np.linspace(0, math.pi, 64)
            for lat in (alto, -alto):
                pygame.draw.lines(s, self._filo_scuro(f2), False, [self._equatore(c, r * 0.995, lat, u) for u in us],
                                  max(2, int(r * 0.02)))
            pygame.draw.aalines(s, self._filo_scuro(f1), False, [self._equatore(c, r, 0, u) for u in us])

    def _kiku_doppio(self, s, c, r, quota, fondo, f1, f2):
        """Crisantemo doppio: tre giri da 16 petali con i due colori alternati, visto sulla sfera."""
        per_giro, giri = 16, 3
        tot = per_giro * giri
        n = int(math.ceil(quota * tot - 1e-9))
        for i in range(n):
            giro, j = divmod(i, per_giro)
            fi = j * 2 * math.pi / per_giro + giro * math.pi / per_giro
            t0, t1 = 0.12 + giro * 0.06, 1.15 - giro * 0.22
            w = 0.13 - giro * 0.015
            col = (f1, f2)[(j + giro) % 2]
            tm = (t0 + t1) / 2
            petalo = [self._polo(c, r, t0, fi), self._polo(c, r, tm, fi - w), self._polo(c, r, t1, fi),
                      self._polo(c, r, tm, fi + w)]
            poligono_aa(s, col, petalo)
            pygame.draw.aaline(s, self._filo_scuro(col), petalo[0], petalo[2])
        if n:
            cerchio_aa(s, f1, c, max(2, int(r * 0.11)))
            cerchio_aa(s, f2, c, max(1, int(r * 0.06)))


# ------------------------------------------------------------------ icona della Lanterna
def lanterna_icona(sup, cx, cy, s):
    """Piccola lanterna di carta accesa, per la scelta del gioco."""
    alone = pygame.Surface((int(160 * s), int(160 * s)), pygame.SRCALPHA)
    pygame.draw.circle(alone, (255, 214, 140, 70), (int(80 * s), int(80 * s)), int(70 * s))
    sup.blit(sfocato(alone, 6), (cx - 80 * s, cy - 80 * s))
    corpo = pygame.Rect(0, 0, 56 * s, 70 * s)
    corpo.center = (cx, cy)
    pygame.draw.ellipse(sup, (255, 214, 150), corpo)
    for j in range(1, 5):
        yj = corpo.y + corpo.h * j / 5
        mezza = corpo.w / 2 * math.sqrt(max(0.0, 1 - ((yj - corpo.centery) / (corpo.h / 2)) ** 2))
        pygame.draw.aaline(sup, (206, 150, 90), (corpo.centerx - mezza, yj), (corpo.centerx + mezza, yj))
    poligono_aa(sup, (255, 170, 60), [(cx - 6 * s, cy + 14 * s), (cx, cy - 12 * s), (cx + 6 * s, cy + 14 * s)])
    for yy in (corpo.y - 3 * s, corpo.bottom - 4 * s):
        pygame.draw.rect(sup, (52, 44, 40), (cx - 17 * s, yy, 34 * s, 7 * s), border_radius=2)


# ------------------------------------------------------------------ pulsanti e riquadri
class Pulsante:
    """Pulsante. Tre ruoli con aspetto diverso: azione principale (primario, inchiostro pieno, una per schermata),
    azione secondaria (carta chiara con filo sottile) e voce di una scelta (scelto=True/False: la voce scelta ha
    la carta scura, il filo d'inchiostro e il segno vermiglio sotto; le altre restano leggere)."""
    RAGGIO = 3
    suono = None                      # funzione chiamata al clic (la imposta l'applicazione)

    def __init__(self, rett, etichetta, azione, primario=False, piccolo=False, attivo=True, scelto=None):
        self.r = pygame.Rect(rett)
        self.etichetta, self.azione = etichetta, azione
        self.primario, self.piccolo, self.attivo, self.scelto = primario, piccolo, attivo, scelto
        self.sopra = False

    def disegna(self, sup):
        r = self.r
        R = self.RAGGIO
        dim = 17 if self.piccolo else 19
        if not self.attivo:
            pygame.draw.rect(sup, CARTA2, r, border_radius=R)
            pygame.draw.rect(sup, (208, 200, 188), r, 1, border_radius=R)
            testo(sup, self.etichetta, dim, (150, 142, 132), centro=r.center)
            return
        su = 1 if self.sopra and not self.scelto else 0          # al passaggio del mouse il pulsante si alza appena
        rr = r.move(0, -su)
        if self.primario:
            if su:
                pygame.draw.rect(sup, (150, 138, 122), r.move(0, 2), border_radius=R)
            fondo = mescola(INCHIOSTRO, VERMIGLIO, 0.28) if self.sopra else INCHIOSTRO
            pygame.draw.rect(sup, fondo, rr, border_radius=R)
            colore, grassetto = BIANCO, True
        elif self.scelto:
            pygame.draw.rect(sup, CARTA2, rr, border_radius=R)
            pygame.draw.rect(sup, INCHIOSTRO, rr, 1, border_radius=R)
            pygame.draw.rect(sup, VERMIGLIO, (rr.x + 8, rr.bottom - 5, rr.w - 16, 3))
            colore, grassetto = INCHIOSTRO, True
        else:
            if su:
                pygame.draw.rect(sup, (196, 186, 170), r.move(0, 2), border_radius=R)
            pygame.draw.rect(sup, (253, 251, 246) if self.sopra else (248, 244, 236), rr, border_radius=R)
            bordo = INCHIOSTRO if self.sopra else ((168, 158, 144) if self.scelto is False else (120, 110, 100))
            pygame.draw.rect(sup, bordo, rr, 1, border_radius=R)
            colore, grassetto = (INK2 if self.scelto is False and not self.sopra else INCHIOSTRO), False
        while dim > 13 and font(dim, "testo", grassetto).size(self.etichetta)[0] > r.w - 14:
            dim -= 1                          # etichette lunghe (francese, spagnolo): carattere un po' piu' piccolo
        testo(sup, self.etichetta, dim, colore, centro=(rr.centerx, rr.centery - (1 if self.scelto else 0)),
              grassetto=grassetto)

    def evento(self, ev):
        if ev.type == pygame.MOUSEMOTION:
            self.sopra = self.r.collidepoint(ev.pos)
        elif ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1 and self.r.collidepoint(ev.pos) and self.attivo:
            if Pulsante.suono:
                try:
                    Pulsante.suono()
                except Exception:
                    pass
            if self.azione:
                self.azione()
            return True
        return False


def riquadro(sup, r, alfa=235, bordo=True):
    r = pygame.Rect(r)
    om = pygame.Surface((r.w + 30, r.h + 30), pygame.SRCALPHA)
    om.fill((0, 0, 0, 0))
    pygame.draw.rect(om, (40, 30, 20, 40), (15, 18, r.w, r.h), border_radius=12)
    sup.blit(sfocato(om, 4), (r.x - 15, r.y - 15))
    s = pygame.Surface(r.size, pygame.SRCALPHA)
    s.blit(carta(r.w, r.h, BIANCO, seme=7), (0, 0))
    s.set_alpha(alfa)
    sup.blit(s, r)
    if bordo:
        pygame.draw.rect(sup, (196, 184, 164), r, 1, border_radius=4)


def timbro(sup, x, y, lato, testo_jp="良寛"):
    """Il timbro rosso (hanko) con i caratteri del nome."""
    s = pygame.Surface((lato, lato), pygame.SRCALPHA)
    s.fill((0, 0, 0, 0))
    pygame.draw.rect(s, VERMIGLIO + (230,), (0, 0, lato, lato), border_radius=4)
    pygame.draw.rect(s, (250, 236, 226, 230), (3, 3, lato - 6, lato - 6), 1, border_radius=3)
    f = font(int(lato * 0.36), "titolo", True)
    for i, ch in enumerate(testo_jp):
        img = f.render(ch, True, (252, 240, 230))
        s.blit(img, img.get_rect(center=(lato / 2, lato * (0.3 + 0.4 * i))))
    sup.blit(s, (x, y))


_IMMAGINI = {}


def immagine(nome, larghezza=None, altezza=None):
    k = (nome, larghezza, altezza)
    if k not in _IMMAGINI:
        im = pygame.image.load(str(RISORSE / "immagini" / nome))
        im = im.convert_alpha() if nome.endswith(".png") else im.convert()
        if larghezza or altezza:
            w, h = im.get_size()
            f = min((larghezza or 1e9) / w, (altezza or 1e9) / h)
            im = pygame.transform.smoothscale(im, (max(1, int(w * f)), max(1, int(h * f))))
        _IMMAGINI[k] = im
    return _IMMAGINI[k]


def svuota_cache():
    _IMMAGINI.clear()
    _CARTA.clear()


def schema_testa(sup, centro, raggio, montaggio, elettrodi=None, evidenzia=(), comfort=(), pinza=None):
    """Testa vista dall'alto con gli elettrodi del montaggio (cerchio pieno = coppetta d'oro, contorno = punta)."""
    from .segnale import POSIZIONI_1020
    cx, cy = centro
    pygame.draw.circle(sup, BIANCO, centro, raggio)
    pygame.draw.circle(sup, INK2, centro, raggio, 2)
    poligono_aa(sup, INK2, [(cx - 12, cy - raggio + 2), (cx, cy - raggio - 16), (cx + 12, cy - raggio + 2)])
    for lato in (-1, 1):
        pygame.draw.ellipse(sup, INK2, (cx + lato * raggio - (10 if lato > 0 else 4), cy - 22, 14, 44), 2)
    if pinza in ("sinistra", "destra"):
        lx = cx - raggio - 16 if pinza == "sinistra" else cx + raggio + 4
        pygame.draw.rect(sup, VERMIGLIO, (lx, cy + 14, 12, 18), border_radius=3)
    for pos in comfort:
        if pos in POSIZIONI_1020:
            x, y = POSIZIONI_1020[pos]
            p = (cx + x * raggio * 0.88, cy - y * raggio * 0.88)
            pygame.draw.circle(sup, GRIGIO, p, 9, 1)
    for ch, pos in montaggio.items():
        if pos not in POSIZIONI_1020:
            continue
        x, y = POSIZIONI_1020[pos]
        p = (int(cx + x * raggio * 0.88), int(cy - y * raggio * 0.88))
        col = VERMIGLIO if pos in evidenzia else INCHIOSTRO
        tipo = (elettrodi or {}).get(pos, "secco")
        if tipo == "tolto":                         # non montato: cerchio tratteggiato grigio
            for k in range(0, 360, 30):
                a0 = math.radians(k)
                pygame.draw.arc(sup, GRIGIO, (p[0] - 13, p[1] - 13, 26, 26), a0, a0 + math.radians(15), 2)
            testo(sup, pos, 13, GRIGIO, sx=(p[0] + 17, p[1] - 8))
            continue
        if tipo == "oro":
            cerchio_aa(sup, ORO, p, 13)
        elif tipo == "gel":
            cerchio_aa(sup, (170, 200, 220), p, 13)
        else:
            cerchio_aa(sup, BIANCO, p, 13)
        pygame.draw.circle(sup, col, p, 13, 2)
        testo(sup, pos, 13, col, sx=(p[0] + 17, p[1] - 8), grassetto=True)     # a destra: sotto si sovrappone
        testo(sup, str(ch), 13, col, centro=p, grassetto=True)
