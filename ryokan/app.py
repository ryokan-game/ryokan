# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Ryokan: finestra principale e schermate (Pygame)."""
import json
import math
import re
import os
import subprocess
import sys
import threading
import time
import webbrowser
from datetime import datetime
from pathlib import Path

import numpy as np
import pygame

from . import __version__, analisi, config, cuore, diario, grafica as g, poesie, salva, scene, segnala, segnale, taratura, calma
from .lingua import LINGUE, imposta, t, attuale
from .scheda import Collegamento, Dimostrazione, KnightBoard, Rigioco, porte_seriali
from .sessione import Partita
from .suoni import Suoni

NEUROPAWN_SITO = "https://www.neuropawn.tech/"
# Iniziali comuni per il compito delle parole (fluenza verbale), per lingua
LETTERE = {"it": "PSCMFLTR", "en": "SPCMFBTR", "fr": "PCMSLRDT", "es": "CPMSLTRD"}


CAMBIO_S = 60          # ogni minuto il compito propone una lettera, categoria o partenza nuova
VOCI = 8               # voci per compito: bastano per riprese fino a 8 minuti
MARC_CAMBIO = 62       # marcatore del cambio di voce


def serie_compiti(imp, n):
    """n compiti mentali diversi del tipo scelto nelle Impostazioni (uno per la prova e uno per ogni ripresa).
    Ognuno e' (titolo, istruzione, promemoria breve, descrizione per il JSON). Ogni compito ha
    una lista di voci (lettere, categorie o numeri di partenza) che si cambiano ogni CAMBIO_S secondi: con una sola
    lettera per due minuti le parole finiscono e il compito smette di impegnare."""
    import random
    tipo = imp.get("compito", "parole")
    if tipo == "numeri":
        partenze = random.sample(range(100, 300), n * VOCI)
        out = []
        for i in range(n):
            voci = partenze[i * VOCI:(i + 1) * VOCI]
            da = voci[0]
            out.append((t("compito_titolo_numeri", n=da), t("compito_sotto_numeri", n=da), f"{da} - 3",
                        {"tipo": "numeri", "da": da, "passo": 3, "voci": voci, "cambio_s": CAMBIO_S}))
        return out
    if tipo == "categorie":
        tutte = t("categorie").split("|")
    else:
        tutte = list(LETTERE.get(attuale(), LETTERE["it"]))
    out, mazzo = [], []
    for _ in range(n):
        voci = []
        while len(voci) < VOCI:             # si pesca senza ripetere finche' il mazzo non finisce
            if not mazzo:
                mazzo = random.sample(tutte, len(tutte))
            v = mazzo.pop()
            if v not in voci:
                voci.append(v)
            elif len(tutte) <= len(voci):
                voci.append(v)
        c = voci[0]
        if tipo == "categorie":
            out.append((t("compito_titolo_categorie", c=c), t("compito_sotto_categorie", c=c), c,
                        {"tipo": "categorie", "categoria": c, "voci": voci, "cambio_s": CAMBIO_S}))
        else:
            out.append((t("compito_titolo_parole", l=c), t("compito_sotto_parole", l=c), f"«{c}»",
                        {"tipo": "parole", "lettera": c, "voci": voci, "cambio_s": CAMBIO_S}))
    return out


def voce_compito(c, secondi):
    """(indice, promemoria) della voce del compito c dopo 'secondi' dall'inizio del blocco o della ripresa."""
    d = c[3]
    voci = d.get("voci") or [None]
    i = min(int(max(0.0, secondi) // d.get("cambio_s", CAMBIO_S)), len(voci) - 1)
    if i == 0 or voci[i] is None:
        return 0, c[2]
    v = voci[i]
    return i, (f"{v} - 3" if d["tipo"] == "numeri" else f"«{v}»" if d["tipo"] == "parole" else v)


def frase_alfa(v):
    """Variazione dell'Alfa (log naturale della potenza) rispetto al riposo, in percentuale e in parole."""
    pc = round(100 * (float(np.exp(v)) - 1))
    return t("var_alfa_su" if pc >= 3 else "var_alfa_giu" if pc <= -3 else "var_alfa_pari", p=abs(pc))


def frase_indice(z):
    """Indice della Lanterna rispetto al riposo (deviazioni standard), in parole."""
    return t("var_ind_su" if z >= 0.2 else "var_ind_giu" if z <= -0.2 else "var_ind_pari", z=numero(abs(z), 1))


def numero(x, dec=1):
    """Numero con la virgola decimale nelle lingue che la usano."""
    s_ = f"{x:.{dec}f}"
    if "." in s_:
        s_ = s_.rstrip("0").rstrip(".")          # 3.0 -> 3, 4.50 -> 4.5
    return s_.replace(".", ",") if attuale() in ("it", "fr", "es") else s_


def scarto(v):
    """Uno scarto in battiti al minuto, arrotondato: «0» quando e' meno di mezzo battito, altrimenti con il segno."""
    r = int(round(float(v)))
    return "0" if r == 0 else f"{r:+d}".replace("-", "−")


def segno_modo(sup, w, sorgente):
    """Un'etichetta fissa al centro della barra quando il segnale non viene dal casco: la prova senza casco e il
    rigioco si riconoscono sempre, e non si scambiano per una partita vera."""
    if sorgente is None or not getattr(sorgente, "simulazione", False):
        return
    chiave = "modo_segno_rigioco" if type(sorgente).__name__ == "Rigioco" else "modo_segno_demo"
    s_ = t(chiave)
    f = g.font(15, grassetto=True)
    r = pygame.Rect(0, 0, f.size(s_)[0] + 24, 26)
    r.center = (w // 2, 28)
    pygame.draw.rect(sup, g.CARTA2, r, border_radius=13)
    pygame.draw.rect(sup, g.ORO_TESTO, r, 1, border_radius=13)
    g.testo(sup, s_, 15, g.ORO_TESTO, centro=r.center, grassetto=True)


def spiega_partita(r):
    """Che cosa vogliono dire i risultati di Temari e Lanterna, in tre frasi al massimo: che cosa e' successo, la
    cosa piu' importante da sapere, che cosa provare. I numeri ripresa per ripresa e i pesi stanno nel rapporto."""
    ms = [m for m in (r.get("manches") or []) if m]
    if not ms:
        return ""
    lant = r.get("modalita") == "lanterna"
    esito, note, consiglio = None, [], None
    if lant:
        vv = [m.get("indice_medio_z") for m in ms]
        if all(v is not None for v in vv):
            media = float(np.mean(vv))
            esito = t("spi_lant_su" if media >= 0.3 else "spi_lant_poco" if media >= 0.1 else "spi_lant_no")
        sq = [m.get("sonno_quota") for m in ms if m.get("sonno_quota") is not None]
        if sq and max(sq) >= 0.25:
            note.append(t("spi_lant_sonno", p=round(100 * max(sq))))
        az = [m.get("alfa_nuca_medio_z") for m in ms if m.get("alfa_nuca_medio_z") is not None]
        if az and float(np.mean(az)) >= 0.3:
            note.append(t("spi_lant_alfa_su", a=numero(float(np.mean(az)), 1)))
    else:
        vv = [m.get("variazione_da_riposo") for m in ms]
        if all(v is not None for v in vv):
            media = float(np.mean([100 * (float(np.exp(v)) - 1) for v in vv]))
            esito = t("spi_tem_su" if media >= 10 else "spi_tem_poco" if media >= 3 else "spi_tem_no")
            if len(vv) >= 2 and vv[-1] - vv[0] > 0.05:
                note.append(t("spi_cresce"))
            elif len(vv) >= 2 and vv[-1] - vv[0] < -0.05:
                note.append(t("spi_cala"))
    dist = [m.get("disturbo_principale") for m in ms if m.get("disturbo_principale")]
    art = float(np.mean([m.get("artefatti_quota", 0) for m in ms]))
    if dist and art >= 0.15:
        principale = max(set(dist), key=dist.count)
        note.insert(0, t("spi_disturbo", p=round(100 * art), d=t("disturbo_" + principale)))
    prec = r.get("precedente")
    vv = [m.get("indice_medio_z") if lant else m.get("variazione_da_riposo") for m in ms]
    vv = [v for v in vv if v is not None]
    if prec and vv:
        diff = float(np.mean(vv)) - prec["variazione"]
        soglia_ = 0.15 if lant else 0.05
        note.append(t("spi_meglio" if diff > soglia_ else "spi_peggio" if diff < -soglia_ else "spi_simile"))
    premi = [m.get("premio_quota", 0) for m in ms]
    liv = r.get("difficolta", "normale")
    if np.mean(premi) >= 0.6 and liv != "difficile":
        consiglio = t("spi_prova_difficile")
    elif np.mean(premi) <= 0.2 and liv != "facile":
        consiglio = t("spi_prova_facile")
    elif lant and (r.get("prova") or {}).get("risposta") in ("debole", "dubbia"):
        consiglio = t("spi_lant_prova_debole")
    return " ".join(x for x in (esito, note[0] if note else None, consiglio) if x)


def riquadro_spiegazione(sup, w, card, testo_):
    """Riquadro «Che cosa vuol dire» a destra del biglietto della fine partita, in basso."""
    L = w - card.right - 72
    for dim in (17, 16, 15):            # carattere piu' piccolo se il testo non entra nell'altezza del biglietto
        f = g.font(dim)
        alto = len(g.righe_a_capo(testo_, f, L - 40)) * f.get_linesize() + 64
        if alto <= card.h:
            break
    q = pygame.Rect(card.right + 24, card.bottom - alto, L, alto)
    g.riquadro(sup, q, 242)
    g.testo(sup, t("spi_titolo"), 18, g.INCHIOSTRO, sx=(q.x + 20, q.y + 12), grassetto=True)
    g.testo(sup, testo_, dim, g.INK2, sx=(q.x + 20, q.y + 44), larghezza=L - 40)
    return q


def durata_testo(sec):
    sec = int(round(sec or 0))
    return f"{sec // 60}:{sec % 60:02d}"


def grafico_battito(sup, zona, r):
    """Il battito della sessione (media dell'ultimo respiro, ogni secondo), con la linea del battito di riposo, le
    lucciole (gialle: battito piu' basso; verdi: ritorno giu' dopo una salita) e la stella del recupero."""
    if zona.h < 120 or zona.w < 200:
        return
    g.riquadro(sup, zona, 242)
    g.testo(sup, t("fine_grafico"), 17, g.INCHIOSTRO, sx=(zona.x + 16, zona.y + 10), grassetto=True)
    serie = r["serie"]
    xs = [p[0] for p in serie]
    ys = [p[1] for p in serie]
    rip = r.get("riposo")
    lo = min(ys + ([rip] if rip else [])) - 2
    hi = max(ys + ([rip] if rip else [])) + 2
    a = pygame.Rect(zona.x + 52, zona.y + 44, zona.w - 130, zona.h - 78)
    t1 = max(xs[-1], 1)

    def pt(tx, v):
        return a.x + a.w * tx / t1, a.bottom - a.h * (v - lo) / max(1e-6, hi - lo)
    for v in (lo + 2, (lo + hi) / 2, hi - 2):
        g.testo(sup, f"{v:.0f}", 13, g.GRIGIO, dx=(a.x - 8, pt(0, v)[1] - 8))
    if rip:
        y = pt(0, rip)[1]
        for xk in range(a.x, a.right, 14):
            pygame.draw.line(sup, (120, 120, 130), (xk, y), (min(xk + 7, a.right), y), 2)
        g.testo(sup, t("fine_grafico_riposo", b=f"{rip:.0f}"), 13, g.INK2, sx=(a.right + 6, y - 9))
    if len(serie) > 1:
        pygame.draw.lines(sup, g.INCHIOSTRO, False, [pt(x_, y_) for x_, y_ in serie], 2)
    for tl, tipo in r.get("lucciole_t") or []:
        k = min(range(len(xs)), key=lambda i: abs(xs[i] - tl))
        px, py = pt(xs[k], ys[k])
        pygame.draw.circle(sup, (206, 156, 36) if tipo == "minimo" else (112, 160, 56), (int(px), int(py)), 5)
    for ts in r.get("stelle_t") or []:
        k = min(range(len(xs)), key=lambda i: abs(xs[i] - ts))
        px, py = pt(xs[k], ys[k] + 2.5)
        for ang in (0, 90, 45, 135):
            L = 7 if ang in (0, 90) else 4
            dx_, dy_ = L * math.cos(math.radians(ang)), L * math.sin(math.radians(ang))
            pygame.draw.line(sup, (86, 104, 150), (px - dx_, py - dy_), (px + dx_, py + dy_), 2)
    rec = r.get("recupero")
    if rec and rec.get("t") is not None:
        k = min(range(len(xs)), key=lambda i: abs(xs[i] - rec["t"]))
        px, py = pt(xs[k], ys[k])
        stella = [(px + (12 if k % 2 == 0 else 5) * math.cos(math.radians(-90 + k * 36)),
                   py - 16 + (12 if k % 2 == 0 else 5) * math.sin(math.radians(-90 + k * 36))) for k in range(10)]
        pygame.draw.polygon(sup, g.ORO, stella)
    g.testo(sup, t("fine_grafico_asse" if r.get("guidato", True) else "fine_grafico_asse_libero", m=durata_testo(t1)),
            13, g.GRIGIO, dx=(a.right, a.bottom + 6))


def battito_riposo(pr, voto_calmo=3, minimo=3):
    """Battito di riposo della persona, senza chiederle misure apposta: mediana dell'ascolto (2 minuti a respiro libero)
    delle ultime sessioni in cui si sentiva calma (agitazione fino a voto_calmo); finche' queste sono meno di `minimo`,
    mediana del battito piu' basso (media di un minuto) delle ultime sessioni, che e' il suo meglio piu' che il suo
    solito. Restituisce (battito, "calmo" | "minimi") oppure (None, None)."""
    rip = list(pr.get("respiro_riposi") or [])
    calmi = [x["battito_ascolto"] for x in rip if x.get("agitazione_prima") is not None
             and x["agitazione_prima"] <= voto_calmo and x.get("battito_ascolto")][-10:]
    if len(calmi) >= minimo:
        return float(np.median(calmi)), "calmo"
    minimi = [x["minimo_1min"] for x in rip if x.get("minimo_1min")][-5:]
    if len(minimi) >= minimo:
        return float(np.median(minimi)), "minimi"
    return None, None


def spiega_respiro(r):
    """Che cosa vogliono dire i numeri del Respiro, in parole semplici, e cosa provare la prossima volta."""
    out = []
    vps = r.get("valori_al_secondo")
    if vps and vps < cuore.POCHI_AL_SECONDO:        # prima di tutto: con troppi pochi battiti i numeri valgono poco
        out.append(t("spi_ricezione_ant" if r.get("cuore_scelto") == "ant" else "spi_ricezione_ble",
                     s=numero(1 / vps, 1)))
    vp, vd = r.get("voto_prima"), r.get("voto_dopo")
    if vp is not None and vd is not None:
        out.append(t("spi_voto_giu" if vd < vp else "spi_voto_su" if vd > vp else "spi_voto_uguale",
                     a=vp, b=vd))
    if r.get("riposo") is not None:
        out.append(t("spi_riposo_calmo" if r.get("riposo_da") == "calmo" else "spi_riposo_minimi",
                     r=f"{r['riposo']:.0f}"))
    elif r.get("cuore_scelto") in ("fascia", "ant"):
        out.append(t("spi_riposo_manca"))
    a, b = r.get("bpm_ascolto"), r.get("bpm_fine")
    if a is not None and b is not None:
        d = b - a
        out.append(t("spi_c_giu" if d <= -2 else "spi_c_su" if d >= 2 else "spi_c_uguale", d=f"{abs(d):.0f}"))
    elif r.get("cuore_scelto") in ("fascia", "ant"):
        out.append(t("spi_bpm_manca"))
    st = [x for x in (r.get("storico") or []) if x.get("battito_ascolto") is not None and x.get("battito_fine")]
    if st and a is not None and b is not None:
        dm = float(np.mean([x["battito_fine"] - x["battito_ascolto"] for x in st[-5:]]))
        n = len(st[-5:])
        out.append(t("spi_c_storico_1" if n == 1 else "spi_c_storico", n=n, d=scarto(dm)))
    o, ab = r.get("onda"), r.get("onda_abituale")
    if o is not None and ab:
        k = o / ab
        out.append(t("spi_c_onda_su" if k >= 1.1 else "spi_c_onda_giu" if k <= 0.9 else "spi_c_onda_simile",
                     p=f"{round(100 * (k - 1)):+d}".replace("-", "−")))
    elif o is not None and r.get("adattivo"):
        out.append(t("spi_c_onda_prima"))
    if r.get("giorno_basso"):
        out.append(t("spi_c_giorno_basso"))
    q = r.get("quota_respiri")
    if q is not None:
        out.append(t("spi_quota", p=round(100 * q)))
    if r.get("adattivo") and r.get("migliore_calma"):
        es = r.get("esiti_calma") or []
        provate = [e for e in es if e.get("guadagno") is not None or e.get("chiusa")]
        vinte = [e for e in es if e.get("confermata")]
        promettenti = [e for e in es if e.get("vince") and not e.get("confermata")]
        rb, qb = r["migliore_calma"]
        if provate:
            out.append(t("spi_calma_prove_1") if len(provate) == 1 else t("spi_calma_prove", n=len(provate)))
        out.append(t("spi_calma_vinta" if vinte else "spi_calma_tiene", r=numero(rb, 1), x=numero((1 - qb) / qb, 1)))
        if promettenti and not vinte:
            out.append(t("spi_calma_promettente"))
        if any(e.get("chiusa") for e in es):
            out.append(t("spi_calma_freno"))
    return " ".join(out)


def avviso_cambio(sup, w, testo_, quando):
    """Pillola in alto per 5 s dopo un cambio di voce del compito."""
    if quando is None or time.monotonic() - quando > 5:
        return
    f = g.font(19, grassetto=True)
    img = f.render(testo_, True, g.INCHIOSTRO)
    r = img.get_rect(center=(w / 2, 88)).inflate(40, 16)
    pygame.draw.rect(sup, (250, 244, 230), r, border_radius=r.h // 2)
    pygame.draw.rect(sup, g.ORO, r, 2, border_radius=r.h // 2)
    sup.blit(img, img.get_rect(center=r.center))


GUIDE = {"it": "Guida_Ryokan_IT", "en": "Ryokan_Guide_EN", "fr": "Guide_Ryokan_FR", "es": "Guia_Ryokan_ES"}


def trova_guida():
    """La guida completa nella lingua del gioco (altrimenti in inglese o in italiano). Sta nella cartella che si
    estrae dallo zip: accanto alla cartella ryokan su Windows e Linux, accanto a Ryokan.app su macOS."""
    cartelle = list(Path(__file__).resolve().parents)[1:6]
    for lingua in (attuale(), "en", "it"):
        nome = GUIDE.get(lingua)
        for c in cartelle:
            for est in (".pdf", ".docx"):                # il PDF; il .docx solo nel sorgente, se il PDF manca
                if nome and (c / (nome + est)).is_file():
                    return c / (nome + est)
    return None


def alimentatore_collegato():
    """True se il portatile e' collegato alla corrente, False se va a batteria, None se non si sa (o non c'e'
    batteria). La rete elettrica aggiunge al segnale un ronzio a 50 o 60 Hz."""
    try:
        import psutil
        b = psutil.sensors_battery()
        if b is not None:
            return bool(b.power_plugged)
    except Exception:
        pass
    try:
        if sys.platform == "win32":
            import ctypes

            class _Stato(ctypes.Structure):
                _fields_ = [("ACLineStatus", ctypes.c_ubyte), ("BatteryFlag", ctypes.c_ubyte),
                            ("BatteryLifePercent", ctypes.c_ubyte), ("SystemStatusFlag", ctypes.c_ubyte),
                            ("BatteryLifeTime", ctypes.c_ulong), ("BatteryFullLifeTime", ctypes.c_ulong)]
            st = _Stato()
            if not ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(st)):
                return None
            if st.BatteryFlag == 128 or st.ACLineStatus == 255:   # computer fisso, o stato sconosciuto
                return None
            return st.ACLineStatus == 1
        if sys.platform.startswith("linux"):
            import glob
            batterie = glob.glob("/sys/class/power_supply/BAT*")
            if not batterie:
                return None
            for f in glob.glob("/sys/class/power_supply/*/online"):
                if open(f).read().strip() == "1":
                    return True
            return False
    except Exception:
        return None
    return None


def apri(percorso_o_url):
    try:
        if str(percorso_o_url).startswith(("http", "mailto:")):
            webbrowser.open(str(percorso_o_url))
        elif sys.platform == "win32":
            os.startfile(str(percorso_o_url))
        elif sys.platform == "darwin":
            subprocess.Popen(["open", str(percorso_o_url)])
        else:
            subprocess.Popen(["xdg-open", str(percorso_o_url)])
    except Exception:
        pass


# Disegno di riferimento: 1280x678, cioe' la finestra su uno schermo 1366x768 tolte barra del titolo e delle
# applicazioni. Su schermi o finestre di altre misure tutto si disegna su una tela "logica" con le proporzioni della
# finestra e poi si ingrandisce o si riduce (vedi fattore_scala).
RIF_W, RIF_H = 1280, 678


def misure_schermo():
    try:
        info = pygame.display.Info()
        w, h = info.current_w, info.current_h
    except Exception:
        w, h = 1366, 768
    if w <= 0 or h <= 0:
        w, h = 1366, 768
    return w, h


def dimensioni_finestra(schermo=None):
    """Finestra iniziale: su 1366x768 e' 1280x678; sugli schermi piu' grandi l'85% dello schermo."""
    w, h = schermo or misure_schermo()
    fw = w - 86 if w <= 1440 else int(w * 0.85)
    fh = h - 90 if h <= 900 else int(h * 0.85)
    return max(640, fw), max(400, fh)


def fattore_scala(w, h):
    """Quanto ingrandire la tela logica per riempire la finestra. Fra 0,9 e 1,2 si disegna alla misura vera (niente
    sfocatura); sotto si riduce (finestre e schermi piccoli: 1024x600, 1024x768), sopra si ingrandisce (Full HD, 4K)."""
    k = min(w / RIF_W, h / RIF_H)
    return 1.0 if 0.9 <= k < 1.2 else k


# ====================================================================== widget
def tasti_demo(sup, h, chiave="demo_tasti"):
    """Promemoria dei tasti della dimostrazione, su uno sfondo chiaro perche' si legga anche sulla scena di sera."""
    img = g.font(15).render(t(chiave), True, g.ORO_TESTO)
    r = img.get_rect(topleft=(24, h - 30)).inflate(16, 6)
    fondo = pygame.Surface(r.size, pygame.SRCALPHA)
    fondo.fill((246, 240, 228, 210))
    sup.blit(fondo, r)
    sup.blit(img, (24, h - 30))


def riquadro_testi(sup, w, h, voci, larghezza=860, margine=40):
    """Riquadro centrato alto quanto il suo contenuto. voci: (testo, dim, colore, opzioni) con opzioni fra
    "centro", "titolo", "grassetto" e uno spazio extra dopo ("+12")."""
    L = min(larghezza, w - 80)
    righe = []
    tot = 28
    for testo_, dim, col, opz in voci:
        f = g.font(dim, "titolo" if "titolo" in opz else "testo", "grassetto" in opz)
        n = len(g.righe_a_capo(testo_, f, L - 2 * margine))
        extra = sum(int(o[1:]) for o in opz if o.startswith("+"))
        righe.append((testo_, dim, col, opz, f.get_linesize() * n, extra))
        tot += f.get_linesize() * n + 8 + extra
    tot += 20
    r = pygame.Rect(0, 0, L, min(tot, h - 70))
    r.center = (w / 2, h / 2 + 20)
    g.riquadro(sup, r, 245)
    y = r.y + 28
    for testo_, dim, col, opz, alto, extra in righe:
        kw = {"tipo": "titolo" if "titolo" in opz else "testo", "grassetto": "grassetto" in opz}
        if "centro" in opz:
            g.testo(sup, testo_, dim, col, centro=(w / 2, y + alto / 2), larghezza=L - 2 * margine, **kw)
        else:
            g.testo(sup, testo_, dim, col, sx=(r.x + margine, y), larghezza=L - 2 * margine, **kw)
        y += alto + 8 + extra
    return r


class CampoTesto:
    def __init__(self, r, valore="", segnaposto=""):
        self.r = pygame.Rect(r)
        self.valore, self.segnaposto = valore, segnaposto
        self.attivo = False

    def evento(self, ev):
        if ev.type == pygame.MOUSEBUTTONDOWN:
            self.attivo = self.r.collidepoint(ev.pos)
            if self.attivo:
                pygame.key.start_text_input()
        elif self.attivo and ev.type == pygame.TEXTINPUT:
            self.valore += ev.text
        elif self.attivo and ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_BACKSPACE:
                self.valore = self.valore[:-1]
            elif ev.key == pygame.K_RETURN:
                return "invio"

    def disegna(self, sup):
        pygame.draw.rect(sup, g.BIANCO, self.r, border_radius=6)
        pygame.draw.rect(sup, g.VERMIGLIO if self.attivo else g.GRIGIO, self.r, 2, border_radius=6)
        s = self.valore or self.segnaposto
        col = g.INCHIOSTRO if self.valore else g.GRIGIO
        f = g.font(18)
        img = f.render(s + ("|" if self.attivo and (time.time() % 1 < 0.5) else ""), True, col)
        sup.blit(img, (self.r.x + 10, self.r.centery - img.get_height() / 2),
                 pygame.Rect(max(0, img.get_width() - self.r.w + 20), 0, self.r.w - 20, img.get_height()))


# ====================================================================== schermate
class Schermata:
    musica = True          # musica dei menu; le schermate di misura e di gioco la spengono
    def __init__(self, app):
        self.app = app
        self.pulsanti = []
        self.costruisci()

    @property
    def w(self):
        return self.app.schermo.get_width()

    @property
    def h(self):
        return self.app.schermo.get_height()

    def costruisci(self):
        pass

    def evento(self, ev):
        for p in list(self.pulsanti):
            if p.evento(ev):
                return True
        if ev.type == pygame.KEYDOWN and getattr(ev, "unicode", "") in tuple("0123456789"):
            # nelle domande di voto i numeri si scelgono anche da tastiera
            et = {p.etichetta: p for p in self.pulsanti}
            if "10" in et and ev.unicode in et:
                et[ev.unicode].azione()
                return True
        return False

    def aggiorna(self, dt):
        pass

    def sfondo(self, sup):
        sup.blit(g.carta(self.w, self.h), (0, 0))

    def disegna(self, sup):
        self.sfondo(sup)
        for p in self.pulsanti:
            p.disegna(sup)

    TAPPA = None                        # nelle schermate della preparazione: quale tappa e'

    def titolo(self, sup, s, sotto=None):
        g.testo(sup, s, 34, g.INCHIOSTRO, sx=(48, 28), tipo="titolo", grassetto=True)
        if self.TAPPA:                  # dove sei nella preparazione: casco, collegamento, contatto, taratura
            x = self.w - 120
            for k in reversed(("casco", "collega", "contatto", "taratura")):
                ora = k == self.TAPPA
                g.testo(sup, t("tappa_" + k), 15, g.VERMIGLIO if ora else g.GRIGIO, dx=(x, 36), grassetto=ora)
                x -= g.font(15, grassetto=ora).size(t("tappa_" + k))[0]
                if k != "casco":
                    x -= 30
                    pygame.draw.line(sup, (190, 180, 166), (x + 8, 47), (x + 22, 47), 1)
        if sotto:
            g.testo(sup, sotto, 18, g.INK2, sx=(50, 78), larghezza=self.w - 120)
        g.timbro(sup, self.w - 70, 24, 40)

    def indietro(self, dest, etichetta=None):
        return g.Pulsante((48, self.h - 68, 150, 44), etichetta or t("indietro"), lambda: self.app.vai(dest))


class Titolo(Schermata):
    def impagina(self):
        """Posizioni che dipendono dalla finestra: il sottotitolo va a capo e spinge giu' i pulsanti."""
        w, h = self.w, self.h
        x = int(w * 0.50)
        col = w - x - 40
        y_ryokan = int(h * 0.27)
        y_sotto = y_ryokan + int(h * 0.105)
        righe = g.righe_a_capo(t("sottotitolo"), g.font(18), col - 20)
        y_utente = y_sotto + len(righe) * g.font(18).get_linesize() + 8
        y_puls = max(int(h * 0.50), y_utente + (30 if self.app.utente else 6))
        return x, col, y_ryokan, y_sotto, y_utente, y_puls

    def evento(self, ev):
        if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
            for r_, url in getattr(self, "collegamenti", []):
                if r_.collidepoint(ev.pos):
                    apri(url)
                    return True
        return super().evento(ev)

    def segnala(self):
        self.app.segnala_da = Titolo
        self.app.vai(Segnala)

    def costruisci(self):
        w, h = self.w, self.h
        x, col, _, _, _, y = self.impagina()
        bw = int((col - 14) * 0.58)
        bw2 = col - 14 - bw
        p = min(52, (h - 60 - y - 3 * 10) // 4)
        self.pulsanti = [
            g.Pulsante((x, y, bw, p + 6), t("gioca"), lambda: self.app.vai(Modalita), primario=True),
            g.Pulsante((x + bw + 14, y, bw2, p + 6), t("chi_gioca"), lambda: self.app.vai(Utenti)),
            g.Pulsante((x, y + (p + 16), bw, p), t("diario"),
                       lambda: self.app.vai(Diario if self.app.utente else Utenti)),
            g.Pulsante((x + bw + 14, y + (p + 16), bw2, p), t("impostazioni"), lambda: self.app.vai(Impostazioni)),
            g.Pulsante((x, y + (p + 16) + (p + 10), bw, p), t("come_si_gioca"), lambda: self.app.vai(Guida)),
            g.Pulsante((x + bw + 14, y + (p + 16) + (p + 10), bw2, p), t("crediti"), lambda: self.app.vai(Crediti)),
            g.Pulsante((x, y + (p + 16) + 2 * (p + 10), bw, p), t("segnalazioni"), self.segnala),
            g.Pulsante((x + bw + 14, y + (p + 16) + 2 * (p + 10), bw2, p), t("esci"), self.app.esci),
        ]
        for i, (cod, nome) in enumerate(LINGUE.items()):
            self.pulsanti.append(g.Pulsante((w - 48 - len(LINGUE) * 80 + 8 + i * 80, 22, 72, 34), cod.upper(),
                                            lambda c=cod: self.app.cambia_lingua(c), piccolo=True,
                                            scelto=cod == attuale()))
        if not self.app.utente:
            self.pulsanti[0].azione = lambda: self.app.vai(Utenti)

    def disegna(self, sup):
        w, h = self.w, self.h
        x, col, y_ryokan, y_sotto, y_utente, _ = self.impagina()
        sup.blit(g.carta(w, h), (0, 0))
        cal = g.immagine("calligrafia.png", altezza=int(h * 0.92))
        sup.blit(cal, (max(10, int(x * 0.5 - cal.get_width() * 0.5)), int(h * 0.04)))
        g.testo(sup, "良寛", int(h * 0.16), g.INCHIOSTRO, sx=(x - 6, int(h * 0.06)), tipo="titolo", grassetto=True)
        g.testo(sup, "Ryōkan", int(h * 0.075), g.INCHIOSTRO, sx=(x, y_ryokan), tipo="titolo")
        g.testo(sup, t("sottotitolo"), 18, g.INK2, sx=(x + 2, y_sotto), larghezza=col - 20)
        if self.app.utente:
            g.testo(sup, t("gioca_come", nome=self.app.utente), 17, g.INK2, sx=(x + 2, y_utente))
        g.timbro(sup, w - 80, h - 92, 50)
        # collegamenti: GitHub e NeuroPawn, si aprono con un clic
        self.collegamenti = []
        xx = x
        for etichetta, url in (("github.com/ryokan-game/ryokan", "https://github.com/ryokan-game/ryokan"),
                               (t("con_neuropawn"), NEUROPAWN_SITO)):
            f = g.font(14)
            img = f.render(etichetta, True, g.INK2)
            sup.blit(img, (xx, h - 36))
            pygame.draw.line(sup, (196, 184, 164), (xx, h - 36 + img.get_height() - 1),
                             (xx + img.get_width(), h - 36 + img.get_height() - 1))
            self.collegamenti.append((pygame.Rect(xx, h - 36, img.get_width(), img.get_height()), url))
            xx += img.get_width() + 24
        for p in self.pulsanti:
            p.disegna(sup)


class Utenti(Schermata):
    def costruisci(self):
        self.utenti = config.carica_utenti(self.app.imp)
        self.pulsanti = []
        x0 = self.w // 2 - 330
        for i, u in enumerate(self.utenti[:12]):
            col, rig = divmod(i, 6)
            self.pulsanti.append(g.Pulsante((x0 + col * 150, 170 + rig * 56, 280 if len(self.utenti) <= 6 else 140, 46),
                                            u["nome"], lambda n=u["nome"]: self.scegli(n),
                                            scelto=u["nome"] == self.app.utente))
        self.xn = self.w // 2 + 50
        self.campo = CampoTesto((self.xn, 170, 200, 46), "", t("nome_nuovo"))
        self.pulsanti.append(g.Pulsante((self.xn + 210, 170, 100, 46), t("crea"), self.crea))
        self.pulsanti.append(self.indietro(Titolo))
        self.errore = ""

    def scegli(self, nome):
        self.app.utente = nome
        self.app.imp["utente"] = nome
        self.app.imp.salva()
        self.app.vai(Titolo)

    def crea(self):
        if config.aggiungi_utente(self.app.imp, self.campo.valore):
            self.scegli(self.campo.valore.strip())
        else:
            self.errore = t("nome_non_valido")

    def evento(self, ev):
        if self.campo.evento(ev) == "invio":
            self.crea()
            return True
        return super().evento(ev)

    def disegna(self, sup):
        self.sfondo(sup)
        self.titolo(sup, t("chi_gioca"))
        g.testo(sup, t("nuovo_utente"), 18, g.INK2, sx=(self.xn, 138))
        pygame.draw.line(sup, (200, 190, 176), (self.w // 2 + 10, 150), (self.w // 2 + 10, 520), 1)
        self.campo.disegna(sup)
        if self.errore:
            g.testo(sup, self.errore, 16, g.VERMIGLIO, sx=(self.xn, 226), larghezza=310)
        if not self.utenti:
            g.testo(sup, t("nessun_utente"), 18, g.INK2, sx=(self.w // 2 - 330, 180), larghezza=300)
        for p in self.pulsanti:
            p.disegna(sup)


_VIGNETTE = {}


def vignetta(modo, diametro, stagione):
    """Il gioco in miniatura: la sua scena vera, ritagliata in una finestra tonda, cosi' i tre giochi si presentano
    con lo stesso disegno che si vede giocando."""
    k = (modo, diametro, stagione)
    if k in _VIGNETTE:
        return _VIGNETTE[k]
    A = pygame.Rect(0, 0, 1366, 712)
    tela = pygame.Surface(A.size)
    try:
        if modo == "temari":
            sc = scene.ScenaTemari(A, stagione, {"punti": 30, "palle_finite": 1, "secondi_volo": 0}, 20, 48)
            sc.palla.alt = 1.0
            sc.disegna(tela)
            centro, lato = (683, 430), 330
        elif modo == "lanterna":
            sc = scene.ScenaLanterna(A, stagione, seme=3)
            sc.luce = 0.9
            sc.disegna(tela)
            centro, lato = (683, 430), 430
        else:
            from collections import defaultdict
            sc = scene.ScenaRespiro(A, 6, 0.4)
            sc.disegna(tela, 0.0, [], [], defaultdict(str, {"luna_ferma": True}))
            centro, lato = (683, 300), 440
    except Exception:
        tela.fill(g.CARTA2)
        centro, lato = A.center, 400
    ritaglio = tela.subsurface(pygame.Rect(centro[0] - lato // 2, centro[1] - lato // 2, lato, lato).clip(A)).copy()
    img = pygame.transform.smoothscale(ritaglio, (diametro, diametro)).convert_alpha()
    maschera = pygame.Surface((diametro, diametro), pygame.SRCALPHA)
    pygame.draw.circle(maschera, (255, 255, 255, 255), (diametro // 2, diametro // 2), diametro // 2 - 1)
    img.blit(maschera, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
    pygame.draw.circle(img, (60, 54, 50, 200), (diametro // 2, diametro // 2), diametro // 2 - 1, 1)
    _VIGNETTE[k] = img
    return img


class Modalita(Schermata):
    MODI = ["temari", "lanterna", "respiro"]

    def costruisci(self):
        self.scelta = self.app.ultima_modalita
        self.sorgente = self.app.ultima_sorgente
        w, h = self.w, self.h
        cw = (w - 96 - 2 * 24) // 3
        self.carte = []
        for i, m in enumerate(self.MODI):
            r = pygame.Rect(48 + i * (cw + 24), 120, cw, int(h * 0.54))
            self.carte.append((m, r))
        y = 120 + int(h * 0.54) + 28
        self.pulsanti = []
        resp = self.scelta == "respiro"
        # nel Respiro "senza casco" non e' una prova simulata: si gioca davvero con la sola fascia
        sorg = [("casco", t("sorg_casco_resp" if resp else "sorg_casco"))]
        if resp:
            sorg.append(("demo", t("sorg_fascia")))
            if self.app.imp["collaudo"]:            # EEG simulato per provare il Respiro con il casco
                sorg.append(("demo_casco", t("sorg_demo")))
        elif self.app.imp["collaudo"]:              # prove senza casco: solo in modalita' sviluppatore
            sorg.append(("demo", t("sorg_demo")))
            if self.app.file_rigioco:
                sorg.append(("rigioco", t("sorg_rigioco")))
        if self.sorgente not in [k for k, _ in sorg]:
            self.app.ultima_sorgente = self.sorgente = "casco"
        # la sorgente e' una scelta fra alternative, non un'azione: pallini, uno solo pieno
        self.radio = []
        x = 48
        for k, et in sorg:
            larg = g.font(17).size(et)[0] + 44
            self.radio.append((k, et, pygame.Rect(x, y, larg, 40)))
            x += larg + 28
        # una sola possibilita' non e' una scelta: al posto del pallino una nota
        self.nota_sorgente = (t("sorg_richiede_casco"), (48, y + 10)) if len(self.radio) == 1 else None
        if self.nota_sorgente:
            self.radio = []
        self.pulsanti.append(g.Pulsante((w - 248, h - 68, 200, 48), t("avanti"), self.avanti, primario=True))
        self.pulsanti.append(self.indietro(Titolo))
        if self.app.imp["collaudo"]:
            self.pulsanti.append(g.Pulsante((216, h - 66, min(420, w - 248 - 216 - 20), 44), t("prova_att_pulsante"),
                                            lambda: self.app.avvia_percorso("prova_compiti", self.sorgente),
                                            piccolo=True))
        self.temari = g.Temari(int(h * 0.07), 0, 30)

    def imposta_sorgente(self, k):
        self.app.ultima_sorgente = k
        self.costruisci()

    def evento(self, ev):
        if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
            for k, _, r in getattr(self, "radio", []):
                if r.collidepoint(ev.pos):
                    self.imposta_sorgente(k)
                    return True
            for m, r in self.carte:
                if r.collidepoint(ev.pos):
                    self.app.ultima_modalita = m
                    self.scelta = m
                    self.costruisci()               # le sorgenti cambiano nome per il Respiro
                    return True
        return super().evento(ev)

    def avanti(self):
        self.app.avvia_percorso(self.scelta, self.sorgente)

    def disegna(self, sup):
        self.sfondo(sup)
        self.titolo(sup, t("scegli_gioco"))
        for m, r in self.carte:
            sel = m == self.scelta
            g.riquadro(sup, r, alfa=250 if sel else 215)
            if sel:
                pygame.draw.rect(sup, g.INCHIOSTRO, r, 2, border_radius=4)
                pygame.draw.rect(sup, g.VERMIGLIO, (r.x + 24, r.bottom - 7, r.w - 48, 3))
            cx, cy = r.centerx, r.y + int(r.h * 0.28)
            img = vignetta(m, int(r.h * 0.40), "inverno")
            sup.blit(img, img.get_rect(center=(cx, cy)))
            g.testo(sup, t("modo_" + m), 26, g.INCHIOSTRO, centro=(cx, r.y + int(r.h * 0.55)), tipo="titolo",
                    grassetto=True)
            g.testo(sup, t("modo_" + m + "_sotto"), 15, g.INK2, centro=(cx, r.y + int(r.h * 0.55) + 32))
            g.testo(sup, t("modo_" + m + "_spiega"), 15, g.INK2, sx=(r.x + 18, r.y + int(r.h * 0.55) + 54),
                    larghezza=r.w - 36)
        if getattr(self, "nota_sorgente", None):
            g.testo(sup, self.nota_sorgente[0], 15, g.INK2, sx=self.nota_sorgente[1])
        for k, et, r in self.radio:
            c = (r.x + 14, r.centery)
            pygame.draw.circle(sup, g.INCHIOSTRO, c, 10, 2)
            if k == self.sorgente:
                g.cerchio_aa(sup, g.VERMIGLIO, c, 6)
            g.testo(sup, et, 17, g.INCHIOSTRO, sx=(r.x + 32, r.centery - 12), grassetto=k == self.sorgente)
        # la spiegazione dei tasti serve solo per la prova senza casco
        spiega = ("sorgente_spiega" if self.sorgente in ("demo", "demo_casco") and self.scelta != "respiro"
                  or self.sorgente == "demo_casco" else "sorgente_spiega_resp" if self.scelta == "respiro" else None)
        if spiega:
            g.testo(sup, t(spiega), 15, g.INK2, sx=(48, 120 + int(self.h * 0.54) + 80), larghezza=self.w - 340)
        for p in self.pulsanti:
            p.disegna(sup)


class Preparazione(Schermata):
    TAPPA = "casco"

    """Montaggio, tipo di elettrodo per posizione, orecchio della pinza (formati condivisi con le altre app)."""

    def costruisci(self):
        imp, u = self.app.imp, self.app.utente
        self.mont = imp.montaggio()
        nomi = list(self.mont.values())
        self.ultimi = config.ultimi_elettrodi(imp, u, segnale.NOME_MONTAGGIO) or {}
        if not hasattr(self, "el"):
            self.el = config.elettrodi_di({"elettrodi": self.ultimi}, nomi)
            self.pinza = config.ultima_pinza(imp, u) or "sinistra"
        x0 = int(self.w * 0.52)
        self.pulsanti = []
        bw = min(270, (self.w - x0 - 48 - 16) // 2)
        for i, pos in enumerate(nomi):
            col, rig = divmod(i, 4)
            self.pulsanti.append(g.Pulsante((x0 + col * (bw + 16), 170 + rig * 52, bw, 42),
                                            f"{pos}: {t('tipo_' + self.el[pos])}",
                                            lambda p=pos: self.cambia(p), piccolo=True))
        for i, lato in enumerate(("sinistra", "destra")):
            self.pulsanti.append(g.Pulsante((x0 + i * 170, 430, 156, 42), t("orecchio_" + lato),
                                            lambda l=lato: self.imposta_pinza(l), piccolo=True,
                                            scelto=self.pinza == lato))
        self.pulsanti.append(g.Pulsante((self.w - 248, self.h - 68, 200, 48), t("avanti"), self.avanti, primario=True))
        self.pulsanti.append(self.indietro(Modalita))

    def cambia(self, pos):
        tipi = config.TIPI_ELETTRODO + (("tolto",) if pos in config.TOGLIBILI else ())
        self.el[pos] = tipi[(tipi.index(self.el[pos]) + 1) % len(tipi)] if self.el[pos] in tipi else tipi[0]
        self.costruisci()

    def imposta_pinza(self, lato):
        self.pinza = lato
        self.costruisci()

    def avanti(self):
        imp, u = self.app.imp, self.app.utente
        config.salva_elettrodi(imp, u, dict(self.el), segnale.NOME_MONTAGGIO)
        config.salva_pinza(imp, u, self.pinza)
        self.app.elettrodi, self.app.pinza = dict(self.el), self.pinza
        self.app.vai(Collega)

    def disegna(self, sup):
        self.sfondo(sup)
        self.titolo(sup, t("prep_titolo"))
        cx, cy = int(self.w * 0.25), int(self.h * 0.50)
        r = int(min(self.w * 0.16, self.h * 0.25))
        evid = segnale.POSTERIORI + (["Fz", "FCz"] if self.app.modalita == "lanterna" else [])
        g.schema_testa(sup, (cx, cy), r, self.mont, self.el, evidenzia=evid, comfort=segnale.COMFORT,
                       pinza=self.pinza)
        leg = t("prep_legenda_lanterna" if self.app.modalita == "lanterna" else "prep_legenda")
        g.testo(sup, leg, 14, g.INK2, sx=(cx - r, cy + r + 34), larghezza=2 * r + 60)
        x0 = int(self.w * 0.52)
        g.testo(sup, t("prep_tipi"), 17, g.INK2, sx=(x0, 136))
        g.testo(sup, t("prep_pinza"), 17, g.INK2, sx=(x0, 398))
        cambiati = self.ultimi and any(self.ultimi.get(k) not in (None, v) for k, v in self.el.items())
        yy = 486
        if cambiati:
            yy += g.testo(sup, t("prep_cambiati"), 15, g.ORO_TESTO, sx=(x0, yy), larghezza=self.w - x0 - 40) + 8
        tolti = [k for k, v in self.el.items() if v == "tolto"]
        if tolti:
            g.testo(sup, t("prep_tolti", e=", ".join(tolti)) + (" " + t("prep_tolti_af") if {"AF7", "AF8"} & set(tolti)
                                                                else ""), 15, g.INK2, sx=(x0, yy),
                    larghezza=self.w - x0 - 40)
        for p in self.pulsanti:
            p.disegna(sup)


class Collega(Schermata):
    TAPPA = "collega"

    def costruisci(self):
        self.pulsanti = [self.indietro(Preparazione)]
        self.th = None
        self.avvia()

    def avvia(self):
        imp = self.app.imp
        self.app.chiudi_sorgente()
        s = KnightBoard(self.app.montaggio_attivo(), imp["porta"], imp["guadagno"])
        self.app.sorgente = s
        self.th = Collegamento(s)
        self.th.start()
        self.pulsanti = [self.indietro(Preparazione)]

    def aggiorna(self, dt):
        if self.th and self.th.finito:
            if self.th.errore:
                if not any(p.etichetta == t("riprova") for p in self.pulsanti):
                    self.pulsanti.append(g.Pulsante((self.w - 248, self.h - 68, 200, 48), t("riprova"), self.avvia,
                                                    primario=True))
            else:
                self.app.vai(Contatto)

    def metti_pulsanti(self):
        self.pulsanti = [self.indietro(Preparazione)]

    def disegna(self, sup):
        self.sfondo(sup)
        self.titolo(sup, t("collegamento"))
        st = self.th.stato if self.th else None
        if self.th and self.th.errore:
            msg = t("err_collega", porta=self.app.imp["porta"], e=self.th.errore)
            if "brainflow" in self.th.errore:
                msg = t("err_brainflow", e=self.th.errore)
        elif isinstance(st, tuple) and st[0] == "canale":
            msg = t("accendo_canale", n=st[1], pos=st[2])
        elif isinstance(st, tuple):
            msg = t("tentativo", n=st[1], porta=self.app.imp["porta"])
        else:
            msg = t("collego", porta=self.app.imp["porta"])
        c = (self.w // 2, int(self.h * 0.42))
        errore = bool(self.th and self.th.errore)
        if not errore:
            a0 = (time.time() * 1.6) % (2 * math.pi)
            for k in range(26):                  # tratto di pennello che gira e sfuma: piu' spesso in testa
                a = a0 - k * 0.09
                p_ = (c[0] + 46 * math.cos(a), c[1] - 46 * math.sin(a))
                g.cerchio_aa(sup, g.mescola(g.INCHIOSTRO, g.CARTA, k / 26), p_, max(1, 5 - k // 6))
        L = min(720, self.w - 200)
        if errore:
            g.testo(sup, msg, 20, g.INK2, sx=((self.w - L) // 2, 170), larghezza=L)
        else:
            g.testo(sup, msg, 20, g.INK2, centro=(self.w // 2, c[1] + 100), larghezza=L)
        for p in self.pulsanti:
            p.disegna(sup)


class Contatto(Schermata):
    # elettrodi senza i quali il gioco non ha basi: un loro contatto cattivo ferma il "via libera"
    ESSENZIALI = {"temari": {"O1", "O2", "Pz"}, "lanterna": {"O1", "O2", "Pz", "Fz", "FCz"}}
    TAPPA = "contatto"

    musica = False
    """10 s fermi, poi 3 s denti stretti fra due bip: ampiezza, ronzio a 50 Hz, reazione della mascella.
    Il primo bip suona subito alla fine dei 10 s, insieme alla
    scritta "stringi adesso" e a un conto alla rovescia; la misura a denti stretti prende gli ultimi 2,5 s (il primo
    mezzo secondo e' il tempo di reazione). Il segnale grezzo del controllo si salva in ryokan-contatto per i casi
    dubbi. Se il ronzio e' alto quasi ovunque il messaggio indica le cause comuni (presa, pinza)."""

    def costruisci(self):
        self.fase = "pronto"
        self.t = 0.0
        self.righe, self.ok = None, False
        self.dettagli, self.altra_rete = False, False
        self.metti_pulsanti()

    def metti_pulsanti(self):
        self.pulsanti = [self.indietro(Preparazione)]
        if self.fase == "pronto":
            self.pulsanti.append(g.Pulsante((self.w - 248, self.h - 68, 200, 48), t("inizia"), self.inizia, primario=True))
        elif self.fase == "fatto":
            # se qualcosa non va, il pulsante principale e' Ripeti (prima si sistema, poi si continua)
            self.pulsanti.append(g.Pulsante((220, self.h - 68, 190, 44), t("dettagli") if not self.dettagli
                                            else t("mappa"), self.cambia_vista, piccolo=True))
            self.pulsanti.append(g.Pulsante((self.w - 500, self.h - 68, 190, 48), t("ripeti"), self.inizia,
                                            primario=not self.ok))
            self.pulsanti.append(g.Pulsante((self.w - 288, self.h - 68, 240, 48),
                                            t("continua") if self.ok else t("continua_comunque"), self.avanti,
                                            primario=self.ok))

    def cambia_vista(self):
        self.dettagli = not self.dettagli
        self.metti_pulsanti()

    def inizia(self):
        self.fase, self.t = "fermo", 0.0
        self.app.sorgente.leggi()
        self.metti_pulsanti()

    def aggiorna(self, dt):
        s = self.app.sorgente
        if s is None:
            return
        s.leggi()
        if self.fase in ("fermo", "attesa", "denti"):
            self.t += dt
        if self.fase == "fermo" and self.t >= 10:
            self.x, _ = s.ultimi(10)
            self.sat = s.saturazione(10)
            self.app.suoni.suona("acuto")               # il bip suona insieme alla scritta "stringi adesso"
            self.fase, self.t = "denti", 0.0
        elif self.fase == "denti" and self.t >= 3:
            self.app.suoni.suona("grave")
            xm, _ = s.ultimi(2.5)                       # senza il primo mezzo secondo (tempo di reazione)
            ok, righe, ident = segnale.esito_contatto(self.x, xm, self.sat, s.saturazione(2.5), s.fs, s.nomi,
                                                     simulazione=s.simulazione)
            self.ok, self.righe, self.identici = ok, righe, ident
            # conta come "da sistemare" solo un elettrodo che il gioco scelto usa davvero; gli altri restano una nota
            serve = self.ESSENZIALI.get(self.app.modalita, set())
            self.secondari = [r["posizione"] for r in righe if r["esito"] != "buono" and r["posizione"] not in serve]
            if not ok and not ident and all(r["esito"] == "buono" or r["posizione"] not in serve for r in righe):
                self.ok = True
            self.altra_rete = segnale.rete_altra(self.x, s.fs) and not s.simulazione
            alti = [r for r in righe if r["ronzio50_uV"] > segnale.SOGLIA_RONZIO_UV]
            self.ronzio_ovunque = len(alti) >= max(2, int(0.75 * len(righe)))
            self.app.contatti.append(righe)
            self.salva_grezzo(xm)
            self.fase = "fatto"
            self.metti_pulsanti()

    def salva_grezzo(self, xm):
        """Segnale del controllo (10 s fermi + 2,5 s denti, uV) e risultati, per capire i casi dubbi."""
        try:
            app, s = self.app, self.app.sorgente
            ora = datetime.now()
            c = salva.cartella(app.imp, app.utente, "ryokan-contatto", s.simulazione, ora)
            base = c / f"contatto_{ora:%H%M%S}"
            np.savetxt(f"{base}_fermo.csv", self.x.T, delimiter=",", fmt="%.4f", header=",".join(s.nomi), comments="")
            np.savetxt(f"{base}_denti.csv", xm.T, delimiter=",", fmt="%.4f", header=",".join(s.nomi), comments="")
            with open(f"{base}.json", "w", encoding="utf-8") as f:
                json.dump({"app": "ryokan-contatto", "utente": app.utente, "quando": ora.isoformat(timespec="seconds"),
                           "frequenza_campionamento": s.fs, "montaggio": s.nomi, "righe": self.righe,
                           "elettrodi": app.elettrodi, "pinza_orecchio": app.pinza,
                           "canali_identici": self.identici, "ronzio_ovunque": self.ronzio_ovunque},
                          f, ensure_ascii=False, indent=2, default=float)
        except Exception as e:
            self.app.errore_rapporto = str(e)

    def avanti(self):
        self.app.mascella = taratura.mascella_da_contatto(self.righe)
        # anche nel Respiro col casco: la taratura serve al rapporto EEG per riconoscere i disturbi
        self.app.vai(Taratura)

    def disegna_mappa(self, sup, y):
        """Testa vista dall'alto: elettrodo buono = cerchio verde con ✓, da sistemare = anello vermiglio con ✗
        (forma e colore insieme). A destra, per ogni elettrodo da sistemare, che cosa fare."""
        from .segnale import POSIZIONI_1020
        R = int(min((self.h - y - 110) * 0.42, self.w * 0.17))
        cx, cy = 60 + R + 30, y + 20 + R + 10
        g.schema_testa(sup, (cx, cy), R, {}, comfort=segnale.COMFORT, pinza=self.app.pinza)
        for rr in self.righe:
            pos = rr["posizione"]
            if pos not in POSIZIONI_1020:
                continue
            px, py = POSIZIONI_1020[pos]
            p = (int(cx + px * R * 0.88), int(cy - py * R * 0.88))
            buono = rr["esito"] == "buono"
            if buono:
                g.cerchio_aa(sup, g.VERDE_OK, p, 15)
                g.testo(sup, "✓", 16, g.BIANCO, centro=p, grassetto=True)
            else:                                       # oro: da controllare ma non serve al gioco scelto
                col = g.ORO_TESTO if pos in getattr(self, "secondari", []) else g.VERMIGLIO
                g.cerchio_aa(sup, g.BIANCO, p, 15)
                pygame.draw.circle(sup, col, p, 15, 4)
                g.testo(sup, "✗", 16, col, centro=p, grassetto=True)
            g.testo(sup, pos, 14, g.INCHIOSTRO, sx=(p[0] + 19, p[1] - 9), grassetto=True)
        x0 = cx + R + 70
        L = self.w - x0 - 50
        yy = y + 10
        titolo_ = (t("contatto_ok_gioco") if getattr(self, "secondari", []) else t("contatto_ok")) if self.ok \
            else t("contatto_da_sistemare")
        yy += g.testo(sup, titolo_, 22, g.INCHIOSTRO if self.ok else g.VERMIGLIO, sx=(x0, yy), larghezza=L,
                      tipo="titolo") + 14
        secondari = getattr(self, "secondari", [])
        gruppi = {}                     # stesso problema, stesso consiglio: una riga sola con tutti gli elettrodi
        for rr in self.righe:
            if rr["esito"] == "buono" or rr["posizione"] in secondari:
                continue
            gruppi.setdefault(rr["esito"], []).append(rr["posizione"])
        for esito, pos in gruppi.items():
            frase = t("azione_" + esito + ("_piu" if len(pos) > 1 else ""))
            yy += g.testo(sup, f"{', '.join(pos)}: {frase}", 16, g.INK2, sx=(x0, yy), larghezza=L) + 8
        n_male = sum(len(v) for v in gruppi.values())
        if n_male >= 3 and not getattr(self, "identici", False) and not getattr(self, "ronzio_ovunque", False):
            yy += g.testo(sup, t("contatto_molti_pinza"), 16, g.VERMIGLIO, sx=(x0, yy + 6), larghezza=L) + 10
        if secondari:
            yy += g.testo(sup, t("contatto_secondari", e=", ".join(secondari)), 15, g.GRIGIO, sx=(x0, yy + 6),
                          larghezza=L) + 12
        if getattr(self, "identici", False):
            yy += g.testo(sup, t("contatto_identici"), 16, g.VERMIGLIO, sx=(x0, yy + 6), larghezza=L) + 10
        elif getattr(self, "ronzio_ovunque", False):
            yy += g.testo(sup, t("contatto_ronzio_ovunque"), 16, g.VERMIGLIO, sx=(x0, yy + 6), larghezza=L) + 10
        if self.altra_rete:
            g.testo(sup, t("contatto_altra_rete", hz=60 if segnale.RETE_HZ == 50 else 50), 16, g.VERMIGLIO,
                    sx=(x0, yy + 6), larghezza=L)

    def disegna(self, sup):
        self.sfondo(sup)
        misura = self.fase in ("fermo", "denti")
        self.titolo(sup, t("contatto_titolo"))
        y = 150
        if self.fase == "pronto":
            L = min(760, self.w - 200)
            x0 = (self.w - L) // 2
            yy = 170
            for i, passo in enumerate(t("contatto_passi")):
                g.testo(sup, str(i + 1), 34, g.VERMIGLIO, sx=(x0, yy - 6), tipo="titolo")
                yy += max(56, g.testo(sup, passo, 21, g.INCHIOSTRO, sx=(x0 + 56, yy), larghezza=L - 56) + 30)
            if getattr(self, "_rete", None) is None:
                self._rete = (alimentatore_collegato(),)
            if self._rete[0]:
                g.testo(sup, t("contatto_alimentatore"), 19, g.ORO_TESTO, sx=(x0 + 56, yy + 4), larghezza=L - 56,
                        grassetto=True)
        elif self.fase == "fermo":
            # durante la misura niente da leggere: un punto fermo su cui posare lo sguardo e un anello che si chiude
            c = (self.w // 2, self.h // 2)
            pygame.draw.circle(sup, (214, 206, 192), c, 46, 3)
            frazione = min(1.0, self.t / 10.0)
            if frazione > 0:
                rett = pygame.Rect(c[0] - 46, c[1] - 46, 92, 92)
                pygame.draw.arc(sup, g.INK2, rett, math.pi / 2 - 2 * math.pi * frazione, math.pi / 2, 3)
            g.cerchio_aa(sup, g.INCHIOSTRO, c, 6)
        elif self.fase == "denti":
            g.testo(sup, t("contatto_denti"), 30, g.VERMIGLIO, sx=(60, y), tipo="titolo", grassetto=True)
            g.testo(sup, str(max(1, 3 - int(self.t))), 64, g.VERMIGLIO, sx=(60, y + 60), tipo="titolo")
        elif self.righe and not self.dettagli:
            self.disegna_mappa(sup, y)
        elif self.righe:
            cols = [("posizione", 60), ("segnale_uV", 200), ("ronzio50_uV", 340), ("mascella_x", 480), ("esito", 620)]
            for k, x in cols:
                g.testo(sup, t("col_" + k), 15, g.GRIGIO, sx=(x, y))
            for i, r in enumerate(self.righe):
                yy = y + 30 + i * 30
                for k, x in cols:
                    v = r[k]
                    if k == "esito":
                        g.testo(sup, t("esito_" + v), 16, g.VERDE_OK if v == "buono" else g.VERMIGLIO, sx=(x, yy))
                    else:
                        g.testo(sup, str(v), 16, g.INCHIOSTRO, sx=(x, yy), grassetto=k == "posizione")
            yy = y + 40 + len(self.righe) * 30
            g.testo(sup, t("contatto_ok") if self.ok else t("contatto_no"), 17, g.INK2, sx=(60, yy),
                    larghezza=self.w - 140)
            if getattr(self, "identici", False):
                g.testo(sup, t("contatto_identici"), 17, g.VERMIGLIO, sx=(60, yy + 50), larghezza=self.w - 140)
            elif getattr(self, "ronzio_ovunque", False):
                g.testo(sup, t("contatto_ronzio_ovunque"), 17, g.VERMIGLIO, sx=(60, yy + 50), larghezza=self.w - 140)
        for p in self.pulsanti:
            p.disegna(sup)


class Taratura(Schermata):
    TAPPA = "taratura"

    musica = False
    """Taratura degli artefatti del giorno (breve, completa o saltata), condivisa con le altre app.
    Si giudica da sola: ogni passo si controlla appena finisce; se il gesto non si vede o il
    riposo e' agitato lo schermo dice perche' e come rifarlo, e il passo si puo' ripetere (taratura.MAX_TENTATIVI).
    Alla fine un riassunto in parole semplici dice cosa vale oggi e cosa fara' il gioco, senza bisogno di leggere
    i numeri. Nella dimostrazione il tasto N fa "dimenticare" i gesti, per vedere le ripetizioni."""
    SEGNI = {"ok": ("✓", g.VERDE_OK), "nota": ("!", g.ORO_TESTO), "no": ("✗", g.VERMIGLIO)}

    def costruisci(self):
        imp, u = self.app.imp, self.app.utente
        sim = self.app.sorgente.simulazione
        self.oggi = taratura.di_oggi(imp, u, segnale.NOME_MONTAGGIO, sim, nomi=self.app.sorgente.nomi)
        self.cons = taratura.consiglio(imp, u, segnale.NOME_MONTAGGIO, self.app.elettrodi, sim)
        self.stato = "domanda_oggi" if self.oggi else "scelta"
        self.rec, self.esito, self.ultimo = None, None, None
        self.metti_pulsanti()

    def metti_pulsanti(self):
        w, h = self.w, self.h
        if self.stato == "passo":
            self.pulsanti = [g.Pulsante((48, h - 68, 150, 44), t("annulla"), self.annulla)]
            return
        if self.stato == "esito":
            nuovo = self.tentativi[self.passi[self.i]["nome"]] < taratura.MAX_TENTATIVI
            self.pulsanti = [g.Pulsante((48, h - 68, 150, 44), t("annulla"), self.annulla)]
            if nuovo:
                self.pulsanti += [g.Pulsante((w - 520, h - 68, 250, 48), t("tar_ripeti"), self.ripeti, primario=True),
                                  g.Pulsante((w - 254, h - 68, 206, 48), t("tar_avanti_cosi"), self.prossimo)]
            else:
                self.pulsanti.append(g.Pulsante((w - 254, h - 68, 206, 48), t("avanti"), self.prossimo, primario=True))
            return
        self.pulsanti = [self.indietro(Contatto)]
        if self.stato == "domanda_oggi":
            x0 = w // 2 - 340
            self.pulsanti += [g.Pulsante((x0, int(h * 0.46), 330, 48), t("tar_si_rimesso"), lambda: self.vai_scelta()),
                              g.Pulsante((x0 + 350, int(h * 0.46), 330, 48), t("tar_no_usa"), self.usa_oggi,
                                         primario=True)]
        elif self.stato == "scelta":
            x0 = w // 2 - 390
            for i, v in enumerate(("breve", "completa")):
                self.pulsanti.append(g.Pulsante((x0 + i * 300, int(h * 0.46), 280, 50), t("tar_" + v),
                                                lambda v=v: self.avvia(v), primario=v == self.cons[0]))
            self.pulsanti.append(g.Pulsante((x0 + 600, int(h * 0.46), 180, 50), t("tar_salta"), self.salta))
        elif self.stato == "fatto":
            self.pulsanti.append(g.Pulsante((w - 248, h - 68, 200, 48), t("avanti"), self.avanti, primario=True))
            if self.rec and taratura.giudizio(self.rec)[0] != "pronto":
                self.pulsanti.append(g.Pulsante((w - 520, h - 68, 256, 48), t("tar_rifai"),
                                                lambda: self.avvia(self.versione)))

    def vai_scelta(self):
        self.stato = "scelta"
        self.metti_pulsanti()

    def usa_oggi(self):
        self.app.soglie_artefatti = self.oggi["soglie"]
        self.app.info_taratura = {"versione": self.oggi["versione"], "quando": self.oggi["quando"],
                                  "file": self.oggi.get("file"), "riusata": True}
        self.app.vai(self.app.schermata_gioco())

    def salta(self):
        self.app.soglie_artefatti = None
        self.app.info_taratura = {"saltata": True}
        self.app.vai(self.app.schermata_gioco())

    def avvia(self, versione):
        self.versione = versione
        self.passi = taratura.piano(versione, con_denti=not self.app.mascella)
        self.i = 0
        self.tentativi = {p["nome"]: 0 for p in self.passi}
        self.esiti, self.scartati = {}, []
        self.esito, self.ultimo, self.rec = None, None, None
        self.app.sorgente.inizia_registrazione()
        self.stato, self.attesa, self.controllo = "passo", True, False
        self.metti_pulsanti()

    def annulla(self):
        s = self.app.sorgente
        s.segna(99, taratura.MARCATORI[99])
        s.termina_registrazione()
        self.stato = "scelta"
        self.metti_pulsanti()

    def campioni(self):
        return sum(x.shape[1] for x in self.app.sorgente.registrati)

    def inizia_passo(self):
        self.attesa, self.controllo, self.t, self.ev_i = False, False, 0.0, 0
        self.da = self.campioni()
        self.tentativi[self.passi[self.i]["nome"]] += 1

    def evento(self, ev):
        if ev.type == pygame.KEYDOWN:
            if self.stato == "passo" and self.attesa and ev.key == pygame.K_SPACE:
                self.inizia_passo()
                return True
            if self.stato == "esito" and ev.key == pygame.K_SPACE:
                self.prossimo()
                return True
            if (self.stato == "esito" and ev.key == pygame.K_r
                    and self.tentativi[self.passi[self.i]["nome"]] < taratura.MAX_TENTATIVI):
                self.ripeti()
                return True
            if ev.key == pygame.K_n and isinstance(self.app.sorgente, Dimostrazione):
                self.app.sorgente.pigro = not self.app.sorgente.pigro
                return True
        return super().evento(ev)

    def leggi_dati(self):
        s = self.app.sorgente
        if not s.registrati:
            return None
        dati = np.concatenate(s.registrati, axis=1)
        eeg = dati[s.righe_eeg] / s.fattore
        gyro = segnale.giroscopio_gradi(dati[[14, 15, 16]])
        return dati, eeg, gyro

    def controlla(self):
        """Giudica il passo appena finito con i dati registrati finora (senza i tentativi scartati)."""
        s = self.app.sorgente
        nome = self.passi[self.i]["nome"]
        if nome == "riposo_finale":
            return {"esito": "ok", "motivi": [], "elettrodi": []}
        try:
            dati, eeg, gyro = self.leggi_dati()
            marc = taratura.filtra_marcatori(dati[21], self.scartati)
            risp = taratura.risposte(eeg, gyro, marc, s.fs, s.nomi)
            return taratura.esito_passo(risp, nome, s.nomi)
        except Exception as e:
            print("controllo del passo non riuscito:", e)
            return None

    def buono(self, es):
        return es is None or es["esito"] in ("ok", "bene")

    def aggiorna(self, dt):
        s = self.app.sorgente
        s.leggi()
        if self.stato != "passo" or self.attesa:
            return
        self.t += dt
        p = self.passi[self.i]
        while self.ev_i < len(p["eventi"]) and self.t >= p["eventi"][self.ev_i][0]:
            _, cod, suono = p["eventi"][self.ev_i]
            if cod is not None:
                s.segna(cod, taratura.MARCATORI.get(cod, str(cod)))
            if suono:
                self.app.suoni.suona(suono)
            self.ev_i += 1
        if self.t >= p["durata_s"]:
            self.controllo = True
        if self.t >= p["durata_s"] + 1.0:      # un secondo in piu': l'ultimo marcatore arriva con un po' di ritardo
            self.a = self.campioni()
            self.esito = self.controlla()
            self.esiti[p["nome"]] = self.esito
            if self.buono(self.esito):
                self.prossimo()
            else:
                self.stato = "esito"
                self.metti_pulsanti()

    def ripeti(self):
        self.scartati.append((self.da, self.a))
        self.app.sorgente.segna(taratura.RIPETIZIONE, taratura.MARCATORI[taratura.RIPETIZIONE])
        self.stato, self.attesa, self.controllo = "passo", True, False
        self.ultimo = None
        self.metti_pulsanti()

    def prossimo(self):
        self.ultimo = (self.passi[self.i]["nome"], self.esito)
        self.i += 1
        if self.i >= len(self.passi):
            self.concludi()
        else:
            self.stato, self.attesa, self.controllo = "passo", True, False
            self.metti_pulsanti()

    def concludi(self):
        s = self.app.sorgente
        dati = s.termina_registrazione()
        imp, u = self.app.imp, self.app.utente
        quando = datetime.now()
        self.rec = None
        esiti = {k: v for k, v in self.esiti.items() if v is not None}
        try:
            eeg = dati[s.righe_eeg] / s.fattore
            gyro = segnale.giroscopio_gradi(dati[[14, 15, 16]])
            self.rec = taratura.analizza(imp, u, eeg, gyro, dati[21], s.fs, s.nomi, segnale.NOME_MONTAGGIO,
                                         self.versione, self.app.mascella, self.app.elettrodi, s.simulazione,
                                         esiti=esiti, scartati=self.scartati)
        except Exception as e:
            self.errore = str(e)
        if self.rec:
            meta = {"app": "prova-artefatti", "gioco": "Ryokan", "utente": u, **s.meta(), "marcatori": s.marcatori,
                    "elettrodi": self.app.elettrodi, "pinza_orecchio": self.app.pinza, "montaggio_nome": segnale.NOME_MONTAGGIO}
            taratura.salva(imp, u, segnale.NOME_MONTAGGIO, quando, dati, meta, self.rec, s.simulazione)
            taratura.registra(imp, u, self.rec, s.simulazione)
            self.app.soglie_artefatti = self.rec["soglie"]
            self.app.info_taratura = {"versione": self.versione, "quando": self.rec["quando"], "file": self.rec["file"]}
        else:
            self.app.soglie_artefatti = self.oggi["soglie"] if self.oggi else None
            self.app.info_taratura = {"saltata": True, "errore": True}
        self.stato = "fatto"
        self.metti_pulsanti()

    def avanti(self):
        self.app.vai(self.app.schermata_gioco())

    # ---------------------------------------------------------------- testi del giudizio
    def frase_esito(self, nome, es):
        """(segno, frase) per il passo appena controllato."""
        if es is None:
            return "nota", t("es_non_controllato")
        if nome.startswith("riposo"):
            if es["esito"] == "ok":
                return "ok", t("es_riposo_ok")
            if es["esito"] == "poco":
                return "no", t("es_riposo_poco")
            return "no", t("es_riposo_agitato", p=round(100 * es.get("quota", 0)))
        g_ = t("gesto_" + nome)
        g_ = g_[:1].upper() + g_[1:]
        if es["esito"] == "bene":
            return "ok", t("es_bene", gesto=g_, k=es["visti"], n=es["totale"])
        if es["esito"] == "debole":
            return "nota", t("es_debole", gesto=g_, k=es["visti"], n=es["totale"])
        if es.get("totale"):
            return "no", t("es_non_visto_n", gesto=g_, k=es.get("visti", 0), n=es["totale"])
        return "no", t("es_non_visto", gesto=g_)

    def consigli(self, nome, es):
        """Cosa fare per rifarlo meglio: consigli del gesto, del motivo e degli elettrodi."""
        out = []
        if nome.startswith("riposo"):
            for m in es.get("motivi", []) if es else []:
                out.append(t("cons_riposo_" + m))
            if not out:
                out.append(t("cons_riposo_muscoli"))
            for e, motivo in (es or {}).get("elettrodi", []):
                out.append(t("giu_el_" + motivo, e=e))
        else:
            out.append(t("cons_" + nome))
            if es and es.get("elettrodo"):
                out.append(t("giu_el_ammicca", e=es["elettrodo"]))
        return out

    def disegna(self, sup):
        self.sfondo(sup)
        self.titolo(sup, t("tar_titolo"))
        x, y, L = 60, 150, self.w - 140
        if self.stato == "domanda_oggi":
            q = self.oggi["quando"][11:16]
            g.testo(sup, t("tar_oggi", ora=q, v=self.oggi["versione"]), 21, g.INCHIOSTRO,
                    centro=(self.w // 2, int(self.h * 0.32)), larghezza=min(760, L))
        elif self.stato == "scelta":
            g.testo(sup, t("tar_domanda"), 24, g.INCHIOSTRO, centro=(self.w // 2, int(self.h * 0.30)), tipo="titolo")
            g.testo(sup, t("tar_consiglio", v=t("tar_" + self.cons[0]), motivo=t(self.cons[1], g=self.cons[2])), 18,
                    g.INK2, centro=(self.w // 2, int(self.h * 0.36)), larghezza=min(760, L))
        elif self.stato == "passo":
            p = self.passi[self.i]
            y = 110
            if self.ultimo:
                segno, frase = self.frase_esito(*self.ultimo)
                simb, col = self.SEGNI[segno]
                g.testo(sup, f"{simb}  {frase}", 17, col, sx=(x, y), larghezza=L)
            y += 36
            rip = self.tentativi[p["nome"]] - (0 if self.attesa else 1)
            extra = "   " + t("tar_tentativo", k=rip + 1) if rip else ""
            g.testo(sup, f"{self.i + 1} / {len(self.passi)}{extra}", 16, g.GRIGIO, sx=(x, y))
            y += 30
            y += g.testo(sup, t("tar_" + p["nome"]), 26, g.INCHIOSTRO, sx=(x, y), larghezza=L, tipo="titolo") + 12
            if self.attesa:
                if rip:
                    for c in self.consigli(p["nome"], self.esiti.get(p["nome"])):
                        y += g.testo(sup, "• " + c, 16, g.INK2, sx=(x, y), larghezza=L) + 4
                g.testo(sup, t("spazio_pronto"), 20, g.INCHIOSTRO, sx=(x, y + 16))
            elif self.controllo:
                g.testo(sup, t("tar_controllo"), 18, g.INK2, sx=(x, y + 30))
            else:
                fr = min(1, self.t / p["durata_s"])
                pygame.draw.rect(sup, g.CARTA2, (x, y + 30, L, 8), border_radius=4)
                pygame.draw.rect(sup, g.INCHIOSTRO, (x, y + 30, L * fr, 8), border_radius=4)
                g.testo(sup, t("tar_bip"), 17, g.INK2, sx=(x, y + 56), larghezza=L)
        elif self.stato == "esito":
            p = self.passi[self.i]
            segno, frase = self.frase_esito(p["nome"], self.esito)
            simb, col = self.SEGNI[segno]
            y = 120
            y += g.testo(sup, f"{simb}  {frase}", 22, col, sx=(x, y), larghezza=L, grassetto=True) + 18
            y += g.testo(sup, t("tar_come_rifare"), 17, g.INCHIOSTRO, sx=(x, y), grassetto=True) + 8
            for c in self.consigli(p["nome"], self.esito):
                y += g.testo(sup, "• " + c, 16, g.INK2, sx=(x, y), larghezza=L) + 4
            y += 14
            if self.tentativi[p["nome"]] < taratura.MAX_TENTATIVI:
                g.testo(sup, t("tar_scegli_ripeti"), 16, g.GRIGIO, sx=(x, y), larghezza=L)
            else:
                g.testo(sup, t("tar_basta_tentativi"), 16, g.INK2, sx=(x, y), larghezza=L)
        elif self.stato == "fatto":
            if self.rec:
                verdetto, righe = taratura.giudizio(self.rec)
                y = 108
                y += g.testo(sup, t("giu_" + verdetto), 22, g.INCHIOSTRO, sx=(x, y), larghezza=L, tipo="titolo") + 14
                dim = 16 if self.h >= 640 else 15
                for segno, chiave, val in righe:
                    if y > self.h - 110:
                        break
                    simb, col = self.SEGNI[segno]
                    v = dict(val)
                    if "gesto" in v:
                        v["gesto"] = t("gesto_" + v["gesto"])
                        v["gesto"] = v["gesto"][:1].upper() + v["gesto"][1:]
                    if "gesti" in v:
                        v["gesti"] = taratura.elenco_gesti(v["gesti"])
                    g.testo(sup, simb, dim + 2, col, sx=(x, y - 1), grassetto=True)
                    y += g.testo(sup, t(chiave, **v), dim, g.INK2, sx=(x + 28, y), larghezza=L - 28) + 6
                if y <= self.h - 110:
                    g.testo(sup, t("giu_cosa_fa_" + verdetto), dim, g.GRIGIO, sx=(x, y + 8), larghezza=L)
            else:
                g.testo(sup, t("tar_fallita"), 19, g.VERMIGLIO, sx=(x, y), larghezza=L)
        if isinstance(self.app.sorgente, Dimostrazione) and self.stato in ("passo", "esito"):
            msg = t("tar_demo_pigro") if self.app.sorgente.pigro else t("tar_demo_tasti")
            g.testo(sup, msg, 15, g.ORO_TESTO, sx=(220, self.h - 54))
        for p in self.pulsanti:
            p.disegna(sup)


class Gioco(Schermata):
    ANNULLA_S = 6.0                     # secondi per annullare lo scarto di una partita
    RIVEDI_PASSO = 0.6                  # nella pausa: un punto ricamato o una campanella ogni 0,6 s

    musica = False
    def costruisci(self):
        app = self.app
        imp = app.imp
        self.stagione = config.stagione()
        self.pr = config.progressi(imp, app.utente)
        onesta = app.prendi_onesta() if app.onesta_prossima else None
        self.partita = Partita(app.sorgente, app.modalita, imp, app.soglie_artefatti, onesta)
        # pesi personali della Lanterna: le risposte delle prove passate, separate fra segnale vero e simulato
        self.partita.storia_risposte = [r for r in self.pr.get("lanterna_risposte", [])
                                        if bool(r.get("simulazione")) == bool(getattr(app.sorgente, "simulazione", False))]
        self.conferma = False
        self.salvataggio = None
        a = self.area()
        if app.modalita == "temari":
            self.scena = scene.ScenaTemari(a, self.stagione, self.pr, config.SECONDI_PER_PUNTO, config.PUNTI_PER_PALLA)
        else:
            self.scena = scene.ScenaLanterna(a, self.stagione)
        self._ripresa = 0
        app.suoni.ambiente(self.stagione)
        self.pulsanti = []
        self.demo = isinstance(app.sorgente, Dimostrazione)
        self.voto = None                # "prima" o "dopo" mentre si chiede il voto (calma o concentrazione, 0-10)
        self.voto_prima = self.voto_dopo = None
        self._voto_dopo_chiesto = False
        # compito mentale: [0] per la prova, poi uno nuovo per ogni ripresa
        self.compiti = serie_compiti(imp, self.partita.n_manche + 1)
        self.voce, self.voce_quando = (None, 0), None     # (ripresa, indice della voce) e ora dell'ultimo cambio
        self.metti_durata()

    RIPRESE_CONSIGLIATE, MINUTI_CONSIGLIATI = 3, 2.0

    # ---------------------------------------------------------------- voto prima e dopo
    def chiedi_voto(self, quando):
        """Come nel Respiro: un numero da 0 a 10 prima e dopo la partita (Temari: calma; Lanterna: facilita' a
        restare sul compito). Si puo' saltare; dopo la partita c'e' anche l'uscita senza salvare."""
        self.voto = quando
        w, h = self.w, self.h
        L, sp = 64, 10
        x0 = (w - (11 * L + 10 * sp)) / 2
        self.pulsanti = [g.Pulsante((x0 + i * (L + sp), h * 0.52, L, 56), str(i), lambda i=i: self.voto_preso(i),
                                    primario=False) for i in range(11)]
        self.pulsanti.append(g.Pulsante((w / 2 - 60, h * 0.52 + 110, 120, 36), t("voto_salta"),
                                        lambda: self.voto_preso(None), piccolo=True))
        if quando == "dopo":
            self.pulsanti.append(g.Pulsante((48, h - 68, 280, 44), t("resp_scarta"), self.esci_senza_salvare))
        else:
            self.pulsanti.append(g.Pulsante((48, h - 68, 150, 44), t("indietro"), self.voto_indietro))

    def voto_preso(self, v):
        quando, self.voto = self.voto, None
        self.pulsanti = []
        if quando == "prima":
            self.voto_prima = v
            self.partita.inizia()
        else:
            self.voto_dopo = v
            self.salvataggio = "in corso"
            threading.Thread(target=self.salva, daemon=True).start()

    def voto_indietro(self):
        self.voto = None
        self.metti_durata()

    def esci_senza_salvare(self):
        self.voto = None
        self.app.suoni.ferma_tutto()
        self.app.vai(Modalita)

    def metti_durata(self):
        """Prima di cominciare: pulsanti per il numero e la lunghezza delle riprese (salvati nelle impostazioni)."""
        w, h = self.w, self.h
        self.fascia_durata = pygame.Rect(w // 2 - 420, h - 82, 840, 60)
        y = h - 72
        xa, xb = w // 2 - 400 + 200, w // 2 + 20 + 230
        self.pulsanti = [g.Pulsante((xa, y, 40, 40), "−", lambda: self.cambia_durata(-1, 0), piccolo=True),
                         g.Pulsante((xa + 120, y, 40, 40), "+", lambda: self.cambia_durata(1, 0), piccolo=True),
                         g.Pulsante((xb, y, 40, 40), "−", lambda: self.cambia_durata(0, -0.5), piccolo=True),
                         g.Pulsante((xb + 120, y, 40, 40), "+", lambda: self.cambia_durata(0, 0.5), piccolo=True)]
        self.b_inizia = g.Pulsante((0, 0, 200, 46), t("spazio_inizia"), lambda: self.chiedi_voto("prima"), primario=True)
        self.pulsanti.append(self.b_inizia)
        self.posti_durata = ((w // 2 - 400, xa + 80), (w // 2 + 20, xb + 80))

    def cambia_durata(self, dn, dm):
        imp, p = self.app.imp, self.partita
        if p.fase != "pronto":
            return
        imp["manche"] = int(np.clip(int(imp["manche"]) + dn, 1, 8))
        imp["manche_minuti"] = float(np.clip(float(imp["manche_minuti"]) + dm, 1.0, 10.0))
        imp.salva()
        p.n_manche, p.manche_s = int(imp["manche"]), float(imp["manche_minuti"]) * 60
        self.compiti = serie_compiti(imp, p.n_manche + 1)

    def promemoria(self):
        """Promemoria del compito in corso, con la voce del minuto (lettera, categoria o numero)."""
        p = self.partita
        c = self.compito()
        if p.fase != "manche":
            return c[2]
        return voce_compito(c, p.tempo_fase())[1]

    def segui_voce(self):
        p = self.partita
        if self.app.modalita != "lanterna" or p.fase != "manche":
            return
        i, breve = voce_compito(self.compito(), p.tempo_fase())
        if self.voce[0] != p.manche:
            self.voce = (p.manche, i)
        elif i != self.voce[1]:
            self.voce, self.voce_quando = (p.manche, i), time.monotonic()
            self.app.sorgente.segna(MARC_CAMBIO, f"cambio compito: {breve}")
            self.app.suoni.suona("grave", 0.35)

    def compito(self):
        """Compito in corso o del prossimo passo (prova del compito, poi riprese)."""
        p = self.partita
        k = p.manche + (1 if p.fase == "pausa" else 0) if p.fase in ("manche", "pausa") else 0
        return self.compiti[min(k, len(self.compiti) - 1)]

    def area(self):
        return pygame.Rect(0, 56, self.w, self.h - 56)

    # ---------------------------------------------------------------- segnale interrotto
    STALLO_S = 4.0                      # secondi senza dati dalla scheda prima di fermare la ripresa

    def controlla_segnale(self, p):
        """Se la scheda smette di mandare dati (cavo staccato, scheda spenta) la ripresa si ferma con un aiuto
        invece di continuare a vuoto; quando i dati tornano riparte da dove era. R prova a ricollegare la scheda.
        Restituisce True mentre la partita e' ferma."""
        s = self.app.sorgente
        if s is None or getattr(s, "simulazione", True) or p.fase not in ("manche", "riposo", "compito"):
            return False
        ora = time.monotonic()
        ultimo = getattr(s, "t_ultimo_dato", ora)
        if not getattr(self, "interrotta", False):
            s.leggi()
            if ora - getattr(s, "t_ultimo_dato", ora) > self.STALLO_S:
                self.interrotta, self._t_interr = True, getattr(s, "t_ultimo_dato", ora)   # dall'ultimo dato
                self.interruzioni = getattr(self, "interruzioni", []) + [{"fase": p.fase, "ripresa": p.manche}]
                self.app.suoni.ferma_tono()
                return True
            return False
        try:
            s.leggi()
        except Exception:
            pass
        ultimo = getattr(s, "t_ultimo_dato", ultimo)
        if ora - ultimo < 1.0 and not getattr(self, "_ricollego", False):
            p.t_fase += ora - self._t_interr          # il tempo senza segnale non conta nella ripresa
            self.interruzioni[-1]["secondi"] = round(ora - self._t_interr, 1)
            self.interrotta = False
            return False
        return True

    def ricollega(self):
        """Chiude e riapre la sessione della scheda in un thread, senza bloccare la finestra."""
        if getattr(self, "_ricollego", False):
            return
        self._ricollego = True
        s = self.app.sorgente

        def lavoro():
            try:
                s.chiudi()
                s.collega()
            except Exception as e:
                self._errore_ricollego = str(e)[:120]
            finally:
                self._ricollego = False
        threading.Thread(target=lavoro, daemon=True).start()

    # ---------------------------------------------------------------- la pausa come momento di premio
    def rivedi_aggiorna(self, p):
        """All'inizio della pausa si rivede, con calma, quello che si e' guadagnato nella ripresa appena finita:
        i punti ricamati sulla temari, uno alla volta, o le campanelle della lanterna, in fila con le loro note.
        La misura e' ferma e gli occhi sono liberi; si mostra solo cio' che c'e' stato davvero."""
        prima = getattr(self, "_fase_prec", None)
        self._fase_prec = p.fase
        if p.fase == "manche" and prima != "manche":
            self._nuovi_inizio = getattr(self.scena, "nuovi_punti", 0)
        if p.fase == "pausa" and prima == "manche":
            if self.app.modalita == "temari":
                n = self.scena.nuovi_punti - getattr(self, "_nuovi_inizio", self.scena.nuovi_punti)
            else:
                n = min(self.scena.tappe, self.scena.TAPPE)
            self.rivedi = {"t0": time.monotonic(), "n": int(n), "k": 0} if n > 0 else None
        r = getattr(self, "rivedi", None)
        if r is None or p.fase != "pausa":
            return
        k = int((time.monotonic() - r["t0"]) / self.RIVEDI_PASSO)
        while r["k"] < min(k, r["n"]):
            r["k"] += 1
            if self.app.modalita == "temari":
                self.app.suoni.nota(3, 0.5)
            else:
                self.app.suoni.nota(r["k"] - 1, 0.8)
                self.app.suoni.suona("campana", 0.25)
        if k > r["n"] + 2:                              # un attimo fermi sul risultato, poi il riquadro della pausa
            self.rivedi = None

    def rivedi_disegna(self, sup, w, h):
        r = self.rivedi
        velo = pygame.Surface((w, h - 56), pygame.SRCALPHA)
        velo.fill((241, 234, 219, 150))
        sup.blit(velo, (0, 56))
        if self.app.modalita == "temari":
            sc = self.scena
            fine = sc.punti_correnti()
            punti = max(0, fine - r["n"] + r["k"])
            if not hasattr(self, "_temari_grande") or self._temari_grande.tav is not sc.temari.tav:
                self._temari_grande = g.Temari(int(h * 0.22), 0, punti, sc.ppp)
                self._temari_grande.tav = sc.temari.tav
            self._temari_grande.imposta(punti)
            img = self._temari_grande.immagine()
            sup.blit(img, img.get_rect(center=(w / 2, h * 0.50)))
            g.testo(sup, t("rivedi_punti", n=r["k"]), 20, g.INK2, centro=(w / 2, h * 0.50 + img.get_height() / 2 + 34),
                    tipo="titolo")
        else:
            tot = self.scena.TAPPE
            passo_x = min(90, w * 0.08)
            x0 = w / 2 - passo_x * (tot - 1) / 2
            for i in range(tot):
                acceso = i < r["k"]
                c = (x0 + i * passo_x, h * 0.27)
                if acceso:
                    alone = pygame.Surface((80, 80), pygame.SRCALPHA)
                    pygame.draw.circle(alone, (255, 206, 120, 120), (40, 40), 34)
                    sup.blit(g.sfocato(alone, 6), (c[0] - 40, c[1] - 40))
                g.cerchio_aa(sup, g.ORO if acceso else (200, 192, 178), c, 18)
            g.testo(sup, t("rivedi_campanelle", n=r["k"]), 20, g.INK2, centro=(w / 2, h * 0.27 + 60), tipo="titolo")

    def evento(self, ev):
        p = self.partita
        if self.voto is not None:
            if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
                if self.voto == "prima":
                    self.voto_indietro()
                else:
                    self.voto_preso(None)       # Esc: salva senza voto; per non salvare c'e' il pulsante
                return True
            if ev.type == pygame.QUIT:
                return False
            return super().evento(ev)
        if p.fase == "pronto" and not self.conferma and super().evento(ev):
            return True
        if ev.type == pygame.KEYDOWN:
            if self.conferma:
                if ev.key in (pygame.K_s, pygame.K_y):
                    self.conferma = False
                    p.termina(interrotta=True)
                elif ev.key == pygame.K_x:
                    self.conferma = False
                    p.termina(interrotta=True)
                    self.scarta = True
                    self._t_scarta = time.monotonic()     # per qualche secondo lo scarto si puo' annullare
                else:
                    self.conferma = False
                    # si riprende: il tempo passato nella conferma non conta nella ripresa
                    p.t_fase += time.monotonic() - getattr(self, "_t_conferma", time.monotonic())
                return True
            if getattr(self, "interrotta", False):
                if ev.key == pygame.K_r:
                    self.ricollega()
                    return True
                if ev.key != pygame.K_ESCAPE:
                    return True
            if getattr(self, "scarta", False) and p.fase == "finito":
                if ev.key == pygame.K_z:                # ripensamento: la partita si salva come le altre
                    self.scarta = False
                elif ev.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_ESCAPE):
                    self._t_scarta = 0.0                # conferma subito lo scarto
                return True
            if ev.key == pygame.K_ESCAPE:
                self.conferma = True
                self._t_conferma = time.monotonic()
                return True
            if ev.key == pygame.K_SPACE:
                if p.fase == "pausa" and getattr(self, "rivedi", None):
                    self.rivedi = None                  # salta il rivedere e mostra il riquadro della pausa
                    return True
                if p.fase == "pronto":
                    self.chiedi_voto("prima")
                elif p.fase in ("pausa", "istruzioni"):
                    p.continua()
                return True
        if ev.type == pygame.QUIT:
            self.conferma = True
            return True
        return False

    def aggiorna(self, dt):
        p = self.partita
        if self.demo:
            k = pygame.key.get_pressed()
            self.app.sorgente.rilassamento = 0.95 if k[pygame.K_r] else (0.05 if k[pygame.K_f] else 0.45)
            self.app.sorgente.sonno = 1.0 if k[pygame.K_s] else 0.0
        if p.fase == "finito":
            if self.salvataggio is None:
                self.app.suoni.ferma_tono()
                self.salvataggio = "in corso"
                if getattr(self, "scarta", False):
                    if time.monotonic() - getattr(self, "_t_scarta", 0.0) < self.ANNULLA_S:
                        self.salvataggio = None         # si aspetta: Z annulla lo scarto
                        return
                    self.app.suoni.ferma_tutto()
                    self.app.vai(Modalita)
                    return
                if not self._voto_dopo_chiesto:
                    self._voto_dopo_chiesto = True
                    self.salvataggio = "voto"
                    self.chiedi_voto("dopo")
                    return
                threading.Thread(target=self.salva, daemon=True).start()
            return
        if self.conferma and p.fase in ("manche", "riposo", "compito"):
            p.sc.leggi()                # la registrazione continua, ma la partita e' ferma finche' non si sceglie
            return
        if self.controlla_segnale(p):
            return
        p.tick()
        self.segui_voce()
        self.rivedi_aggiorna(p)
        if p.fase == "manche" and not self.conferma:
            if self.app.modalita == "lanterna":
                if p.manche != self._ripresa:                   # nuova ripresa: i progressi ripartono
                    self._ripresa = p.manche
                    self.scena.nuova_ripresa()
                self.scena.passo(p.premio, dt, p.vicino(), sforzo=p.sforzo, sonno=p.sonno)
            else:
                self.scena.passo(p.premio, dt, p.vicino())
            ev = self.scena.evento
            if ev == "punto":
                self.app.suoni.nota(3, 0.5)
            elif ev == "palla":
                self.app.suoni.suona("campana", 0.6)
            elif isinstance(ev, tuple):                         # campanella: una nota piu' alta a ogni tappa
                self.app.suoni.nota(ev[1], 0.8)
                self.app.suoni.suona("campana", 0.25)
            if self.app.modalita == "lanterna":
                self.app.suoni.tono_continuo(self.scena.livello_tono())
        elif self.app.modalita == "lanterna":
            self.app.suoni.tono_continuo(0.0)
        if self.app.modalita == "temari":
            # neve, albero e suono seguono la mente solo nelle riprese; nel riposo e nelle pause restano a un livello medio
            in_gioco = p.fase == "manche" and not self.conferma
            self.scena.anima(dt, in_gioco)
            if p.fase in ("riposo", "manche", "pausa") and self.voto is None:
                self.app.suoni.temari_volumi(self.scena.agitazione, self.scena.palla.alt if in_gioco else 0.0)
            else:
                self.app.suoni.temari_ferma()
        self.app.suoni.ogni_tanto(dt)

    def salva(self):
        app, p = self.app, self.partita
        extra = {"elettrodi": app.elettrodi if not self.demo else None, "pinza_orecchio": app.pinza,
                 "taratura_artefatti": app.info_taratura, "controllo_contatto": app.contatti,
                 "stagione": self.stagione, "lingua": attuale(),
                 "interruzioni_segnale": getattr(self, "interruzioni", []),
                 "voto_prima": self.voto_prima, "voto_dopo": self.voto_dopo,
                 "voto_domanda": "calma" if app.modalita == "temari" else "concentrazione"}
        if app.modalita == "temari":
            sc = self.scena
            extra.update({"punti_guadagnati": sc.nuovi_punti, "palle_finite_in_partita": sc.palle_nuove})
        else:
            extra["campanelle"] = self.scena.tappe_tot
            extra["compito_mentale"] = {"prova": self.compiti[0][3], "riprese": [c[3] for c in self.compiti[1:]]}
        try:
            base, meta = salva.salva_partita(app.imp, app.utente, app.sorgente, p, extra)
            app.ultimo_salvataggio = base
            # progressi (solo partite vere o dimostrazioni: separati dal suffisso -simulate nei file, qui insieme)
            pr = self.pr
            if app.modalita == "temari":
                sc = self.scena
                pr["punti"] = sc.punti_correnti()
                pr["palle_finite"] += sc.palle_nuove
                pr["secondi_volo"] += sc.volo
            else:
                pr["campanelle"] = pr.get("campanelle", 0) + self.scena.tappe_tot
                if p.risposta_nuova and not self.demo:
                    pr["lanterna_risposte"] = (pr.get("lanterna_risposte", []) + [dict(
                        p.risposta_nuova, quando=meta["inizio"], simulazione=app.sorgente.simulazione)])[-60:]
            pr["partite"] += 1
            vv = [m_.get("indice_medio_z") if app.modalita == "lanterna" else m_.get("variazione_da_riposo")
                  for m_ in p.manches]
            vv = [v for v in vv if v is not None]
            self.precedente = next((x for x in reversed(pr["storia"]) if x.get("modalita") == app.modalita
                                    and x.get("variazione") is not None
                                    and x.get("simulazione") == app.sorgente.simulazione), None)
            pr["storia"].append({"quando": meta["inizio"], "modalita": app.modalita,
                                 "secondi_premio": meta["secondi_premio"], "simulazione": app.sorgente.simulazione,
                                 "variazione": round(float(np.mean(vv)), 4) if vv else None,
                                 "difficolta": p.difficolta, "voto_prima": self.voto_prima,
                                 "voto_dopo": self.voto_dopo})
            config.salva_progressi(app.imp, app.utente, pr)
            try:
                analisi.rapporto_partita(base)
            except Exception as e:
                app.errore_rapporto = str(e)
        except Exception as e:
            app.errore_rapporto = str(e)
        self.salvataggio = "fatto"
        app.risultato = {"modalita": app.modalita, "secondi": p.secondi_premio,
                         "punti": getattr(self.scena, "nuovi_punti", 0), "palle": getattr(self.scena, "palle_nuove", 0),
                         "campanelle": getattr(self.scena, "tappe_tot", 0), "onesta": bool(p.onesta),
                         "stagione": self.stagione, "interrotta": p.interrotta,
                         "palle_finite": self.pr["palle_finite"],
                         "punti_correnti": self.scena.punti_correnti() if app.modalita == "temari" else 0,
                         "manches": p.manches, "difficolta": p.difficolta, "prova": p.stato_theta,
                         "voto_prima": self.voto_prima, "voto_dopo": self.voto_dopo,
                         "precedente": getattr(self, "precedente", None)}
        if self.salvataggio == "fatto" and not app.sorgente.simulazione:
            diario.salva_riassunto(app.ultimo_salvataggio, app.risultato)
        app.vai_dopo(Fine)

    def disegna(self, sup):
        w, h = self.w, self.h
        p = self.partita
        a = self.area()
        sup.fill(g.CARTA)
        if self.voto is not None:
            self.sfondo(sup)
            k = self.app.modalita
            g.testo(sup, t(f"voto_dom_{k}_{self.voto}"), 30, g.INCHIOSTRO, centro=(w / 2, h * 0.34), tipo="titolo",
                    grassetto=True, larghezza=w - 160)
            n0, n10 = self.pulsanti[0].r, self.pulsanti[10].r
            g.testo(sup, t("voto_estremo_0"), 16, g.INK2, sx=(n0.x, n0.bottom + 10))
            g.testo(sup, t("voto_estremo_10"), 16, g.INK2, dx=(n10.right, n10.bottom + 10))
            for b in self.pulsanti:
                b.disegna(sup)
            return
        if self.app.modalita == "lanterna" and p.fase in ("riposo", "istruzioni", "compito"):
            # riposo e prova del compito sulla stessa scena del gioco, senza testi da leggere: le istruzioni
            # stanno nel riquadro prima (i movimenti degli occhi disturbano proprio Fz e FCz)
            self.scena.disegna(sup, 0.0)
        elif p.fase in ("manche", "pausa", "finito") or p.fase == "pronto":
            giorno = 0.0
            if p.fase in ("manche", "pausa"):
                giorno = ((p.manche - 1) + (p.tempo_fase() / p.manche_s if p.fase == "manche" else 1)) / max(1, p.n_manche)
            self.scena.disegna(sup, giorno)
        else:
            sup.blit(g.paesaggio(a.w, a.h, self.stagione) if not hasattr(self, "_fermo") else self._fermo, a)
            self._fermo = sup.subsurface(a).copy()
            velo = pygame.Surface(a.size, pygame.SRCALPHA)
            velo.fill((241, 234, 219, 150))
            sup.blit(velo, a)
            if p.fase == "riposo":
                g.testo(sup, t("riposo_titolo"), 34, g.INK2, centro=(w / 2, h * 0.42), tipo="titolo")
                g.testo(sup, t("riposo_sotto"), 19, g.INK2, centro=(w / 2, h * 0.50))
            else:
                g.testo(sup, self.compito()[0], 30, g.INK2, centro=(w / 2, h * 0.42), tipo="titolo")
                g.testo(sup, self.compito()[1], 19, g.INK2, centro=(w / 2, h * 0.50), larghezza=w * 0.7)
        # barra in alto: mentre si misura (riposo, prova del compito, riprese) non c'e' la fascia, solo la fase
        # scritta piccola e ferma nell'angolo, perche' cio' che cambia ai margini attira lo sguardo
        misura = p.fase in ("riposo", "compito", "manche")
        if not misura:
            pygame.draw.rect(sup, g.CARTA, (0, 0, w, 56))
            xx = 24 + g.testo_largo(sup, t('modo_' + self.app.modalita), 20, g.INCHIOSTRO, (24, 14), tipo="titolo",
                                    grassetto=True)
            g.testo(sup, self.app.utente or "", 17, g.INK2, sx=(xx + 18, 17))
        segno_modo(sup, w, self.app.sorgente)
        info = {"riposo": t("fase_riposo"), "compito": t("fase_compito"), "istruzioni": t("fase_compito"),
                "manche": f"{p.manche}/{p.n_manche}", "pausa": t("fase_pausa")}.get(p.fase, "")
        if self.app.modalita == "lanterna" and p.fase == "compito":
            info += "     " + self.promemoria()
        tot = p.durata_fase()
        # il tempo della fase, piccolo nell'angolo: cambia una volta al secondo e dice quanto manca
        if misura and tot:
            tt_ = int(p.tempo_fase())
            info += f"   {tt_ // 60}:{tt_ % 60:02d} / {int(tot) // 60}:{int(tot) % 60:02d}"
        if self.app.modalita == "lanterna" and p.fase in ("manche", "compito"):
            # il compito scritto sulla carta della lanterna, dove lo sguardo gia' si trova; piu' marcato quando cambia
            self.scena.scritta = self.promemoria()
            self.scena.enfasi = 1.0 if (self.voce_quando and time.monotonic() - self.voce_quando < 5) else 0.0
        else:
            self.scena.scritta = None if self.app.modalita == "lanterna" else getattr(self.scena, "scritta", None)
        if p.fase == "pausa":
            if self.app.modalita == "temari":
                info += "   " + t("hud_ricamo", n=self.scena.punti_correnti(), tot=config.PUNTI_PER_PALLA)
            else:
                info += "   " + t("hud_campanelle", n=self.scena.tappe_tot)
        g.testo(sup, info, 15 if misura else 17, g.INK2, dx=(w - 24, 18))
        if self.demo and p.fase not in ("pronto", "finito"):
            tasti_demo(sup, h)
        if p.fase == "pronto":
            k = self.app.modalita
            dim = 18 if h >= 640 else 16
            rq = riquadro_testi(sup, w, h, [
                (t("modo_" + k), 32, g.INCHIOSTRO, ("centro", "titolo", "grassetto", "+4")),
                (t("istr_" + k + "_gioco"), dim, g.INK2, ("+4",)),
                (t("istr_" + k + "_mente"), dim, g.INCHIOSTRO, ("+4",)),
                (t("istr_durata" + ("_n" if k == "lanterna" else ""), r=int(p.riposo_s)), 16, g.GRIGIO, ("+58",)),
                (t("spazio_o"), 15, g.INK2, ("centro",))])
            b_ = getattr(self, "b_inizia", None)
            if b_ is not None:
                b_.r.center = (w / 2, rq.bottom - 70)
            if getattr(self, "fascia_durata", None) and self.pulsanti:
                f_ = self.fascia_durata
                g.riquadro(sup, f_, 245)
                (xe1, xv1), (xe2, xv2) = self.posti_durata
                g.testo(sup, t("imp_manche"), 17, g.INCHIOSTRO, sx=(xe1, f_.centery - 12))
                g.testo(sup, str(p.n_manche), 19, g.INCHIOSTRO, centro=(xv1, f_.centery), grassetto=True)
                g.testo(sup, t("imp_manche_min"), 17, g.INCHIOSTRO, sx=(xe2, f_.centery - 12))
                g.testo(sup, numero(p.manche_s / 60, 1), 19, g.INCHIOSTRO, centro=(xv2, f_.centery), grassetto=True)
                if p.n_manche != self.RIPRESE_CONSIGLIATE or abs(p.manche_s / 60 - self.MINUTI_CONSIGLIATI) > 0.01:
                    g.testo(sup, t("istr_consigliate", n=self.RIPRESE_CONSIGLIATE, m=numero(self.MINUTI_CONSIGLIATI, 0)),
                            15, g.INK2, centro=(w / 2, f_.y - 16))
            for b in self.pulsanti:
                b.disegna(sup)
        if p.fase == "istruzioni":
            c = self.compito()
            riquadro_testi(sup, w, h, [
                (t("prova_compito_titolo"), 17, g.GRIGIO, ("centro",)),
                (c[0], 30, g.INCHIOSTRO, ("centro", "titolo", "grassetto", "+4")),
                (c[1], 18, g.INK2, ()),
                (t("occhi_compito"), 16, g.GRIGIO, ("+8",)),
                (t("spazio_compito"), 19, g.INCHIOSTRO, ("centro", "grassetto"))])
        if p.fase == "pausa" and getattr(self, "rivedi", None):
            self.rivedi_disegna(sup, w, h)
        elif p.fase == "pausa" and self.app.modalita == "lanterna":
            c = self.compito()
            voci = []
            if p.manches:
                b = p.manches[-1]
                voci += [(t("pausa_titolo", n=b["manche"], tot=p.n_manche), 26, g.INCHIOSTRO, ("centro", "titolo")),
                         (t("pausa_premio_n", c=min(self.scena.tappe, self.scena.TAPPE), tot=self.scena.TAPPE,
                   p=round(100 * b["premio_quota"])), 18, g.INK2, ("centro", "+4"))]
                if b.get("disturbo_principale") and b.get("artefatti_quota", 0) >= 0.1:
                    voci.append((t("pausa_disturbi", p=round(100 * b["artefatti_quota"]),
                                   d=t("disturbo_" + b["disturbo_principale"])), 15, g.GRIGIO, ("centro", "+10")))
            else:
                ris = (p.stato_theta or {}).get("risposta", "dubbia")
                voci += [(t("pronti_gioco"), 26, g.INCHIOSTRO, ("centro", "titolo")),
                         (t("theta_risposta_" + ris), 17, g.INK2 if ris == "chiara" else g.ORO_TESTO, ("+10",))]
            voci += [(t("prossimo_compito", n=p.manche + 1), 16, g.GRIGIO, ("centro",)),
                     (c[0], 26, g.INCHIOSTRO, ("centro", "titolo", "grassetto")),
                     (t("compito_come_prima"), 17, g.INK2, ("centro", "+8")),     # la consegna intera e' gia' nella prova
                     (t("spazio_continua"), 17, g.INCHIOSTRO, ("centro", "grassetto"))]
            riquadro_testi(sup, w, h, voci)
        elif p.fase == "pausa" and p.manches:
            b = p.manches[-1]
            r = pygame.Rect(0, 0, min(620, w * 0.6), 230)
            r.center = (w / 2, h / 2)
            g.riquadro(sup, r, 245)
            g.testo(sup, t("pausa_titolo", n=b["manche"], tot=p.n_manche), 28, g.INCHIOSTRO, centro=(w / 2, r.y + 50),
                    tipo="titolo")
            g.testo(sup, t("pausa_premio", p=round(100 * b["premio_quota"])), 19, g.INK2, centro=(w / 2, r.y + 100))
            if b.get("disturbo_principale") and b.get("artefatti_quota", 0) >= 0.1:
                g.testo(sup, t("pausa_disturbi", p=round(100 * b["artefatti_quota"]),
                               d=t("disturbo_" + b["disturbo_principale"])), 15, g.INK2, centro=(w / 2, r.y + 136))
            g.testo(sup, t("spazio_continua"), 17, g.INCHIOSTRO, centro=(w / 2, r.bottom - 36), grassetto=True)
        if p.fase == "finito":
            velo = pygame.Surface((w, h), pygame.SRCALPHA)
            velo.fill((241, 234, 219, 200))
            sup.blit(velo, (0, 0))
            g.testo(sup, t("salvo"), 26, g.INK2, centro=(w / 2, h / 2), tipo="titolo")
        if getattr(self, "interrotta", False):
            r = pygame.Rect(0, 0, min(760, w - 80), 230)
            r.center = (w / 2, h / 2)
            g.riquadro(sup, r, 250)
            g.testo(sup, t("interr_titolo"), 26, g.INCHIOSTRO, centro=(w / 2, r.y + 46), tipo="titolo")
            g.testo(sup, t("interr_testo"), 17, g.INK2, sx=(r.x + 32, r.y + 82), larghezza=r.w - 64)
            stato = t("interr_ricollego") if getattr(self, "_ricollego", False) else t("interr_tasti")
            g.testo(sup, stato, 16, g.INCHIOSTRO, centro=(w / 2, r.bottom - 30))
        if getattr(self, "scarta", False) and p.fase == "finito":
            resta = max(0, int(self.ANNULLA_S - (time.monotonic() - getattr(self, "_t_scarta", 0.0))) + 1)
            r = pygame.Rect(0, 0, min(720, w - 80), 150)
            r.center = (w / 2, h / 2)
            g.riquadro(sup, r, 250)
            g.testo(sup, t("scartata_titolo"), 26, g.INCHIOSTRO, centro=(w / 2, r.y + 50), tipo="titolo")
            g.testo(sup, t("scartata_annulla", s=resta), 18, g.INK2, centro=(w / 2, r.y + 104))
        if self.conferma:
            velo = pygame.Surface((w, h), pygame.SRCALPHA)
            velo.fill((30, 30, 30, 90))
            sup.blit(velo, (0, 0))
            r = pygame.Rect(0, 0, min(720, w - 80), 240)
            r.center = (w / 2, h / 2)
            g.riquadro(sup, r, 250)
            g.testo(sup, t("ferma_titolo"), 28, g.INCHIOSTRO, centro=(w / 2, r.y + 52), tipo="titolo")
            g.testo(sup, t("ferma_s"), 18, g.INK2, centro=(w / 2, r.y + 110))
            g.testo(sup, t("ferma_x"), 18, g.INK2, centro=(w / 2, r.y + 142))
            g.testo(sup, t("ferma_altro"), 16, g.GRIGIO, centro=(w / 2, r.y + 190))


class Respiro(Schermata):
    """Respiro guidato «Calmarsi»: voto di agitazione (0-10), ascolto a respiro libero, respiro guidato, voto finale.
    Due feedback insieme, con la fascia:
    - la luna guida il respiro, cerca il ritmo adatto alla persona (calma.GuidaCalma) e si circonda d'oro a ogni respiro
      in cui l'onda del battito (quanto sale inspirando e scende espirando) e' ampia almeno come l'onda abituale e segue
      il respiro con regolarita' (coerenza >= COERENZA_MIN). L'onda abituale e' la mediana delle ultime sessioni (la
      prima volta, dei primi IMPARA_RESPIRI respiri dopo l'avvicinamento). E' il biofeedback della variabilita' del
      battito alla frequenza di risonanza (Lehrer e Gevirtz 2014; Lehrer et al. 2020): allena il freno del cuore, ma in
      una sessione non abbassa il battito medio (Shao et al. 2024; You et al. 2021);
    - il paesaggio segue il battito medio rispetto al battito di riposo della persona (biofeedback). Vento e stagno
      mosso se e' sopra, stagno liscio se e' vicino; una lucciola a ogni nuovo minimo; se la sessione parte con il
      battito alto, una stella e la campana quando torna al riposo (recupero). Il battito di riposo si ricava dalle
      sessioni in cui la persona si sentiva calma (battito_riposo).
    Alla fine: agitazione prima e dopo, battito, onda, lucciole, recupero, grafico del battito. Con il casco registra
    anche l'EEG, solo per guardarlo dopo. Senza fascia e' un respiro guidato a ritmo fisso."""
    musica = False
    ANNULLA_S = 6.0                 # dopo X, secondi in cui Z recupera la sessione
    COERENZA_MIN = 0.7              # quota della variazione del battito che segue il respiro [scelta di progetto:
    #                                 con la Polar H10, 0,8-0,95 seguendo la luna, 0,3-0,5 a respiro libero]
    LISCIO_S = 10.0                 # battito del paesaggio: media sugli ultimi secondi (un respiro intero a 6/min)
    AGITATO_BPM = 12.0              # battito sopra il riposo che da' il paesaggio piu' mosso
    RECUPERO_SOPRA = 5.0            # recupero: si propone se l'ascolto e' almeno tanto sopra il riposo
    RECUPERO_ARRIVO = 2.0           # e si raggiunge quando la media di 30 s torna entro tanto dal riposo
    LUCCIOLA_PASSO = 0.8            # nuovo minimo: almeno tanto sotto il precedente
    LUCCIOLA_PAUSA_S = 12.0         # e almeno tanti secondi dopo l'ultima lucciola
    LUCCIOLA_DOPO_S = 45.0          # e non prima di questi secondi di respiro guidato (avvicinamento)
    LUCCIOLA_FINESTRA_S = 180.0     # il minimo da superare e' quello degli ultimi 3 minuti
    LUCCIOLA_RECENTE_S = 30.0       # senza gli ultimi 30 s, perche' una discesa lenta si possa vedere
    RITORNO_CALO = 7.0              # lucciola verde: battito sceso di tanto dal picco recente
    RITORNO_PICCO_S = 120.0         # picco cercato negli ultimi 2 minuti
    RITORNO_SOTTO = 3.0             # e almeno tanto sotto l'ascolto della sessione
    RITORNO_PAUSA_S = 60.0          # al massimo una lucciola verde al minuto
    STELLA_S = 20.0                 # stella: secondi di fila con il battito tenuto al riposo
    STELLA_MARGINE = 1.0            # al riposo = al massimo tanto sopra la linea del riposo
    STELLA_USCITA_S = 5.0           # uscite piu' brevi non interrompono il conteggio
    VOTO_CALMO = 3                  # sessioni con agitazione fino a questo voto: il loro ascolto e' un battito di riposo
    RECENTI = 12                    # respiri recenti per l'obiettivo dei giorni con l'onda piu' bassa
    IMPARA_RESPIRI = 6              # la prima volta: respiri al ritmo di riferimento per misurare l'onda abituale
    ATTESA_FASCIA_S = 40            # dopo quanto si offre di continuare senza battito
    MINUTI_MIN, MINUTI_MAX, MINUTI_CONSIGLIATI = 3, 30, 10

    def costruisci(self):
        imp = self.app.imp
        self.ritmo = float(imp["respiro_ritmo"])
        self.qi = float(imp["respiro_inspira"])
        self.durata = float(imp["respiro_minuti"]) * 60
        self.modo = "calmarsi"
        self.guidato = bool(imp.get("respiro_guidato", True))      # False: modalita' libera, solo il paesaggio
        self.ascolto_s = float(imp.get("respiro_ascolto_s", 120))
        self.fase = "pronto"
        self.cuore = None
        self.scelta_cuore = self.app.ultimo_cuore
        if self.scelta_cuore == "simulato" and not imp["collaudo"]:      # il battito simulato e' solo per le prove
            self.scelta_cuore = self.app.ultimo_cuore = "fascia"
        if isinstance(self.app.sorgente, Dimostrazione):                 # prova senza casco: tutto simulato
            self.scelta_cuore = "simulato"
        self.mem = config.progressi(imp, self.app.utente).get("respiro_calmarsi") or {}
        self.scena = scene.ScenaRespiro(pygame.Rect(0, 56, self.w, self.h - 56), self.ritmo, self.qi)
        self.metti_pulsanti()
        self.ultimo_inspira = False
        self.adattivo, self.ritmo_ora, self.guida = False, None, None
        self.cicli = []
        self.stabili = []               # per ogni respiro: True se la luna ha finito l'avvicinamento
        self.salvataggio = None
        self.rif_bpm = self.rif_onda = None
        onde = self.mem.get("onde") or []
        self.obiettivo = float(np.median(onde[-5:])) if onde else None    # onda abituale
        self.obiettivo_da = "memoria" if onde else None
        self.premio, self.secondi_premio, self.campanelle = False, 0.0, 0
        self.premi_onda = []            # (inizio del respiro, ampiezza, premiato, coerenza)
        self.consiglio, self._ultimo_cons = None, 0.0   # frase per chi gioca: resta MESSAGGIO_S secondi
        self.voto_prima = self.voto_dopo = None
        self.conferma, self._t_conferma, self._t_scarta = False, 0.0, 0.0
        self.riposo, self.riposo_da = battito_riposo(config.progressi(imp, self.app.utente), self.VOTO_CALMO)
        self.hr_s, self.agit = None, 0.0
        self.lucciole = []              # (x, y in frazioni dell'area, nascita in secondi di guida, battito, tipo)
        self.stelle = []                # (x, y in frazioni dell'area, nascita in secondi di guida, battito)
        self._tieni_da, self._sopra = None, 0.0
        self.recupero = None            # {"da", "verso", "t"}: ritorno al battito di riposo
        self.serie, self._ultimo_punto = [], 0.0     # battito liscio ogni secondo, per il grafico finale
        self.t_fine = None

    def impagina(self):
        """Posizioni verticali della schermata iniziale, adattate alla lunghezza dei testi."""
        L = int(self.w * 0.55)
        alto = lambda testo, dim: len(g.righe_a_capo(testo, g.font(dim), L)) * g.font(dim).get_linesize()
        y = {"modi": 112}
        y["spiega"] = y["modi"] + 56
        y["cuore"] = y["spiega"] + alto(t(self.chiave_spiega()), 16) + 18
        y["fonti"] = y["cuore"] + 28
        y["ritmo"] = y["fonti"] + 52
        y["passi"] = y["ritmo"] + alto(self.testo_ritmo(), 16) + 8
        y["durata"] = y["passi"] + (50 if self.ritmo_regolabile() else 10)
        y["passi_durata"] = y["durata"] + 26
        y["attenzione"] = y["passi_durata"] + 50
        self.y = y
        return y

    def ritmo_regolabile(self):
        """Il ritmo scelto a mano conta solo con la luna che guida e senza un respiro migliore in memoria: con la
        fascia e la memoria la sessione parte dal respiro migliore e prova da sola i ritmi vicini."""
        if not self.guidato:
            return False
        return not (self.scelta_cuore in ("fascia", "ant", "simulato") and self.mem.get("migliore"))

    def chiave_spiega(self):
        return "resp_modo_calmarsi_spiega" if self.guidato else "resp_modo_libero_spiega"

    def imposta_guidato(self, v):
        self.guidato = self.app.imp["respiro_guidato"] = v
        self.app.imp.salva()
        self.metti_pulsanti()

    def testo_ritmo(self):
        if not self.guidato:
            return t("respiro_libero_ritmo", a=numero(self.ascolto_s / 60, 0))
        if self.scelta_cuore in ("fascia", "ant", "simulato"):
            mem = self.mem
            if mem.get("migliore"):
                rb, qb = mem["migliore"]
                return t("respiro_ritmo_calma_mem", r=numero(rb, 1), x=numero((1 - qb) / qb, 1),
                         a=numero(self.ascolto_s / 60, 0))
            return t("respiro_ritmo_calma", r=numero(self.ritmo, 1), p=numero(calma.PARTENZA_PRIMA, 0),
                     a=numero(self.ascolto_s / 60, 0))
        return t("respiro_ritmo", r=numero(self.ritmo, 2), i=numero(60 / self.ritmo * self.qi, 1),
                 e=numero(60 / self.ritmo * (1 - self.qi), 1))

    def metti_pulsanti(self):
        self.pulsanti = []
        if self.fase == "attesa":
            self.attesa_pulsanti()
            return
        if self.fase == "pronto":
            y = self.impagina()
            for i, (k, v) in enumerate((("resp_modo_guidato", True), ("resp_modo_libero", False))):
                self.pulsanti.append(g.Pulsante((60 + i * 290, y["modi"], 280, 42), t(k), lambda v=v: self.imposta_guidato(v),
                                                scelto=self.guidato == v, piccolo=True))
            fonti = [k for k in ("fascia", "ant", "simulato", "nessuno")
                     if (k != "nessuno" or self.guidato) and (k != "simulato" or self.app.imp["collaudo"])]
            for i, k in enumerate(fonti):
                self.pulsanti.append(g.Pulsante((60 + i * 167, y["fonti"], 157, 40), t("cuore_" + k),
                                                lambda k=k: self.imposta_cuore(k), scelto=self.scelta_cuore == k,
                                                piccolo=True))
            for i, (et, d) in enumerate((("−", -0.5), ("+", 0.5)) if self.ritmo_regolabile() else ()):
                self.pulsanti.append(g.Pulsante((60 + i * 190, y["passi"], 40, 38), et, lambda d=d: self.cambia_ritmo(d),
                                                piccolo=True))
            for i, (et, d) in enumerate((("−", -1), ("+", 1))):      # regolatore come nella fascia degli altri giochi
                self.pulsanti.append(g.Pulsante((60 + i * 150, y["passi_durata"], 40, 38), et,
                                                lambda d=d: self.cambia_durata(d), piccolo=True))
            self.pulsanti.append(g.Pulsante((self.w - 248, self.h - 68, 200, 48), t("inizia"), self.inizia,
                                            primario=True))
            self.pulsanti.append(g.Pulsante((48, self.h - 68, 150, 44), t("indietro"), self.esci))

    def cambia_durata(self, d):
        m = int(np.clip(round(self.durata / 60) + d, self.MINUTI_MIN, self.MINUTI_MAX))
        self.durata = m * 60.0
        self.app.imp["respiro_minuti"] = m
        self.app.imp.salva()
        self.metti_pulsanti()

    def cambia_ritmo(self, d):
        self.ritmo = float(np.clip(self.ritmo + d, 4.0, 7.5))
        self.app.imp["respiro_ritmo"] = self.ritmo
        self.app.imp.salva()
        self.scena = scene.ScenaRespiro(self.scena.area, self.ritmo, self.qi)
        self.metti_pulsanti()

    def imposta_cuore(self, k):
        self.scelta_cuore = self.app.ultimo_cuore = k
        self.metti_pulsanti()

    def inizia(self):
        """Prima della misura: quanto ti senti agitato (0-10), poi si comincia."""
        self.fase = "voto_prima"
        self.metti_voto(self.voto_preso_prima)

    def voto_preso_prima(self, v):
        self.voto_prima = v
        self.fase = "pronto"
        self.avvia_misura()

    def metti_voto(self, azione, dopo=False):
        w, h = self.w, self.h
        L, sp = 64, 10
        x0 = (w - (11 * L + 10 * sp)) / 2
        self.pulsanti = [g.Pulsante((x0 + i * (L + sp), h * 0.52, L, 56), str(i), lambda i=i: azione(i),
                                    primario=False) for i in range(11)]
        self.pulsanti.append(g.Pulsante((w / 2 - 60, h * 0.52 + 110, 120, 36), t("voto_salta"), lambda: azione(None),
                                        piccolo=True))
        if dopo:
            self.pulsanti.append(g.Pulsante((48, h - 68, 280, 44), t("resp_scarta"), self.scarta))
        else:
            self.pulsanti.append(g.Pulsante((48, h - 68, 150, 44), t("indietro"), self.torna_pronto))

    def torna_pronto(self):
        self.fase = "pronto"
        self.metti_pulsanti()

    def scarta(self):
        """Fine senza salvare niente: la sessione non entra nei dati ne' nei progressi."""
        s = self.app.sorgente
        if s is not None and s.pronta:
            try:
                s.termina_registrazione()
            except Exception:
                pass
        if self.cuore:
            self.cuore.ferma()
        self.app.vai(Respiro)

    def disegna_voto(self, sup, domanda):
        w, h = self.w, self.h
        g.testo(sup, domanda, 30, g.INCHIOSTRO, centro=(w / 2, h * 0.34), tipo="titolo", grassetto=True)
        n0, n10 = self.pulsanti[0].r, self.pulsanti[10].r
        g.testo(sup, t("voto_estremo_resp_0"), 16, g.INK2, sx=(n0.x, n0.bottom + 10))
        g.testo(sup, t("voto_estremo_resp_10"), 16, g.INK2, dx=(n10.right, n10.bottom + 10))

    def avvia_misura(self):
        if not self.guidato and self.scelta_cuore == "nessuno":
            self.scelta_cuore = "simulato" if self.app.imp["collaudo"] else "fascia"
        if self.scelta_cuore in ("fascia", "ant"):
            self.cuore = (cuore.FasciaBLE() if self.scelta_cuore == "fascia"
                          else cuore.FasciaANT(registro=self.app.imp.dati / "registro_ant.txt"))
            self.cuore.avvia()
        elif self.scelta_cuore == "simulato":
            self.cuore = cuore.CuoreFinto(lambda tt: self.scena.fase(tt - self.t0, False)[0] if self.fase == "guida" else None)
        if self.scelta_cuore == "simulato":
            self.cuore.avvia()
        self.pulsanti = []
        if self.scelta_cuore in ("fascia", "ant"):
            # L'ascolto parte solo quando arrivano i battiti: altrimenti i due minuti correrebbero anche con la fascia
            # non trovata e il respiro guidato partirebbe senza riferimento.
            self.fase, self.t_attesa = "attesa", time.time()
            return
        self.parti("ascolto" if self.cuore is not None else "guida")

    def parti(self, fase):
        """Inizio vero della misura: ascolto (con il battito) o subito il respiro guidato (senza)."""
        self.t_ascolto = time.time()
        self.t0 = self.t_ascolto
        self.quando = datetime.now()
        self.fase = fase
        self.pulsanti = []
        if self.app.sorgente is not None and self.app.sorgente.pronta:
            self.app.sorgente.inizia_registrazione()
            self.app.sorgente.segna(33 if fase == "ascolto" else 31, "inizio ascolto" if fase == "ascolto"
                                    else "inizio respiro")

    def senza_fascia(self):
        if self.cuore:
            self.cuore.ferma()
        self.cuore, self.scelta_cuore = None, "nessuno"
        self.parti("guida")

    def attesa_pulsanti(self):
        self.pulsanti = [g.Pulsante((48, self.h - 68, 150, 44), t("indietro"), self.esci)]
        if time.time() - self.t_attesa >= self.ATTESA_FASCIA_S:
            self.pulsanti.append(g.Pulsante((self.w - 330, self.h - 68, 282, 48), t("resp_senza_fascia"),
                                            self.senza_fascia))

    def inizia_guida(self):
        ora = time.time()
        self.rif_bpm, self.rif_onda = cuore.riferimento_ascolto(self.cuore.valori(), self.t_ascolto + 15, ora)
        self.t0 = ora
        self.fase = "guida"
        if self.cuore is not None and self.guidato:
            self.adattivo = True
            self.guida = calma.GuidaCalma(self.mem, self.ritmo, self.qi, self.cuore, durata=self.durata)
            self.scena.avvia_piano(self.piano_ciclo)
        if self.riposo is not None and self.rif_bpm is not None and self.rif_bpm >= self.riposo + self.RECUPERO_SOPRA:
            self.recupero = {"da": round(self.rif_bpm, 1), "verso": round(self.riposo, 1), "t": None}
        if self.app.sorgente is not None and self.app.sorgente.pronta:
            self.app.sorgente.segna(31, "inizio respiro")

    def piano_ciclo(self):
        """Ritmo del prossimo respiro con la fascia: lo decide calma.GuidaCalma (ricerca del respiro con l'onda piu'
        ampia); qui si traduce il suo stato in una frase per chi gioca."""
        durata, quota = self.guida.prossimo()
        self.ritmo_ora, self.qi_ora = 60.0 / durata, quota
        msg = self.guida.messaggio
        if msg:
            self.guida.messaggio = None
            r_, q_ = numero(msg[1], 1), numero((1 - msg[2]) / msg[2], 1)
            testo_ = {"rallenta": t("resp_cons_rallenta", r=r_, o=numero(self.guida.migliore[0], 1)),
                      "riferimento": t("resp_cons_rif", r=r_, x=q_),
                      "prova": t("resp_cons_prova", r=r_, x=q_),
                      "freno": t("resp_cons_freno", r=r_),
                      "vince": t("resp_cons_vince", r=r_, x=q_, g=numero(msg[3] if len(msg) > 3 else 0, 1)),
                      "perde": t("resp_cons_perde"),
                      "promettente": t("resp_cons_promettente"),
                      "tieni": t("resp_cons_tieni", r=r_, x=q_)}.get(msg[0])
            if testo_:
                self.consiglio, self._ultimo_cons = testo_, time.time()
        return durata, quota

    def esci(self):
        if self.cuore:
            self.cuore.ferma()
        self.app.suoni.respiro_ferma()
        self.app.suoni.paesaggio_ferma()
        self.app.vai(Modalita)

    def evento(self, ev):
        if self.fase == "voto_prima" and ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
            self.torna_pronto()
            return True
        if self.fase == "voto_dopo" and ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
            self.voto_preso_dopo(None)          # Esc: salva senza voto; per non salvare c'e' il pulsante
            return True
        if self.fase == "attesa" and ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
            self.esci()
            return True
        if self.fase in ("ascolto", "guida") and ev.type == pygame.KEYDOWN:
            if self.conferma:                   # come negli altri giochi: S salva, X scarta, un altro tasto continua
                self.conferma = False
                if ev.key in (pygame.K_s, pygame.K_y):
                    self.termina()
                elif ev.key == pygame.K_x:
                    self.t_fine = time.time()
                    self.app.suoni.respiro_ferma()
                    self.app.suoni.paesaggio_ferma()
                    self.fase, self._t_scarta = "scartata", time.monotonic()
                else:                           # si riprende: il tempo della conferma non conta
                    pausa = time.time() - self._t_conferma
                    self.t0 += pausa
                    self.t_ascolto += pausa
                return True
            if ev.key == pygame.K_ESCAPE:
                self.conferma, self._t_conferma = True, time.time()
                self.app.suoni.respiro_volumi(0, 0)
                self.app.suoni.paesaggio(0.0)
                return True
        if self.fase == "scartata" and ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_z:            # ci ha ripensato: si salva, passando dal voto finale
                self.fase = "voto_dopo"
                self.metti_voto(self.voto_preso_dopo, dopo=True)
            elif ev.key == pygame.K_SPACE:
                self.scarta()
            return True
        return super().evento(ev)

    def aggiorna(self, dt):
        if isinstance(self.cuore, cuore.CuoreFinto):     # battito di prova: frecce su e giu', lasciate lo tengono
            k = pygame.key.get_pressed()
            self.cuore.comando = 1 if k[pygame.K_UP] else (-1 if k[pygame.K_DOWN] else 0)
        if isinstance(self.app.sorgente, Dimostrazione):
            k = pygame.key.get_pressed()
            self.app.sorgente.rilassamento = 0.95 if k[pygame.K_r] else (0.05 if k[pygame.K_f] else 0.45)
            self.app.sorgente.sonno = 1.0 if k[pygame.K_s] else 0.0
        if self.app.sorgente is not None and self.app.sorgente.pronta:
            self.app.sorgente.leggi()
        if self.fase == "scartata":
            if time.monotonic() - self._t_scarta >= self.ANNULLA_S:
                self.scarta()
            return
        if self.conferma:
            return
        if self.fase == "attesa":
            if self.cuore.battito_vivo():
                self.parti("ascolto")
            elif len(self.pulsanti) < 2:
                self.attesa_pulsanti()
            return
        if self.fase == "ascolto":
            if time.time() - self.t_ascolto >= self.ascolto_s:
                self.inizia_guida()
            return
        if self.fase != "guida":
            return
        ora = time.time()
        tt = ora - self.t0
        _, apertura, inspira = self.scena.fase(tt)
        if self.app.imp["respiro_tono"] and self.guidato:
            self.suono_respiro(tt, apertura, inspira)
        if inspira and not self.ultimo_inspira and self.guidato:
            self.cicli.append(ora)
            self.stabili.append(self.guida is None or self.guida.fase != "avvicina")
            if self.cuore is not None and len(self.cicli) >= 2:
                self.giudica_respiro(ora, tt)
        self.ultimo_inspira = inspira
        if self.premio:
            self.secondi_premio += dt
        if self.cuore is not None:
            self.biofeedback(ora, tt, dt)
        if tt >= self.durata:
            self.termina()

    def biofeedback(self, ora, tt, dt):
        """Il paesaggio segue il battito, come nei biofeedback del battito in commercio: battito medio dell'ultimo
        respiro (LISCIO_S secondi, cosi' l'onda di ogni respiro non fa muovere tutto) confrontato con il battito di
        riposo, o con quello dell'ascolto finche' il riposo non si conosce. Vento e stagno mosso quando e' sopra,
        stagno liscio quando e' vicino; lucciole quando scende (gialle) o torna giu' dopo una salita (verdi); stelline
        quando resta al riposo; una stella grande e la campana quando, partito alto, torna al riposo. Sono incoraggiamenti: i minimi arrivano anche per le oscillazioni naturali del battito."""
        m = cuore.media_recente(self.cuore.valori(ora - self.LISCIO_S - 2), ora, self.LISCIO_S)
        if m is None:
            return
        self.hr_s = m if self.hr_s is None else self.hr_s + (m - self.hr_s) * min(1.0, dt * 2)
        rif = self.riposo if self.riposo is not None else self.rif_bpm
        if rif is not None:
            obi = max(0.0, min(1.0, (self.hr_s - rif) / self.AGITATO_BPM))
            self.agit += (obi - self.agit) * min(1.0, dt * 0.8)
        s = self.app.suoni
        if self.app.imp["ambiente"]:
            s.paesaggio_avvia()
            s.paesaggio(self.agit)
        if ora - self._ultimo_punto >= 1.0:
            self._ultimo_punto = ora
            self.serie.append((round(tt, 1), round(self.hr_s, 1)))
        if tt >= self.LUCCIOLA_DOPO_S:
            rif_min = self.minimo_recente(tt)
            pausa = not self.lucciole or tt - self.lucciole[-1][2] >= self.LUCCIOLA_PAUSA_S
            if rif_min is not None and self.hr_s < rif_min - self.LUCCIOLA_PASSO and pausa:
                self.nuova_lucciola(tt, "minimo")
            elif pausa and self.ritorno_giu(tt, self.rif_bpm if self.rif_bpm is not None else rif):
                self.nuova_lucciola(tt, "ritorno")
        if tt >= self.LUCCIOLA_DOPO_S and rif is not None:
            self.tieni_riposo(tt, dt, rif)
        rec = self.recupero
        if rec is not None and rec["t"] is None:
            m30 = cuore.media_recente(self.cuore.valori(ora - 32), ora, 30)
            if m30 is not None and m30 <= rec["verso"] + self.RECUPERO_ARRIVO:
                rec["t"] = round(tt, 1)
                s.suona("campana", 0.4)
                self.consiglio, self._ultimo_cons = t("resp_cons_recupero"), ora

    MESSAGGIO_S = 4.0
    DISSOLVE_S = 1.0

    def messaggio_luna(self):
        """Il messaggio dentro la luna: breve, e sparisce dopo MESSAGGIO_S secondi; prima del primo messaggio, con la
        luna che guida e la fascia, l'invito ad aspettare il primo respiro misurato."""
        if self.fase != "guida":
            return None
        if self.consiglio and time.time() - self._ultimo_cons < self.MESSAGGIO_S:
            return self.consiglio
        if self._ultimo_cons == 0.0 and self.cuore is not None and self.guidato:
            return t("resp_cons_attesa")
        return None

    def alfa_messaggio(self):
        """1 finche' il messaggio e' pieno, poi scende a 0 nell'ultimo DISSOLVE_S secondi."""
        resta = self.MESSAGGIO_S - (time.time() - self._ultimo_cons)
        return float(min(1.0, max(0.0, resta / self.DISSOLVE_S))) if self._ultimo_cons else 1.0

    def tieni_riposo(self, tt, dt, rif):
        """Una stella ogni STELLA_S secondi passati di fila con il battito liscio al riposo (al massimo STELLA_MARGINE
        sopra la linea). Le uscite sopra la soglia piu' brevi di STELLA_USCITA_S non interrompono il conteggio: il
        battito liscio conserva un po' dell'onda del respiro."""
        if self.hr_s <= rif + self.STELLA_MARGINE:
            self._sopra = 0.0
            if self._tieni_da is None:
                self._tieni_da = tt
        else:
            self._sopra += dt
            if self._sopra > self.STELLA_USCITA_S:
                self._tieni_da = None
        if self._tieni_da is not None and tt - self._tieni_da >= self.STELLA_S:
            self._tieni_da = tt
            rng = np.random.default_rng(len(self.stelle) * 104729 + 7)
            for _ in range(60):
                x, y = rng.uniform(0.04, 0.96), rng.uniform(0.04, 0.42)
                lontana_luna = abs(x - 0.5) > 0.19 or y > 0.56
                lontana_grande = abs(x - 0.86) > 0.06 or abs(y - 0.12) > 0.08
                libera = all((s_[0] - x) ** 2 + (s_[1] - y) ** 2 > 0.0025 for s_ in self.stelle)
                if lontana_luna and lontana_grande and libera:
                    break
            self.stelle.append((round(x, 3), round(y, 3), tt, round(self.hr_s, 1)))
            self.app.suoni.stella()
            self.consiglio, self._ultimo_cons = t("resp_cons_stella"), time.time()

    def minimo_recente(self, tt):
        """Il battito piu' basso degli ultimi LUCCIOLA_FINESTRA_S secondi: valori del battito liscio di almeno
        LUCCIOLA_RECENTE_S secondi fa (cosi' una discesa lenta conta) e battiti delle lucciole gia' accese. Con il
        minimo di tutta la sessione, dopo un calo forte all'inizio le lucciole non arrivavano piu'."""
        da = tt - self.LUCCIOLA_FINESTRA_S
        vv = [v for s_, v in self.serie if s_ >= self.LUCCIOLA_DOPO_S and da <= s_ <= tt - self.LUCCIOLA_RECENTE_S]
        if not vv:
            vv = [v for s_, v in self.serie if s_ >= self.LUCCIOLA_DOPO_S][:1]
        vv += [l[3] for l in self.lucciole if l[2] >= da]
        return min(vv) if vv else None

    def ritorno_giu(self, tt, rif):
        """Il battito, dopo una salita, e' tornato giu': almeno RITORNO_CALO sotto il picco degli ultimi RITORNO_PICCO_S
        secondi (contando solo dopo l'ultima lucciola, cosi' una salita da' al massimo una lucciola), almeno
        RITORNO_SOTTO sotto l'ascolto di questa sessione (non sotto il riposo: in un giorno agitato il riposo e' troppo
        lontano e le verdi non arriverebbero mai) e almeno RITORNO_PAUSA_S dopo l'ultima di questo tipo."""
        if rif is None or self.hr_s > rif - self.RITORNO_SOTTO:
            return False
        rit = [l[2] for l in self.lucciole if l[4] == "ritorno"]
        if rit and tt - rit[-1] < self.RITORNO_PAUSA_S:
            return False
        da = max(tt - self.RITORNO_PICCO_S, self.lucciole[-1][2] if self.lucciole else 0.0)
        picchi = [v for s_, v in self.serie if s_ >= da]
        return bool(picchi) and self.hr_s <= max(picchi) - self.RITORNO_CALO

    def nuova_lucciola(self, tt, tipo):
        """Una lucciola bassa, sopra le colline, il prato o lo stagno, lontana dalla scritta e dalle altre.
        tipo "minimo" (gialla: battito piu' basso degli ultimi 3 minuti) o "ritorno" (verde: tornato giu' dopo una
        salita)."""
        rng = np.random.default_rng(len(self.lucciole) * 7919 + 13)
        for _ in range(60):
            x, y = rng.uniform(0.04, 0.96), rng.uniform(0.47, 0.67)
            lontana_scritta = abs(x - 0.5) > 0.14 or y > 0.63
            libera = all((l[0] - x) ** 2 + (l[1] - y) ** 2 > 0.003 for l in self.lucciole)
            if lontana_scritta and libera:
                break
        self.lucciole.append((round(x, 3), round(y, 3), tt, round(self.hr_s, 1), tipo))
        self.app.suoni.lucciola(tipo)
        self.consiglio, self._ultimo_cons = t("resp_cons_lucciola_" + tipo), time.time()

    def suono_respiro(self, tt, apertura, inspira):
        """Il suono segue la luna fotogramma per fotogramma, qualunque sia la durata delle fasi: nell'inspirazione un
        accordo chiaro che cresce mentre la luna si apre, nell'espirazione uno piu' grave che cala mentre si chiude.
        Al cambio di fase i due si passano il testimone in poco piu' di mezzo secondo."""
        s = self.app.suoni
        s.respiro_avvia(self.app.imp.get("respiro_suono", "accordo"))
        inizio, periodo, qi = self.scena.ciclo(tt)
        cambio = inizio + periodo * qi
        dal_cambio = tt - inizio if inspira else tt - cambio
        al_cambio = cambio - tt if inspira else inizio + periodo - tt
        bordo = min(1.0, dal_cambio / 0.6, al_cambio / 0.6)     # passaggio lento: niente scatti di volume
        livello = (0.35 + 0.65 * apertura) * max(0.0, bordo)
        s.respiro_volumi(livello if inspira else 0.0, 0.0 if inspira else livello)

    def obiettivo_ora(self):
        """Onda che da' il premio adesso: l'onda abituale, oppure, se in questa sessione l'onda e' piu' bassa, la
        mediana degli ultimi RECENTI respiri al ritmo di riferimento. Nei giorni in cui l'onda e' piu' piccola
        (stanchezza, respiro piu' leggero, ora del giorno) il premio va ai respiri migliori della sessione invece di non
        arrivare mai."""
        if self.obiettivo is None:
            return None
        recenti = [p[1] for p in self.premi_onda if p[4]][-self.RECENTI:]
        if len(recenti) < self.IMPARA_RESPIRI:
            return self.obiettivo
        return min(self.obiettivo, float(np.median(recenti)))

    def giudica_respiro(self, ora, tt):
        """Alla fine di ogni respiro: onda (massimo meno minimo del battito) e coerenza (quanto il battito ha seguito il
        respiro negli ultimi due respiri). Premio se l'onda arriva all'onda abituale e la coerenza e' sufficiente."""
        c = self.cicli
        amp = cuore.ampiezze_per_ciclo(self.cuore.valori(c[-2] - 1), c[-2:])
        if not amp:
            self.premio = False
            return
        x = amp[-1][1]
        a = c[-3] if len(c) >= 3 else c[-2]
        co = cuore.coerenza(self.cuore.valori(a - 1), a, c[-1], c[-1] - c[-2])
        stabile = self.stabili[-2]
        if self.obiettivo is None and stabile:
            fatte = [p[1] for p in self.premi_onda if p[4]] + [x]
            if len(fatte) >= self.IMPARA_RESPIRI:
                self.obiettivo, self.obiettivo_da = float(np.median(fatte)), "sessione"
        obi = self.obiettivo_ora()
        if obi is None:
            ok = False
            frase = t("resp_cons_impara", n=sum(1 for p in self.premi_onda if p[4]) + (1 if stabile else 0))
        else:
            ok = x >= obi and co is not None and co >= self.COERENZA_MIN
            if ok:
                frase = t("resp_cons_onda_ok", x=f"{x:.0f}")
            elif x >= obi:
                frase = t("resp_cons_irregolare", x=f"{x:.0f}")
            else:
                frase = t("resp_cons_onda_no", x=f"{x:.0f}", o=f"{obi:.0f}")
        self.premi_onda.append((round(amp[-1][0], 2), round(x, 1), ok, None if co is None else round(co, 2), stabile,
                                None if obi is None else round(obi, 1)))
        self.premio = ok
        if ora - self._ultimo_cons >= 8:            # i messaggi della guida non si sovrappongono
            self.consiglio, self._ultimo_cons = frase, ora

    def termina(self):
        if self.fase not in ("ascolto", "guida"):
            return
        self.t_fine = time.time()
        self.app.suoni.respiro_ferma()
        self.app.suoni.paesaggio_ferma()
        self.fase = "voto_dopo"
        self.metti_voto(self.voto_preso_dopo, dopo=True)

    def voto_preso_dopo(self, v):
        self.voto_dopo = v
        self.pulsanti = []
        self.fase = "salvo"
        threading.Thread(target=self.salva, daemon=True).start()

    def salva(self):
        app = self.app
        dati = None
        s = app.sorgente if (app.sorgente is not None and app.sorgente.pronta) else None
        if s is not None:
            s.segna(32, "fine respiro")
            dati = s.termina_registrazione()
        if self.cuore:
            self.cuore.ferma()
        gd = getattr(self, "guida", None)
        meta = {"ritmo": self.ritmo, "quota_inspira": self.qi, "guida_adattiva": self.adattivo,
                "soglie_artefatti": getattr(app, "soglie_artefatti", None) if s is not None else None,
                "taratura_artefatti": getattr(app, "info_taratura", None) if s is not None else None,
                "ricerca_calma": None if gd is None else {
                    "respiri": gd.log, "nota": "per ogni respiro: [ora unix, respiri al minuto, quota d'inspirazione, fase]",
                    "misure": [list(m) for m in gd.misure], "esiti": gd.esiti, "migliore": gd.migliore,
                    "blocco_s": calma.BLOCCO_S, "misura_s": calma.MISURA_S},
                "durata_prevista_s": self.durata,
                "durata_s": round(self.t_fine - self.t0, 1), "cuore_scelto": self.scelta_cuore,
                "obiettivo": self.modo, "inizio_ascolto_unix": round(self.t_ascolto, 3),
                "inizio_guida_unix": round(self.t0, 3), "ascolto_s": round(self.t0 - self.t_ascolto, 1),
                "battito_ascolto": None if self.rif_bpm is None else round(self.rif_bpm, 1),
                "onda_ascolto": None if self.rif_onda is None else round(self.rif_onda, 1),
                "onda_abituale": None if self.obiettivo is None else round(self.obiettivo, 1),
                "onda_abituale_da": self.obiettivo_da, "coerenza_minima": self.COERENZA_MIN,
                "secondi_premio": round(self.secondi_premio, 1), "campanelle": self.campanelle,
                "respiri_onda": self.premi_onda,
                "nota_respiri_onda": "per ogni respiro: [inizio unix, onda in battiti al minuto, premiato, coerenza, dopo l'avvicinamento, onda del premio]",
                "inizi_inspirazione": [round(x, 3) for x in self.cicli], "lingua": attuale(),
                "guidato": self.guidato, "agitazione_prima": self.voto_prima, "agitazione_dopo": self.voto_dopo,
                "battito_riposo": None if self.riposo is None else round(self.riposo, 1), "riposo_da": self.riposo_da,
                "lucciole": [[l[2], l[3], l[4]] for l in self.lucciole],
                "stelle": [[s_[2], s_[3]] for s_ in self.stelle],
                "nota_stelle": "per ogni stella: [secondi di guida, battito]; una ogni 20 s di fila con il battito "
                               "liscio entro 1 dal riposo",
                "nota_lucciole": "per ogni lucciola: [secondi di guida, battito medio dell'ultimo respiro, tipo: "
                                 "minimo = sotto il minimo degli ultimi 3 minuti, ritorno = tornato giu' dopo una salita]",
                "recupero": self.recupero, "battito_liscio": self.serie}
        vals = self.cuore.valori(self.t0) if self.cuore else []
        amp = cuore.ampiezze_per_ciclo(vals, self.cicli) if self.cuore else []
        onda = float(np.median([x for _, x in amp])) if amp else None
        stabili = [p[1] for p in self.premi_onda if p[4]]      # onda della sessione al ritmo di riferimento
        onda_stabile = float(np.median(stabili)) if len(stabili) >= self.IMPARA_RESPIRI else None
        if onda_stabile is not None:
            onda = onda_stabile             # confronti e risultato sulla parte al ritmo di riferimento
        fine = cuore.media_recente(vals, self.t_fine, 60) if vals else None
        minimo = min((m for m in (cuore.media_recente(vals, tk, 60) for tk in np.arange(self.t0 + 60, self.t_fine + 1, 10))
                      if m is not None), default=None) if vals else None
        vps = self.ricezione_media() if self.scelta_cuore in ("fascia", "ant") else None
        storico = []
        base_salvato = None
        try:
            sim = self.scelta_cuore == "simulato" or bool(s is not None and getattr(s, "simulazione", False))
            base, _ = salva.salva_respiro(app.imp, app.utente, sim, self.quando, self.cuore, meta, s, dati)
            app.ultimo_salvataggio = base
            base_salvato = None if sim else base
            if self.cuore is not None or s is not None:
                analisi.rapporto_respiro(base, self.cicli)
            pr = config.progressi(app.imp, app.utente)
            pr["respiri_minuti"] += meta["durata_s"] / 60
            storico = list(pr.get("respiro_storico") or [])
            if gd is not None and meta["durata_s"] >= 120 and not sim:
                mem = gd.stato()                         # memoria della ricerca: la volta dopo si parte da qui
                if onda_stabile is not None:
                    mem["onde"] = (list(self.mem.get("onde") or []) + [round(onda_stabile, 1)])[-20:]
                pr["respiro_calmarsi"] = mem
                if self.rif_bpm is not None and fine is not None:
                    pr["respiro_storico"] = (storico + [{
                        "data": self.quando.strftime("%Y-%m-%d %H:%M"), "battito_ascolto": round(self.rif_bpm, 1),
                        "battito_fine": round(fine, 1), "onda": None if onda is None else round(onda, 1)}])[-50:]
            if self.rif_bpm is not None and not sim and meta["durata_s"] >= 120:
                pr["respiro_riposi"] = (list(pr.get("respiro_riposi") or []) + [{
                    "data": self.quando.strftime("%Y-%m-%d %H:%M"), "battito_ascolto": round(self.rif_bpm, 1),
                    "agitazione_prima": self.voto_prima, "minimo_1min": None if minimo is None else round(minimo, 1)}])[-60:]
            config.salva_progressi(app.imp, app.utente, pr)
        except Exception as e:
            app.errore_rapporto = str(e)
        app.risultato = {"modalita": "respiro", "minuti": meta["durata_s"] / 60, "stagione": config.stagione(),
                         "valori_al_secondo": vps if self.scelta_cuore in ("fascia", "ant") else None,
                         "cuore_scelto": self.scelta_cuore,
                         "onda": onda, "obiettivo": self.modo,
                         "bpm_ascolto": self.rif_bpm, "bpm_fine": fine, "onda_ascolto": self.rif_onda,
                         "onda_abituale": self.obiettivo if self.obiettivo_da == "memoria" else None,
                         "giorno_basso": self.obiettivo_da == "memoria" and any(
                             p[5] is not None and p[5] < self.obiettivo - 0.5 for p in self.premi_onda),
                         "campanelle": self.campanelle, "ritmo": self.ritmo, "adattivo": self.adattivo,
                         "esiti_calma": None if gd is None else gd.esiti,
                         "migliore_calma": None if gd is None else gd.migliore,
                         "quota_respiri": (sum(1 for x in self.premi_onda if x[2]) / len(self.premi_onda))
                         if self.premi_onda and self.obiettivo is not None else None,
                         "storico": storico, "guidato": self.guidato, "voto_prima": self.voto_prima, "voto_dopo": self.voto_dopo,
                         "riposo": self.riposo, "riposo_da": self.riposo_da, "recupero": self.recupero,
                         "lucciole": len(self.lucciole), "serie": self.serie,
                         "lucciole_t": [(l[2], l[4]) for l in self.lucciole],
                         "stelle_t": [s_[2] for s_ in self.stelle]}
        if base_salvato:
            diario.salva_riassunto(base_salvato, app.risultato)
        app.vai_dopo(Fine)

    def ricezione_media(self):
        """Ricezione su tutta la sessione: quota di tempo coperta dagli intervalli veri, o valori al secondo."""
        c = self.cuore
        if c is None:
            return None
        ora = time.time()
        if c.rr_veri_ora():
            rr = c.rr(self.t_ascolto)
            return cuore.copertura_rr(rr, ora, ora - rr[0][0]) if len(rr) > 10 else None
        v = c.valori_grezzi(self.t_ascolto)
        return cuore.valori_al_secondo(v, ora, ora - v[0][0]) if len(v) > 10 else None

    def ricezione(self, ora):
        """Valori del battito al secondo negli ultimi 30 s, solo con una fascia vera collegata (None altrimenti)."""
        c = self.cuore
        if c is None or self.scelta_cuore not in ("fascia", "ant") or not c.collegato:
            return None
        if c.rr_veri_ora():
            # intervalli veri: conta quanta parte del tempo coprono (un valore per battito, anche sotto 1 al secondo)
            return cuore.copertura_rr(c.rr(ora - 40), ora)
        return cuore.valori_al_secondo(c.valori_grezzi(ora - 40), ora)

    def disegna_ricezione(self, sup, ora):
        """Avviso in alto a sinistra quando arrivano troppi pochi battiti per misurare l'onda di ogni respiro:
        con la chiavetta ANT+ si suggerisce il Bluetooth, con il Bluetooth la chiavetta ANT+."""
        if self.fase not in ("ascolto", "guida"):
            return
        r = self.ricezione(ora)
        if r is None or r >= cuore.POCHI_AL_SECONDO:
            return
        a = self.scena.area
        chiave = "resp_ricezione_ant" if self.scelta_cuore == "ant" else "resp_ricezione_ble"
        g.testo(sup, t(chiave, s=numero(1 / max(r, 0.05), 1)), 15, (255, 226, 204),
                sx=(a.x + 44, a.y + 20), larghezza=int(a.w * 0.30))    # in alto a sinistra: libero in ogni fase

    def disegna_attesa(self, sup):
        c = self.cuore
        sec = int(time.time() - self.t_attesa)
        ant = isinstance(c, cuore.FasciaANT)
        if c.collegato:
            stato = t("resp_fascia_collegata")         # collegata ma ancora nessun battito valido
        elif c.stato == "nessuna chiavetta":
            stato = t("resp_ant_chiavetta")
        elif c.stato == "non trovata" or c.tentativi > 1:
            stato = t("resp_fascia_non_trovata", n=c.tentativi)
        else:
            stato = t("cuore_cerco")
        voci = [(t("resp_attesa_titolo"), 28, g.INCHIOSTRO, ("centro", "titolo", "grassetto", "+4")),
                (f"{stato}   ({sec // 60}:{sec % 60:02d})", 18, g.ORO_TESTO, ("centro", "+6")),
                (t("resp_attesa_consigli_ant" if ant else "resp_attesa_consigli"), 16, g.INK2, ())]
        if c.visti is not None:
            nomi = ", ".join(c.visti_nomi[:8]) if c.visti_nomi else "-"
            voci.append((t("resp_attesa_visti", n=c.visti, nomi=nomi), 14, g.GRIGIO, ()))
        errore = (getattr(c, "primo_errore", None) or c.ultimo_errore) if ant else c.ultimo_errore
        if errore:
            voci.append((t("resp_attesa_errore_ant" if ant else "resp_attesa_errore", e=errore[:160]), 14,
                         g.GRIGIO, ()))
        if sec >= self.ATTESA_FASCIA_S:
            voci.append((t("resp_attesa_dopo"), 15, g.INK2, ("+4",)))
        riquadro_testi(sup, self.w, self.h, voci)

    def disegna(self, sup):
        w, h = self.w, self.h
        if self.fase in ("voto_prima", "voto_dopo"):
            self.sfondo(sup)
            self.disegna_voto(sup, t("voto_domanda_prima" if self.fase == "voto_prima" else "voto_domanda_dopo"))
            for p in self.pulsanti:
                p.disegna(sup)
            return
        if self.fase == "attesa":
            self.sfondo(sup)
            self.disegna_attesa(sup)
            for p in self.pulsanti:
                p.disegna(sup)
            return
        if self.fase == "pronto":
            self.sfondo(sup)
            self.titolo(sup, t("modo_respiro"))
            y = self.y
            g.testo(sup, t(self.chiave_spiega()), 16, g.INK2, sx=(60, y["spiega"]), larghezza=int(w * 0.55))
            g.testo(sup, t("respiro_cuore"), 18, g.INCHIOSTRO, sx=(60, y["cuore"]))
            g.testo(sup, self.testo_ritmo(), 16, g.INCHIOSTRO, sx=(60, y["ritmo"]), larghezza=int(w * 0.55))
            g.testo(sup, t("durata_respiro" if self.guidato else "durata_libero", m=numero(self.durata / 60, 0),
                           c=self.MINUTI_CONSIGLIATI), 16,
                    g.INCHIOSTRO, sx=(60, y["durata"]))
            if self.ritmo_regolabile():
                g.testo(sup, t("resp_al_minuto", r=numero(self.ritmo, 1)), 19, g.INCHIOSTRO,
                        centro=(60 + 115, y["passi"] + 19), grassetto=True)
            g.testo(sup, f'{numero(self.durata / 60, 0)} min', 19, g.INCHIOSTRO, centro=(60 + 95, y["passi_durata"] + 19),
                    grassetto=True)
            g.testo(sup, t("respiro_attenzione"), 15, g.INK2, sx=(60, y["attenzione"]), larghezza=int(w * 0.55))
            # anteprima del ritmo: la luna respira gia'
            _, apertura, insp = self.scena.fase(time.time())
            if not self.guidato:
                apertura = 0.5
            cx, cy, R = int(w * 0.80), int(h * 0.46), int(min(h * 0.2, w * 0.16))
            img = vignetta("respiro", 2 * R, "inverno")
            sup.blit(img, img.get_rect(center=(cx, cy)))
            if self.guidato:                    # un anello d'inchiostro respira intorno alla finestra
                rr = R + 6 + int(16 * apertura)
                pygame.draw.circle(sup, g.mescola(g.INK2, g.CARTA, 0.35), (cx, cy), rr, 2)
            if self.guidato:
                g.testo(sup, t("inspira") if insp else t("espira"), 22, g.INK2, centro=(cx, cy + R + 34), tipo="titolo")
        else:
            ora = self._t_conferma if self.conferma else (self.t_fine or time.time())
            ascolto = self.fase == "ascolto" or (self.fase == "salvo" and self.rif_bpm is None and self.cuore)
            tt = ora - self.t0
            vals = self.cuore.valori(ora - 70) if self.cuore else []
            amp = cuore.ampiezze_per_ciclo(vals, self.cicli) if (vals and not ascolto) else []
            stato = ""
            if self.cuore is not None and not self.cuore.collegato:
                stato = t("cuore_cerco")
            rif = None
            if self.fase == "guida" and self.cuore is not None and self.guidato:
                rif = (t("resp_onda_ora", r=f"{self.obiettivo_ora():.0f}") if self.obiettivo is not None
                       else t("resp_onda_impara"))
            testi = {"inspira": t("inspira"), "espira": t("espira"), "senza_battito": stato or t("senza_battito"),
                     "onda": t("onda_ultima") if self.guidato else "", "t0": self.t0, "ascolto": t("resp_ascolto") if ascolto else None,
                     "riferimento": rif, "riga_bpm": self.riposo if self.fase == "guida" else None,
                     "agitazione": self.agit if self.fase == "guida" else 0.0,
                     "lucciole": [(l[0], l[1], l[2], l[4]) for l in self.lucciole],
                     "stelle": [(s_[0], s_[1], s_[2]) for s_ in self.stelle],
                     "stella": None if not self.recupero or self.recupero["t"] is None else self.recupero["t"],
                     "messaggio": self.messaggio_luna(), "messaggio_alfa": self.alfa_messaggio(),
                     "luna_ferma": not self.guidato}
            sup.fill(g.CARTA)
            self.scena.disegna(sup, tt, vals, amp, testi, premio=self.premio and self.fase == "guida")
            self.disegna_ricezione(sup, ora)
            pygame.draw.rect(sup, g.CARTA, (0, 0, w, 56))
            xx = 24 + g.testo_largo(sup, t('modo_respiro'), 20, g.INCHIOSTRO, (24, 14), tipo="titolo", grassetto=True)
            g.testo(sup, f"{t('resp_modo_guidato' if self.guidato else 'resp_modo_libero')}     {self.app.utente or ''}",
                    17, g.INK2, sx=(xx + 18, 17))
            if getattr(self.app.sorgente, "simulazione", False):
                segno_modo(sup, w, self.app.sorgente)
            elif self.scelta_cuore == "simulato":
                segno_modo(sup, w, cuore.CuoreFinto)
            eeg_finto = isinstance(self.app.sorgente, Dimostrazione)
            cuore_finto = isinstance(self.cuore, cuore.CuoreFinto)
            if (eeg_finto or cuore_finto) and self.fase in ("ascolto", "guida") and not self.conferma:
                tasti_demo(sup, h, "demo_tasti_resp" if eeg_finto and cuore_finto
                           else "demo_tasti_cuore" if cuore_finto else "demo_tasti")
            if self.fase == "ascolto":
                rest = max(0, int(self.ascolto_s - (ora - self.t_ascolto)))
                info = f"{t('resp_ascolto_breve')}  {rest // 60}:{rest % 60:02d}   Esc"
            else:
                rest = max(0, int(self.durata - tt))
                info = f"{(f'{(self.ritmo_ora or self.ritmo):g} / min   ' if self.guidato else '')}{rest // 60}:{rest % 60:02d}   {t('hud_lucciole', n=len(self.lucciole), s=len(self.stelle))}   Esc"
            g.testo(sup, info, 17, g.INK2, dx=(w - 24, 18))
            if self.fase == "salvo":
                r_ = pygame.Rect(0, 0, 360, 84)
                r_.center = (w // 2, int(h * 0.57))
                g.riquadro(sup, r_, 250)
                g.testo(sup, t("salvo"), 26, g.INCHIOSTRO, centro=r_.center, tipo="titolo")
            if self.fase == "scartata":
                resta = max(0, int(self.ANNULLA_S - (time.monotonic() - self._t_scarta)) + 1)
                r = pygame.Rect(0, 0, min(720, w - 80), 150)
                r.center = (w / 2, h / 2)
                g.riquadro(sup, r, 250)
                g.testo(sup, t("scartata_titolo_respiro"), 26, g.INCHIOSTRO, centro=(w / 2, r.y + 50), tipo="titolo")
                g.testo(sup, t("scartata_annulla", s=resta), 18, g.INK2, centro=(w / 2, r.y + 104))
            if self.conferma:
                velo = pygame.Surface((w, h), pygame.SRCALPHA)
                velo.fill((30, 30, 30, 90))
                sup.blit(velo, (0, 0))
                r = pygame.Rect(0, 0, min(720, w - 80), 240)
                r.center = (w / 2, h / 2)
                g.riquadro(sup, r, 250)
                g.testo(sup, t("ferma_titolo_respiro"), 28, g.INCHIOSTRO, centro=(w / 2, r.y + 52), tipo="titolo")
                g.testo(sup, t("ferma_s"), 18, g.INK2, centro=(w / 2, r.y + 110))
                g.testo(sup, t("ferma_x"), 18, g.INK2, centro=(w / 2, r.y + 142))
                g.testo(sup, t("ferma_altro"), 16, g.GRIGIO, centro=(w / 2, r.y + 190))
        for p in self.pulsanti:
            p.disegna(sup)


class ProvaCompiti(Schermata):
    """Modalita' sviluppatore: prova dei compiti. Cinque blocchi da 2 minuti
    guardando la lanterna ferma: riposo, parole, categorie, numeri, di nuovo riposo. Il rapporto dice quale compito
    alza di piu' l'indice della Lanterna (Theta della fronte meno Theta della nuca) e come si muove l'Alfa con ciascun
    compito; il secondo riposo serve a vedere se il segnale e' cambiato nel frattempo. Marcatori 51-60, piu' 62 a ogni
    cambio di lettera, categoria o numero (ogni CAMBIO_S secondi)."""
    musica = False
    BLOCCHI = ["riposo", "parole", "categorie", "numeri", "riposo2"]
    DURATA_S = 120

    def costruisci(self):
        self.stagione = config.stagione()
        self.scena = scene.ScenaLanterna(pygame.Rect(0, 56, self.w, self.h - 56), self.stagione, seme=3)
        self.stato, self.k, self.t0 = "intro", 0, 0.0
        self.compiti = {k: serie_compiti({"compito": k}, 1)[0] for k in ("parole", "categorie", "numeri")}
        self.demo = isinstance(self.app.sorgente, Dimostrazione)
        self.risultato = None
        self.metti_pulsanti()

    def metti_pulsanti(self):
        w, h = self.w, self.h
        self.pulsanti = []
        if self.stato == "fatto":
            self.pulsanti = [g.Pulsante((w - 470, h - 68, 206, 48), t("rapporto"), self.rapporto),
                             g.Pulsante((w - 248, h - 68, 200, 48), t("menu"), lambda: self.app.vai(Titolo), primario=True)]
            migliore = (self.risultato or {}).get("migliore")
            if migliore:
                self.pulsanti.append(g.Pulsante((48, h - 68, min(420, w - 540), 48), t("pc_usa", c=t("compito_" + migliore)),
                                                lambda: self.usa(migliore), piccolo=True))
        elif self.stato == "intro":
            self.pulsanti = [self.indietro(Modalita)]

    def usa(self, k):
        self.app.imp["compito"] = k
        self.app.imp.salva()
        self.app.vai(Titolo)

    def nome(self, b):
        return t("prova_att_" + b) if b.startswith("riposo") else self.compiti[b][0]

    def istruzione(self, b):
        return t("prova_att_" + b + "_istr") if b.startswith("riposo") else self.compiti[b][1]

    def evento(self, ev):
        if ev.type == pygame.KEYDOWN and ev.key == pygame.K_SPACE and self.stato in ("intro", "attesa"):
            s = self.app.sorgente
            if self.stato == "intro":
                s.leggi()
                s.inizia_registrazione()
                self.quando = datetime.now()
                self.stato = "attesa"
            else:
                s.segna(51 + 2 * self.k, f"inizio {self.BLOCCHI[self.k]}")
                self.stato, self.t0 = "blocco", time.monotonic()
                self.voce, self.voce_quando = 0, None
            self.metti_pulsanti()
            return True
        if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE and self.stato in ("attesa", "blocco"):
            self.app.sorgente.termina_registrazione()
            self.app.vai(Modalita)
            return True
        return super().evento(ev)

    def aggiorna(self, dt):
        s = self.app.sorgente
        s.leggi()
        if self.demo:
            k = pygame.key.get_pressed()
            s.rilassamento = 0.95 if k[pygame.K_r] else (0.05 if k[pygame.K_f] else 0.45)
            s.sonno = 1.0 if k[pygame.K_s] else 0.0
        if self.stato == "blocco":
            self.scena.t += dt
            b = self.BLOCCHI[self.k]
            if not b.startswith("riposo"):
                i, breve = voce_compito(self.compiti[b], time.monotonic() - self.t0)
                if i != self.voce:
                    self.voce, self.voce_quando = i, time.monotonic()
                    s.segna(MARC_CAMBIO, f"cambio compito: {breve}")
                    self.app.suoni.suona("grave", 0.35)
            if time.monotonic() - self.t0 >= self.DURATA_S:
                s.segna(52 + 2 * self.k, f"fine {self.BLOCCHI[self.k]}")
                self.app.suoni.suona("campana", 0.4)
                self.k += 1
                if self.k >= len(self.BLOCCHI):
                    self.stato = "salvo"
                    threading.Thread(target=self.salva, daemon=True).start()
                else:
                    self.stato = "attesa"

    def salva(self):
        app, s = self.app, self.app.sorgente
        time.sleep(1.0)                                 # l'ultimo marcatore arriva con un po' di ritardo
        dati = s.termina_registrazione()
        c = salva.cartella(app.imp, app.utente, "ryokan-prova-compiti", s.simulazione, self.quando)
        base = c / f"prova_{self.quando:%H%M%S}"
        try:
            np.savetxt(f"{base}.csv", dati.T, delimiter=",", fmt="%.10g")
            meta = {"app": "ryokan-prova-compiti", "gioco": "Ryokan", "versione_gioco": __version__,
                    "utente": app.utente, "inizio": self.quando.isoformat(timespec="seconds"), **s.meta(),
                    "marcatori": s.marcatori, "blocchi": self.BLOCCHI, "durata_blocco_s": self.DURATA_S,
                    "elettrodi": app.elettrodi, "pinza_orecchio": app.pinza, "soglie_artefatti": app.soglie_artefatti,
                    "taratura_artefatti": app.info_taratura, "controllo_contatto": app.contatti, "lingua": attuale(),
                    "compiti": {k: v[3] for k, v in self.compiti.items()},
                    "nomi_blocchi": {b: self.nome(b) for b in self.BLOCCHI}}
            with open(f"{base}.json", "w", encoding="utf-8") as f:
                json.dump(meta, f, ensure_ascii=False, indent=2, default=float)
            app.ultimo_salvataggio = base
            self.risultato = analisi.rapporto_prova_compiti(base)
            # ogni compito della prova conta come risposta per i pesi personali della Lanterna
            ris = json.load(open(f"{base}.json", encoding="utf-8"))
            nuove = [{"fonte": "prova_compiti", "compito": b, "quando": meta["inizio"], "simulazione": s.simulazione,
                      "secondi": round(self.DURATA_S * (1 - ris["scarti"].get(b, 1.0)), 1),
                      "d_alfa_giu": -ris["risultati_d"][b]["alfa_nuca"], "d_theta": ris["risultati_d"][b]["parte_theta"]}
                     for b in self.BLOCCHI if not b.startswith("riposo")
                     and (ris["risultati_d"].get(b) or {}).get("alfa_nuca") is not None]
            if nuove:
                pr = config.progressi(app.imp, app.utente)
                pr["lanterna_risposte"] = (pr.get("lanterna_risposte", []) + nuove)[-60:]
                config.salva_progressi(app.imp, app.utente, pr)
        except Exception as e:
            app.errore_rapporto = str(e)
        self.stato = "fatto"
        self.metti_pulsanti()

    def rapporto(self):
        b = self.app.ultimo_salvataggio
        if b and Path(f"{b}_rapporto.png").exists():
            apri(f"{b}_rapporto.png")

    def disegna(self, sup):
        w, h = self.w, self.h
        n = len(self.BLOCCHI)
        if self.stato == "blocco":
            b = self.BLOCCHI[self.k]
            sup.fill(g.CARTA)
            self.scena.disegna(sup)                     # lanterna ferma: gli occhi restano sul centro
            pygame.draw.rect(sup, g.CARTA, (0, 0, w, 56))
            breve = "" if b.startswith("riposo") else voce_compito(self.compiti[b], time.monotonic() - self.t0)[1]
            g.testo(sup, f"{t('prova_att_titolo')}     {self.k + 1}/{n}" + (f"     {breve}" if breve else ""), 19,
                    g.INCHIOSTRO, sx=(24, 15), tipo="titolo", grassetto=True)
            if breve:
                avviso_cambio(sup, w, t("compito_nuova_" + self.compiti[b][3]["tipo"], v=breve), self.voce_quando)
            rest = max(0, int(self.DURATA_S - (time.monotonic() - self.t0)))
            g.testo(sup, f"{rest // 60}:{rest % 60:02d}", 17, g.INK2, dx=(w - 24, 18))
            if self.demo:
                tasti_demo(sup, h)
            return
        self.sfondo(sup)
        self.titolo(sup, t("prova_att_titolo"), t("prova_att_spiega") if self.stato == "intro" else None)
        x, L = 60, w - 140
        if self.stato == "intro":
            y = 196
            for i, b in enumerate(self.BLOCCHI):
                y += g.testo(sup, f"{i + 1}. {self.nome(b)}", 17, g.INK2, sx=(x, y), larghezza=L) + 6
            g.testo(sup, t("spazio_inizia"), 20, g.INCHIOSTRO, sx=(x, y + 16), grassetto=True)
        elif self.stato == "attesa":
            b = self.BLOCCHI[self.k]
            g.testo(sup, f"{self.k + 1} / {n}", 16, g.GRIGIO, sx=(x, 140))
            g.testo(sup, self.nome(b), 28, g.INCHIOSTRO, sx=(x, 170), tipo="titolo")
            y = 230 + g.testo(sup, self.istruzione(b), 20, g.INK2, sx=(x, 230), larghezza=L)
            y += g.testo(sup, t("occhi_compito"), 16, g.GRIGIO, sx=(x, y + 14), larghezza=L)
            g.testo(sup, t("spazio_pronto"), 20, g.INCHIOSTRO, sx=(x, y + 40))
        elif self.stato == "salvo":
            g.testo(sup, t("salvo"), 26, g.INK2, centro=(w / 2, h / 2), tipo="titolo")
        else:
            r = self.risultato or {}
            y = 140
            righe = r.get("righe", [t("err_rapporto", e=self.app.errore_rapporto[:120])])
            for i, riga in enumerate(righe):            # prima il verdetto, grande; poi i dettagli
                if i == 0:
                    y += g.testo(sup, riga, 23, g.INCHIOSTRO, sx=(x, y), larghezza=L, tipo="titolo") + 22
                else:
                    y += g.testo(sup, riga, 16, g.INK2, sx=(x, y), larghezza=L) + 8
        for p in self.pulsanti:
            p.disegna(sup)


class Fine(Schermata):
    musica = False
    def costruisci(self):
        self.app.suoni.ferma_tono()
        self.app.suoni.ferma_ambiente()
        self.app.suoni.suona("campana", 0.7)
        r = self.app.risultato or {}
        self.poesia = poesie.scegli(r.get("stagione", config.stagione()))
        self.risposta = None
        self.metti_pulsanti()
        # prima si vede il risultato: i segni guadagnati si accendono uno alla volta, poi il biglietto e le parole
        self.segni = self.segni_partita(r)
        self.t0 = time.monotonic()
        self.intro_s = (min(4.0, 0.4 * len(self.segni)) + 1.2) if self.segni else 0.0
        self.accesi = 0

    PASSO_S = 0.4

    def segni_partita(self, r):
        m = r.get("modalita")
        if r.get("onesta"):
            return []
        if m == "temari":
            return ["punto"] * min(24, int(r.get("punti", 0) or 0))
        if m == "lanterna":
            return ["campanella"] * min(24, int(r.get("campanelle", 0) or 0))
        segni = [("lucciola_" + (tp or "minimo"), tl) for tl, tp in (r.get("lucciole_t") or [])]
        segni += [("stella", ts) for ts in (r.get("stelle_t") or [])]
        return [k for k, _ in sorted(segni, key=lambda z: z[1])][:24]

    def in_intro(self):
        return time.monotonic() - self.t0 < self.intro_s

    def evento(self, ev):
        if self.in_intro() and (ev.type == pygame.MOUSEBUTTONDOWN or
                                (ev.type == pygame.KEYDOWN and ev.key != pygame.K_F11)):
            self.t0 = -1e9                       # un tasto o un clic saltano l'attesa
            return True
        return super().evento(ev)

    def aggiorna(self, dt):
        if not self.segni:
            return
        n = min(len(self.segni), int((time.monotonic() - self.t0 - 0.6) / self.PASSO_S) + 1)
        while self.accesi < max(0, n) and self.in_intro():
            self.app.suoni.nota(self.accesi, 0.5)
            self.accesi += 1

    def disegna_segno(self, sup, k, cx, cy, acceso, lato=12):
        spento = (196, 184, 164)
        if k == "punto":                         # punto di ricamo: una crocetta
            col = g.VERMIGLIO if acceso else spento
            pygame.draw.line(sup, col, (cx - lato * 0.5, cy - lato * 0.5), (cx + lato * 0.5, cy + lato * 0.5), 3)
            pygame.draw.line(sup, col, (cx - lato * 0.5, cy + lato * 0.5), (cx + lato * 0.5, cy - lato * 0.5), 3)
        elif k == "campanella":
            pygame.draw.circle(sup, g.ORO if acceso else spento, (int(cx), int(cy)), int(lato * 0.55))
            pygame.draw.circle(sup, g.INK2, (int(cx), int(cy)), int(lato * 0.55), 1)
        elif k.startswith("lucciola"):
            col = (206, 156, 36) if k.endswith("minimo") else (112, 160, 56)
            pygame.draw.circle(sup, col if acceso else spento, (int(cx), int(cy)), int(lato * 0.45))
        else:                                    # stella: una croce a quattro punte
            col = (86, 104, 150) if acceso else spento
            pygame.draw.line(sup, col, (cx - lato * 0.6, cy), (cx + lato * 0.6, cy), 2)
            pygame.draw.line(sup, col, (cx, cy - lato * 0.6), (cx, cy + lato * 0.6), 2)

    def disegna_intro(self, sup, w, h, r):
        n = min(len(self.segni), int((time.monotonic() - self.t0 - 0.6) / self.PASSO_S) + 1)
        cy = h * 0.42
        if r.get("modalita") == "temari":
            if not hasattr(self, "_palla_intro"):
                self._palla_intro = g.Temari(int(h * 0.2), r.get("palle_finite", 0), r.get("punti_correnti", 0),
                                             config.PUNTI_PER_PALLA).immagine()
            sup.blit(self._palla_intro, self._palla_intro.get_rect(center=(w / 2, cy)))
        elif r.get("modalita") == "lanterna":
            g.lanterna_icona(sup, w / 2, cy, 2.2)
        passo = 30
        per_riga = 12
        for i, k in enumerate(self.segni):
            riga, col = divmod(i, per_riga)
            nr = min(per_riga, len(self.segni) - riga * per_riga)
            x = w / 2 + (col - (nr - 1) / 2) * passo
            y = h * 0.68 + riga * passo
            self.disegna_segno(sup, k, x, y, i < n, lato=14)

    def metti_pulsanti(self):
        w, h = self.w, self.h
        r = self.app.risultato or {}
        self.pulsanti = [g.Pulsante((w - 248, h - 68, 200, 48), t("gioca_ancora"), self.ancora, primario=True),
                         g.Pulsante((w - 470, h - 68, 206, 48), t("rapporto"), self.rapporto),
                         g.Pulsante((48, h - 68, 150, 44), t("menu"), lambda: self.app.vai(Titolo))]
        if r.get("onesta") and self.risposta is None:
            for i, k in enumerate(("si", "nonso", "no")):
                self.pulsanti.append(g.Pulsante((w - 470 + i * 150, h - 200, 140, 40), t("onesta_" + k),
                                                lambda k=k: self.rispondi(k), piccolo=True))

    def rispondi(self, k):
        self.risposta = k
        base = self.app.ultimo_salvataggio
        try:
            p = Path(f"{base}.json")
            m = json.load(open(p, encoding="utf-8"))
            m["risposta_onesta"] = k
            json.dump(m, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        except Exception:
            pass
        self.metti_pulsanti()

    def ancora(self):
        if self.app.modalita == "respiro":
            self.app.vai(Respiro)
        elif self.app.sorgente is not None and self.app.sorgente.pronta:
            self.app.vai(Gioco)
        else:
            self.app.vai(Modalita)

    def rapporto(self):
        b = self.app.ultimo_salvataggio
        if b and Path(f"{b}_rapporto.png").exists():
            apri(f"{b}_rapporto.png")
        elif b:
            apri(Path(b).parent)

    def disegna(self, sup):
        w, h = self.w, self.h
        r = self.app.risultato or {}
        st = r.get("stagione", config.stagione())
        img = g.immagine(f"hiroshige_{st}.jpg")
        k = max(w / img.get_width(), h / img.get_height())
        im = pygame.transform.smoothscale(img, (int(img.get_width() * k), int(img.get_height() * k)))
        sup.blit(im, ((w - im.get_width()) // 2, (h - im.get_height()) // 2))
        velo = pygame.Surface((w, h), pygame.SRCALPHA)
        velo.fill((241, 234, 219, 120))
        sup.blit(velo, (0, 0))
        if self.in_intro():
            self.disegna_intro(sup, w, h, r)
            return
        card = pygame.Rect(48, 40, int(w * 0.46), h - 140)
        g.riquadro(sup, card, 240)
        x = card.x + 36
        yy_ = card.y + 34
        yy_ += g.testo(sup, self.poesia["jp"], 26, g.INCHIOSTRO, sx=(x, yy_), tipo="titolo", interlinea=1.25,
                       larghezza=card.w - 72) + 6
        yy_ += g.testo(sup, self.poesia["romaji"], 15, g.INK2, sx=(x, yy_), larghezza=card.w - 72) + 20
        yy_ += g.testo(sup, self.poesia.get(attuale(), self.poesia["it"]), 21, g.INK2, sx=(x, yy_), tipo="titolo",
                       interlinea=1.2, larghezza=card.w - 72) + 10
        yy_ += g.testo(sup, t("poesia_autore"), 15, g.INK2, sx=(x, yy_)) + 34
        y = yy_
        if r.get("modalita") == "temari":
            g.testo(sup, t("fine_volo", s=int(r.get("secondi", 0))), 19, g.INCHIOSTRO, sx=(x, y))
            g.testo(sup, t("fine_punti", n=r.get("punti", 0)), 19, g.INCHIOSTRO, sx=(x, y + 32))
            if r.get("palle"):
                g.testo(sup, t("fine_palla"), 19, g.VERMIGLIO, sx=(x, y + 64))
            if r.get("voto_prima") is not None and r.get("voto_dopo") is not None:
                g.testo(sup, t("fine_voto_temari", a=r["voto_prima"], b=r["voto_dopo"]), 19, g.INCHIOSTRO,
                        sx=(x, y + (96 if r.get("palle") else 64)))
            # la palla in lavorazione e la collezione delle palle finite
            if not hasattr(self, "_palle"):
                n = r.get("palle_finite", 0)
                self._palle = (g.Temari(int(h * 0.13), n, r.get("punti_correnti", 0), config.PUNTI_PER_PALLA).immagine(),
                               [g.Temari(int(h * 0.035), i, config.PUNTI_PER_PALLA, config.PUNTI_PER_PALLA).immagine()
                                for i in range(max(0, n - 10), n)])
            grande, piccole = self._palle
            cx = card.right + (w - card.right) // 2
            spiega = spiega_partita(r) if not r.get("onesta") else ""
            q = riquadro_spiegazione(sup, w, card, spiega) if spiega else None
            alto_libero = (q.y if q else card.bottom) - card.y
            sup.blit(grande, grande.get_rect(center=(cx, card.y + int(alto_libero * 0.32))))
            for i, im in enumerate(piccole if not r.get("onesta") else []):
                riga, col = divmod(i, 5)
                sup.blit(im, im.get_rect(center=(cx + (col - 2) * int(h * 0.07),
                                                 card.y + int(alto_libero * 0.66) + riga * int(h * 0.07))))
        elif r.get("modalita") == "lanterna":
            g.testo(sup, t("fine_luce", s=int(r.get("secondi", 0))), 19, g.INCHIOSTRO, sx=(x, y))
            g.testo(sup, t("fine_campanelle", n=r.get("campanelle", 0)), 19, g.INCHIOSTRO, sx=(x, y + 32))
            if r.get("voto_prima") is not None and r.get("voto_dopo") is not None:
                g.testo(sup, t("fine_voto_lanterna", a=r["voto_prima"], b=r["voto_dopo"]), 19, g.INCHIOSTRO,
                        sx=(x, y + 64))
            spiega = spiega_partita(r) if not r.get("onesta") else ""
            q = riquadro_spiegazione(sup, w, card, spiega) if spiega else None
            alto_libero = (q.y if q else card.bottom) - card.y
            cx = card.right + (w - card.right) // 2
            g.lanterna_icona(sup, cx, card.y + int(alto_libero * 0.36), 1.7)
            n = min(24, int(r.get("campanelle", 0) or 0))
            for i in range(n):
                riga, col = divmod(i, 12)
                nr = min(12, n - riga * 12)
                self.disegna_segno(sup, "campanella", cx + (col - (nr - 1) / 2) * 26,
                                   card.y + int(alto_libero * 0.74) + riga * 26, True, lato=13)
        else:
            g.testo(sup, t("fine_respiro" if r.get("guidato", True) else "fine_libero", m=numero(r.get("minuti", 0), 1)),
                    19, g.INCHIOSTRO, sx=(x, y))
            yy = y + 32
            if r.get("bpm_ascolto") is not None and r.get("bpm_fine") is not None:
                yy += g.testo(sup, t("fine_bpm", a=f"{r['bpm_ascolto']:.0f}", b=f"{r['bpm_fine']:.0f}",
                                     d=scarto(r['bpm_fine'] - r['bpm_ascolto'])), 19, g.INCHIOSTRO, sx=(x, yy),
                              larghezza=card.w - 72) + 8
            if r.get("onda") is not None:
                ab = r.get("onda_abituale")
                yy += g.testo(sup, t("fine_onda", x=numero(r["onda"], 1)) + (t("fine_onda_abituale", a=numero(ab, 1))
                                                                          if ab else ""), 19, g.INCHIOSTRO, sx=(x, yy),
                              larghezza=card.w - 72) + 8
            if r.get("voto_prima") is not None and r.get("voto_dopo") is not None:
                yy += g.testo(sup, t("fine_voto", a=r["voto_prima"], b=r["voto_dopo"]), 19, g.INCHIOSTRO,
                              sx=(x, yy)) + 8
            rec = r.get("recupero")
            if rec:
                frase = (t("fine_recupero", a=f"{rec['da']:.0f}", r=f"{rec['verso']:.0f}", m=durata_testo(rec["t"]))
                         if rec.get("t") is not None else t("fine_recupero_no", a=f"{rec['da']:.0f}",
                                                             r=f"{rec['verso']:.0f}"))
                yy += g.testo(sup, frase, 19, g.INCHIOSTRO, sx=(x, yy), larghezza=card.w - 72) + 8
            if r.get("cuore_scelto") not in (None, "nessuno"):
                yy += g.testo(sup, t("fine_lucciole", n=r.get("lucciole", 0),
                                         a=sum(1 for _, k in r.get("lucciole_t") or [] if k == "minimo"),
                                         b=sum(1 for _, k in r.get("lucciole_t") or [] if k == "ritorno")), 19, g.INCHIOSTRO, sx=(x, yy),
                              larghezza=card.w - 72) + 8
                yy += g.testo(sup, t("fine_stelle", n=len(r.get("stelle_t") or [])), 19, g.INCHIOSTRO,
                              sx=(x, yy), larghezza=card.w - 72) + 8
            spiega = spiega_respiro(r)
            q = riquadro_spiegazione(sup, w, card, spiega) if spiega else None
            if r.get("serie"):
                zona = pygame.Rect(card.right + 24, card.y, w - card.right - 72, (q.y if q else card.bottom) - card.y - 16)
                grafico_battito(sup, zona, r)
        if self.app.errore_rapporto:
            g.testo(sup, t("err_rapporto", e=self.app.errore_rapporto[:120]), 14, g.VERMIGLIO, sx=(x, card.bottom - 40),
                    larghezza=card.w - 72)
        if r.get("onesta"):
            g.testo(sup, t("onesta_domanda") if self.risposta is None else t("onesta_grazie"), 17, g.INCHIOSTRO,
                    sx=(w - 470, h - 270), larghezza=440)
        for p in self.pulsanti:
            p.disegna(sup)


COLORI_GIOCO = {"temari": g.VERMIGLIO, "lanterna": g.ORO, "respiro": g.INDACO}


def nome_mese(m, minuscolo=False):
    s = t("mesi")[m - 1]
    return s.lower() if minuscolo and attuale() != "en" else s[:1].upper() + s[1:]


def data_lunga(dt):
    s = t("diario_data", giorno=t("giorni_lunghi")[dt.weekday()], d=dt.day, mese=nome_mese(dt.month, True),
          anno=dt.year, ora=dt.strftime("%H:%M"))
    return s[:1].upper() + s[1:]


def righe_risultato(r):
    """Le righe della schermata finale, come testo, per il diario."""
    out = []
    k = r.get("modalita")
    if k == "temari":
        out += [t("fine_volo", s=int(r.get("secondi") or 0)), t("fine_punti", n=r.get("punti") or 0)]
        if r.get("palle"):
            out.append(t("fine_palla"))
        if r.get("voto_prima") is not None and r.get("voto_dopo") is not None:
            out.append(t("fine_voto_temari", a=r["voto_prima"], b=r["voto_dopo"]))
    elif k == "lanterna":
        out += [t("fine_luce", s=int(r.get("secondi") or 0)), t("fine_campanelle", n=r.get("campanelle") or 0)]
        if r.get("voto_prima") is not None and r.get("voto_dopo") is not None:
            out.append(t("fine_voto_lanterna", a=r["voto_prima"], b=r["voto_dopo"]))
    else:
        out.append(t("fine_respiro" if r.get("guidato", True) else "fine_libero", m=numero(r.get("minuti", 0), 1)))
        a, b = r.get("bpm_ascolto"), r.get("bpm_fine")
        if a is not None and b is not None:
            out.append(t("fine_bpm", a=f"{a:.0f}", b=f"{b:.0f}", d=scarto(b - a)))
        if r.get("voto_prima") is not None and r.get("voto_dopo") is not None:
            out.append(t("fine_voto", a=r["voto_prima"], b=r["voto_dopo"]))
        rec = r.get("recupero")
        if rec:
            out.append(t("fine_recupero", a=f"{rec['da']:.0f}", r=f"{rec['verso']:.0f}", m=durata_testo(rec["t"]))
                       if rec.get("t") is not None else
                       t("fine_recupero_no", a=f"{rec['da']:.0f}", r=f"{rec['verso']:.0f}"))
        if r.get("cuore_scelto") not in (None, "nessuno"):
            lt = r.get("lucciole_t") or []
            out.append(t("fine_lucciole", n=len(lt), a=sum(1 for _, x in lt if x == "minimo"),
                         b=sum(1 for _, x in lt if x == "ritorno")))
            out.append(t("fine_stelle", n=len(r.get("stelle_t") or [])))
    return out


def grafico_riprese(sup, zona, r):
    """Barre del tempo con il premio in ogni ripresa (Temari e Lanterna), per il diario."""
    ms = [m for m in r.get("manches") or [] if m and m.get("premio_quota") is not None]
    if not ms or zona.h < 120:
        return
    g.riquadro(sup, zona, 242)
    g.testo(sup, t("diario_riprese"), 17, g.INCHIOSTRO, sx=(zona.x + 16, zona.y + 10), grassetto=True)
    a = pygame.Rect(zona.x + 52, zona.y + 48, zona.w - 80, zona.h - 90)
    for v in (0, 50, 100):
        y = a.bottom - a.h * v / 100
        pygame.draw.line(sup, (210, 200, 186), (a.x, y), (a.right, y), 1)
        g.testo(sup, f"{v}%", 13, g.GRIGIO, dx=(a.x - 8, y - 8))
    col = COLORI_GIOCO.get(r.get("modalita"), g.VERMIGLIO)
    n = len(ms)
    larg = min(80, a.w / n * 0.6)
    for i, m in enumerate(ms):
        cx = a.x + a.w * (i + 0.5) / n
        q = max(0.0, min(1.0, m["premio_quota"]))
        bar = pygame.Rect(cx - larg / 2, a.bottom - a.h * q, larg, a.h * q)
        pygame.draw.rect(sup, col, bar, border_radius=4)
        g.testo(sup, f"{round(100 * q)}%", 14, g.INCHIOSTRO, centro=(cx, bar.y - 12))
        g.testo(sup, str(i + 1), 14, g.GRIGIO, centro=(cx, a.bottom + 14))


class Diario(Schermata):
    """Il diario della persona attiva: partite una per una (con la nota), calendario del mese, andamento."""
    def costruisci(self):
        self.tutte = diario.leggi(self.app.imp.dati, self.app.utente) if self.app.utente else \
            {k: [] for k in diario.GIOCHI}
        self.giorni = diario.per_giorno(self.tutte)
        if not hasattr(self, "vista"):
            self.vista = "partite"
            recenti = [(v["quando"], k) for k in diario.GIOCHI for v in self.tutte[k][-1:]]
            self.gioco = max(recenti)[1] if recenti else "temari"
            self.indice = {k: len(self.tutte[k]) - 1 for k in diario.GIOCHI}
            oggi = datetime.now()
            ult = max((v["quando"] for k in diario.GIOCHI for v in self.tutte[k]), default=oggi)
            self.mese = (ult.year, ult.month)
            self.giorno = None
            self.messaggio = ""
        self.campo = None
        self.metti_pulsanti()

    # ---------------------------------------------------------------- pulsanti
    def metti_pulsanti(self):
        w, h = self.w, self.h
        P = []
        x = 48
        for v in ("partite", "calendario", "andamento", "collezione"):
            P.append(g.Pulsante((x, 112, 160, 40), t("diario_" + v), lambda v=v: self.cambia_vista(v),
                                scelto=self.vista == v, piccolo=True))
            x += 170
        if self.vista in ("partite", "andamento"):
            x = w - 48 - 3 * 150 + 10
            for k in diario.GIOCHI:
                P.append(g.Pulsante((x, 112, 140, 40), t("modo_" + k), lambda k=k: self.cambia_gioco(k),
                                    scelto=self.gioco == k, piccolo=True))
                x += 150
        P.append(g.Pulsante((48, h - 68, 150, 44), t("indietro"), lambda: (self.tieni_nota(), self.app.vai(Titolo))))
        v = self.voce()
        if self.vista == "partite" and v is not None:
            n = len(self.tutte[self.gioco])
            i = self.indice[self.gioco]
            P.append(g.Pulsante((w // 2 - 170, h - 68, 60, 44), "←", lambda: self.scorri(-1), attivo=i > 0))
            P.append(g.Pulsante((w // 2 + 110, h - 68, 60, 44), "→", lambda: self.scorri(1), attivo=i < n - 1))
            P.append(g.Pulsante((w - 248, h - 68, 200, 44), t("diario_rapporto"), self.rapporto,
                                attivo=v["rapporto"] is not None))
            P.append(g.Pulsante((w // 2 + 180, h - 68, 230, 44), t("diario_invia"), self.invia, piccolo=True))
            zn = self.zona_nota()
            self.campo = CampoTesto((zn.x, zn.y + 30, zn.w - 190, 40), v["nota"], t("diario_nota_segnaposto"))
            P.append(g.Pulsante((zn.right - 180, zn.y + 30, 180, 40), t("diario_nota_salva"), self.salva_nota,
                                piccolo=True))
        if self.vista == "calendario":
            cal = self.zona_calendario()
            P.append(g.Pulsante((cal.x, 166, 48, 40), "‹", lambda: self.cambia_mese(-1), piccolo=True))
            P.append(g.Pulsante((cal.right - 48, 166, 48, 40), "›", lambda: self.cambia_mese(1), piccolo=True))
            if self.giorno:
                lista = self.zona_lista()
                for j, v_ in enumerate(self.giorni.get(self.giorno, [])[:8]):
                    P.append(g.Pulsante((lista.x + 16, lista.y + 60 + j * 52, lista.w - 32, 44),
                                        f"{v_['quando']:%H:%M}    {t('modo_' + v_['gioco'])}",
                                        lambda v_=v_: self.apri_voce(v_), piccolo=True))
        self.pulsanti = P

    def voce(self):
        lst = self.tutte.get(self.gioco) or []
        i = self.indice.get(self.gioco, -1)
        return lst[i] if 0 <= i < len(lst) else None

    def tieni_nota(self):
        """Una nota scritta e non salvata si salva da sola quando si cambia partita o vista."""
        v = self.voce()
        if self.campo is not None and v is not None and self.campo.valore.strip() != (v["nota"] or ""):
            self.salva_nota()

    def cambia_vista(self, v):
        self.tieni_nota()
        self.vista, self.messaggio = v, ""
        self.metti_pulsanti()

    def cambia_gioco(self, k):
        self.tieni_nota()
        self.gioco, self.messaggio = k, ""
        self.metti_pulsanti()

    def scorri(self, d):
        self.tieni_nota()
        n = len(self.tutte[self.gioco])
        self.indice[self.gioco] = max(0, min(n - 1, self.indice[self.gioco] + d))
        self.messaggio = ""
        self.metti_pulsanti()

    def cambia_mese(self, d):
        self.tieni_nota()
        a, m = self.mese
        m += d
        a, m = (a - 1, 12) if m < 1 else (a + 1, 1) if m > 12 else (a, m)
        self.mese, self.giorno = (a, m), None
        self.metti_pulsanti()

    def apri_voce(self, v):
        self.gioco = v["gioco"]
        self.indice[self.gioco] = self.tutte[self.gioco].index(v)
        self.vista, self.messaggio = "partite", ""
        self.metti_pulsanti()

    def invia(self):
        self.tieni_nota()
        self.app.voce_da_inviare = self.voce()
        self.app.vai(ConsensoDati)

    def rapporto(self):
        v = self.voce()
        if v and v["rapporto"]:
            apri(v["rapporto"])

    def salva_nota(self):
        v = self.voce()
        if not v or self.campo is None:
            return
        try:
            diario.salva_nota(v["file"], self.campo.valore)
            v["nota"] = self.campo.valore.strip()
            self.messaggio = t("diario_nota_salvata")
        except Exception as e:
            self.messaggio = t("diario_nota_errore", e=str(e)[:80])

    # ---------------------------------------------------------------- eventi
    def evento(self, ev):
        if self.campo is not None and self.vista == "partite":
            if self.campo.evento(ev) == "invio":
                self.salva_nota()
                return True
            if self.campo.attivo and ev.type in (pygame.KEYDOWN, pygame.TEXTINPUT):
                return True
        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE:
                self.tieni_nota()
                self.app.vai(Titolo)
                return True
            if self.vista == "partite" and ev.key in (pygame.K_LEFT, pygame.K_RIGHT):
                self.scorri(-1 if ev.key == pygame.K_LEFT else 1)
                return True
        if self.vista == "calendario" and ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
            for giorno, r in self.celle():
                if r.collidepoint(ev.pos) and giorno in self.giorni:
                    self.giorno = giorno
                    self.metti_pulsanti()
                    return True
        return super().evento(ev)

    # ---------------------------------------------------------------- zone
    def zona_card(self):
        return pygame.Rect(48, 170, int(self.w * 0.5), self.h - 170 - 92)

    def zona_destra(self):
        c = self.zona_card()
        return pygame.Rect(c.right + 24, c.y, self.w - c.right - 72, c.h)

    def zona_nota(self):
        d = self.zona_destra()
        return pygame.Rect(d.x, d.bottom - 96, d.w, 96)

    def zona_calendario(self):
        return pygame.Rect(48, 290, int(self.w * 0.56), self.h - 290 - 96)

    def zona_lista(self):
        c = self.zona_calendario()
        return pygame.Rect(c.right + 32, 170, self.w - c.right - 80, self.h - 170 - 92)

    def celle(self):
        import calendar
        a, m = self.mese
        cal = self.zona_calendario()
        settimane = calendar.Calendar(0).monthdatescalendar(a, m)
        cw, ch = cal.w / 7, (cal.h - 30) / len(settimane)
        out = []
        for r_, sett in enumerate(settimane):
            for c_, giorno in enumerate(sett):
                if giorno.month == m:
                    out.append((giorno, pygame.Rect(cal.x + c_ * cw + 2, cal.y + 30 + r_ * ch + 2, cw - 4, ch - 4)))
        return out

    # ---------------------------------------------------------------- disegno
    def disegna(self, sup):
        self.sfondo(sup)
        self.titolo(sup, t("diario"), t("diario_di", nome=self.app.utente or ""))
        getattr(self, "disegna_" + self.vista)(sup)
        for p in self.pulsanti:
            p.disegna(sup)

    def palle_finite(self):
        """Le palle del Temari finite, in ordine, con la data della partita in cui sono state finite."""
        palle = []
        for v in self.tutte.get("temari") or []:
            for _ in range(int(v["risultato"].get("palle", 0) or 0)):
                palle.append(v["quando"])
        return palle

    def disegna_collezione(self, sup):
        w, h = self.w, self.h
        palle = self.palle_finite()
        zona = pygame.Rect(48, 176, w - 96, h - 176 - 92)
        if not palle:
            g.testo(sup, t("diario_collezione_vuota"), 19, g.INK2, sx=(zona.x, zona.y + 20), larghezza=zona.w)
            return
        g.testo(sup, t("diario_collezione_conto", n=len(palle)), 19, g.INCHIOSTRO, sx=(zona.x, zona.y))
        if not hasattr(self, "_collezione") or len(self._collezione) != len(palle):
            self._collezione = [g.Temari(34, i, config.PUNTI_PER_PALLA, config.PUNTI_PER_PALLA).immagine()
                                for i in range(len(palle))]
        passo_x, passo_y = 118, 118
        per_riga = max(1, zona.w // passo_x)
        mesi = t("mesi")
        for i, (im, quando) in enumerate(zip(self._collezione, palle)):
            riga, col = divmod(i, per_riga)
            cx = zona.x + passo_x // 2 + col * passo_x
            cy = zona.y + 90 + riga * passo_y
            if cy > zona.bottom:
                break
            sup.blit(im, im.get_rect(center=(cx, cy)))
            g.testo(sup, f"{quando.day} {mesi[quando.month - 1][:3].lower()} {quando.year}", 14, g.INK2,
                    centro=(cx, cy + 50))

    def disegna_partite(self, sup):
        w, h = self.w, self.h
        v = self.voce()
        card = self.zona_card()
        if v is None:
            g.testo(sup, t("diario_vuoto"), 20, g.INK2, sx=(card.x, card.y + 20))
            return
        r = v["risultato"]
        g.riquadro(sup, card, 240)
        x = card.x + 28
        y = card.y + 22
        pygame.draw.circle(sup, COLORI_GIOCO[v["gioco"]], (x + 8, y + 16), 8)
        y += g.testo(sup, t("modo_" + v["gioco"]), 26, g.INCHIOSTRO, sx=(x + 26, y), tipo="titolo", grassetto=True)
        y += g.testo(sup, data_lunga(v["quando"]), 17, g.INK2, sx=(x, y + 4)) + 4
        info = t("diario_durata", m=durata_testo(v["durata_s"])) if v["durata_s"] else ""
        if v["interrotta"]:
            info = (info + ", " if info else "") + t("diario_interrotta")
        if info:
            y += g.testo(sup, info, 16, g.ORO_TESTO if v["interrotta"] else g.GRIGIO, sx=(x, y + 2)) + 6
        y += 10
        for riga in righe_risultato(r):
            y += g.testo(sup, riga, 18, g.INCHIOSTRO, sx=(x, y), larghezza=card.w - 56) + 6
        spiega = spiega_respiro(r) if v["gioco"] == "respiro" else spiega_partita(r)
        if spiega:
            y += 10
            g.testo(sup, t("spi_titolo"), 17, g.INCHIOSTRO, sx=(x, y), grassetto=True)
            y += 28
            for dim in (16, 15, 14, 13):
                f = g.font(dim)
                if y + len(g.righe_a_capo(spiega, f, card.w - 56)) * f.get_linesize() <= card.bottom - 16:
                    break
            g.testo(sup, spiega, dim, g.INK2, sx=(x, y), larghezza=card.w - 56)
        d = self.zona_destra()
        zg = pygame.Rect(d.x, d.y, d.w, d.h - 96 - 24)
        if v["gioco"] == "respiro":
            if r.get("serie"):
                grafico_battito(sup, zg, r)
        else:
            grafico_riprese(sup, zg, r)
        zn = self.zona_nota()
        g.testo(sup, t("diario_nota"), 17, g.INCHIOSTRO, sx=(zn.x, zn.y), grassetto=True)
        if self.campo is not None:
            self.campo.disegna(sup)
        if self.messaggio:
            g.testo(sup, self.messaggio, 14, g.VERDE_OK, sx=(zn.x, zn.y + 76))
        n = len(self.tutte[self.gioco])
        g.testo(sup, t("diario_n_di", i=self.indice[self.gioco] + 1, n=n), 18, g.INCHIOSTRO,
                centro=(w // 2, h - 46))

    def disegna_calendario(self, sup):
        a, m = self.mese
        cal = self.zona_calendario()
        del_mese = [v for gg, vv in self.giorni.items() if (gg.year, gg.month) == (a, m) for v in vv]
        g.testo(sup, f"{nome_mese(m)} {a}", 26, g.INCHIOSTRO, centro=(cal.centerx, 186), tipo="titolo",
                grassetto=True)
        if del_mese:
            conta = {k: sum(1 for v in del_mese if v["gioco"] == k) for k in diario.GIOCHI}
            giorni_ = len({v["quando"].date() for v in del_mese})
            riass = t("diario_mese", mese=nome_mese(m), anno=a, n=len(del_mese), g=giorni_)
        else:
            conta = {}
            riass = t("diario_mese_vuoto", mese=nome_mese(m), anno=a)
        g.testo(sup, riass, 17, g.INK2, centro=(cal.centerx, 226))
        etichette = [t("modo_" + k) + (f" {conta[k]}" if conta else "") for k in diario.GIOCHI]
        xl = cal.centerx - (sum(g.font(16).size(e)[0] + 60 for e in etichette) - 40) / 2
        for k, et in zip(diario.GIOCHI, etichette):      # legenda con i conteggi del mese
            pygame.draw.circle(sup, COLORI_GIOCO[k], (int(xl + 7), 256), 7)
            g.testo(sup, et, 16, g.INCHIOSTRO, sx=(xl + 20, 246))
            xl += 60 + g.font(16).size(et)[0]
        cw = cal.w / 7
        for i, nome in enumerate(t("giorni_brevi")):
            g.testo(sup, nome, 15, g.GRIGIO, centro=(cal.x + cw * (i + 0.5), cal.y + 14))
        oggi = datetime.now().date()
        for giorno, r in self.celle():
            vv = self.giorni.get(giorno, [])
            sel = giorno == self.giorno
            pygame.draw.rect(sup, (252, 249, 242) if vv else (236, 229, 214), r, border_radius=6)
            pygame.draw.rect(sup, g.VERMIGLIO if sel else (g.INCHIOSTRO if giorno == oggi else (210, 200, 186)), r,
                             3 if sel else (2 if giorno == oggi else 1), border_radius=6)
            g.testo(sup, str(giorno.day), 16, g.INCHIOSTRO if vv else g.GRIGIO, sx=(r.x + 8, r.y + 4),
                    grassetto=bool(vv))
            xk = r.x + 10
            for k in diario.GIOCHI:
                nk = sum(1 for v in vv if v["gioco"] == k)
                if nk:
                    pygame.draw.circle(sup, COLORI_GIOCO[k], (int(xk + 6), int(r.bottom - 14)), 7)
                    if nk > 1:
                        g.testo(sup, str(nk), 12, g.INK2, sx=(xk + 15, r.bottom - 22))
                    xk += 34
        lista = self.zona_lista()
        g.riquadro(sup, lista, 235)
        if self.giorno:
            g.testo(sup, data_lunga(datetime.combine(self.giorno, datetime.min.time())).rsplit(",", 1)[0], 18,
                    g.INCHIOSTRO, sx=(lista.x + 16, lista.y + 18), grassetto=True, larghezza=lista.w - 32)
            if not self.giorni.get(self.giorno):
                g.testo(sup, t("diario_giorno_vuoto"), 16, g.INK2, sx=(lista.x + 16, lista.y + 60))
        else:
            g.testo(sup, t("diario_scegli_giorno"), 17, g.INK2, sx=(lista.x + 16, lista.y + 18),
                    larghezza=lista.w - 32)

    def disegna_andamento(self, sup):
        w, h = self.w, self.h
        k = self.gioco
        lst = self.tutte[k][-20:]
        if len(lst) < 2:
            g.testo(sup, t("diario_and_pochi"), 20, g.INK2, sx=(48, 190))
            return
        valori = [diario.metrica(v) for v in lst]
        top = pygame.Rect(48, 170, w - 96, int((h - 170 - 100) * 0.55))
        bot = pygame.Rect(48, top.bottom + 20, w - 96, h - 100 - top.bottom - 20)
        for z in (top, bot):
            g.riquadro(sup, z, 235)
        g.testo(sup, t("diario_and_" + k), 17, g.INCHIOSTRO,
                sx=(top.x + 16, top.y + 10), grassetto=True)
        a = pygame.Rect(top.x + 60, top.y + 46, top.w - 90, top.h - 84)
        nums = [x for x in valori if x is not None]
        if k == "respiro":
            lo, hi = min(nums + [-2.0]) - 1, max(nums + [2.0]) + 1
        else:
            lo, hi = 0.0, 100.0
        def ya(v_):
            return a.bottom - a.h * (v_ - lo) / max(1e-6, hi - lo)
        n = len(lst)
        cx = lambda i: a.x + a.w * (i + 0.5) / n
        for v_ in ((lo, 0.0, hi) if k == "respiro" else (0, 50, 100)):
            y = ya(v_)
            pygame.draw.line(sup, g.INCHIOSTRO if (k == "respiro" and v_ == 0) else (210, 200, 186), (a.x, y),
                             (a.right, y), 2 if (k == "respiro" and v_ == 0) else 1)
            g.testo(sup, (scarto(v_) if k == "respiro" else f"{v_:.0f}%"), 13, g.GRIGIO,
                    dx=(a.x - 8, y - 8))
        larg = min(40, a.w / n * 0.6)
        col = COLORI_GIOCO[k]
        for i, (v, x_) in enumerate(zip(lst, valori)):
            if x_ is None:
                g.testo(sup, "–", 14, g.GRIGIO, centro=(cx(i), ya(0 if k == "respiro" else lo) - 10))
            else:
                y0, y1 = ya(0 if k == "respiro" else lo), ya(x_)
                bar = pygame.Rect(cx(i) - larg / 2, min(y0, y1), larg, max(2, abs(y1 - y0)))
                c_ = col if not v["interrotta"] else g.mescola(col, g.CARTA, 0.5)
                pygame.draw.rect(sup, c_, bar, border_radius=3)
            if n <= 12 or i % 2 == 0 or i == n - 1:
                g.testo(sup, v["quando"].strftime("%d/%m"), 12, g.GRIGIO, centro=(cx(i), a.bottom + 12))
        if any(v["interrotta"] for v in lst) or None in valori:
            g.testo(sup, t("diario_and_chiaro"), 13, g.GRIGIO, dx=(top.right - 16, top.bottom - 22))
        # medie: ultime 5 contro le 5 prima
        if len(nums) >= 2:
            ultime = [x for x in valori[-5:] if x is not None]
            prima = [x for x in valori[-10:-5] if x is not None]
            fmt = (lambda z: f"{z:+.1f}".replace(".", "," if attuale() != "en" else ".").replace("-", "−")) \
                if k == "respiro" else (lambda z: f"{round(z)}%")
            if ultime and prima:
                g.testo(sup, t("diario_and_media", n=len(ultime), a=fmt(float(np.mean(ultime))), m=len(prima),
                               b=fmt(float(np.mean(prima)))), 15, g.INK2, dx=(top.right - 16, top.y + 12))
        # voti prima e dopo
        g.testo(sup, t("diario_and_voto_" + k), 17, g.INCHIOSTRO, sx=(bot.x + 16, bot.y + 10), grassetto=True)
        b = pygame.Rect(bot.x + 60, bot.y + 44, bot.w - 90, bot.h - 70)
        yb = lambda v_: b.bottom - b.h * v_ / 10
        for v_ in (0, 5, 10):
            pygame.draw.line(sup, (210, 200, 186), (b.x, yb(v_)), (b.right, yb(v_)), 1)
            g.testo(sup, str(v_), 13, g.GRIGIO, dx=(b.x - 8, yb(v_) - 8))
        cxb = lambda i: b.x + b.w * (i + 0.5) / n
        for chiave, colore in (("voto_prima", g.GRIGIO), ("voto_dopo", g.VERMIGLIO)):
            pts = [(cxb(i), yb(v["risultato"].get(chiave))) for i, v in enumerate(lst)
                   if v["risultato"].get(chiave) is not None]
            if len(pts) > 1:
                pygame.draw.lines(sup, colore, False, pts, 2)
            for p_ in pts:
                pygame.draw.circle(sup, colore, (int(p_[0]), int(p_[1])), 5)


class Casella:
    """Casella da spuntare con la sua frase accanto (a capo se serve)."""
    def __init__(self, x, y, larghezza, etichetta, valore=False, al_cambio=None):
        self.x, self.y, self.larghezza = x, y, larghezza
        self.etichetta, self.valore, self.al_cambio = etichetta, valore, al_cambio
        f = g.font(17)
        self.h = max(28, len(g.righe_a_capo(etichetta, f, larghezza - 40)) * f.get_linesize())
        self.r = pygame.Rect(x, y, larghezza, self.h)

    def evento(self, ev):
        if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1 and self.r.collidepoint(ev.pos):
            self.valore = not self.valore
            if self.al_cambio:
                self.al_cambio(self.valore)
            return True
        return False

    def disegna(self, sup):
        q = pygame.Rect(self.x, self.y + 2, 24, 24)
        pygame.draw.rect(sup, g.BIANCO, q, border_radius=4)
        pygame.draw.rect(sup, g.INCHIOSTRO, q, 2, border_radius=4)
        if self.valore:
            pygame.draw.lines(sup, g.VERMIGLIO, False, [(q.x + 5, q.y + 12), (q.x + 10, q.y + 18), (q.x + 19, q.y + 6)], 3)
        g.testo(sup, self.etichetta, 17, g.INCHIOSTRO, sx=(self.x + 36, self.y), larghezza=self.larghezza - 40)


class Segnala(Schermata):
    """Segnalare un problema o proporre un'idea: testo tecnico ripulito, visto per intero prima di uscire dal gioco."""
    def costruisci(self):
        if not hasattr(self, "tipo"):
            self.tipo, self.errori, self.messaggio = "problema", True, ""
            self.campo = CampoTesto((48, 196, 620, 40), "", t("seg_titolo_segnaposto"))
        self.dest = getattr(self.app, "segnala_da", Titolo)
        self.testo = segnala.corpo(self.tipo, self.app, self.errori)
        w, h = self.w, self.h
        self.pulsanti = [
            g.Pulsante((48, 112, 200, 40), t("seg_problema"), lambda: self.scegli("problema"),
                       scelto=self.tipo == "problema", piccolo=True),
            g.Pulsante((258, 112, 200, 40), t("seg_idea"), lambda: self.scegli("suggerimento"),
                       scelto=self.tipo == "suggerimento", piccolo=True),
            g.Pulsante((48, 400, 300, 46), t("seg_github"), self.github, primario=True),
            g.Pulsante((48, 456, 300, 44), t("seg_email"), self.email),
            g.Pulsante((48, 510, 300, 44), t("seg_file"), self.file),
            g.Pulsante((368, 456, 300, 44), t("seg_copia"), self.copia),
            self.indietro(self.dest),
        ]
        self.casella = Casella(48, 260, 620, t("seg_errori"), self.errori, self.cambia_errori)

    def scegli(self, k):
        self.tipo = k
        self.costruisci()

    def cambia_errori(self, v):
        self.errori = v
        self.costruisci()

    def titolo_issue(self):
        return self.campo.valore.strip() or t("seg_titolo_vuoto_" + self.tipo)

    def github(self):
        apri(segnala.url_github(self.tipo, self.titolo_issue(),
                                segnala.corpo(self.tipo, self.app, self.errori, formato="tecnico"),
                                segnala.corpo(self.tipo, self.app, self.errori, formato="markdown")))
        self.messaggio = t("seg_aperto_github")

    def email(self):
        apri(segnala.url_email("Ryōkan: " + self.titolo_issue(), self.testo))
        self.messaggio = t("seg_aperto_email", email=segnala.EMAIL)

    def copia(self):
        ok = segnala.copia(f"{self.titolo_issue()}\n\n{self.testo}\n")
        self.messaggio = t("seg_copiato") if ok else t("seg_copia_no")

    def file(self):
        try:
            p = segnala.salva_testo(self.app.imp, f"{self.titolo_issue()}\n\n{self.testo}\n")
            apri(p.parent)
            self.messaggio = t("seg_salvato", p=p.name)
        except Exception as e:
            self.messaggio = str(e)[:100]

    def evento(self, ev):
        r = self.campo.evento(ev)
        if self.campo.attivo and ev.type in (pygame.KEYDOWN, pygame.TEXTINPUT):
            return True
        if self.casella.evento(ev):
            return True
        if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
            self.app.vai(self.dest)
            return True
        if ev.type == pygame.KEYDOWN and ev.key == pygame.K_c and ev.mod & (pygame.KMOD_CTRL | pygame.KMOD_META):
            self.copia()
            return True
        return super().evento(ev)

    def disegna(self, sup):
        self.sfondo(sup)
        self.titolo(sup, t("segnalazioni"), t("seg_sotto"))
        g.testo(sup, t("seg_titolo_campo"), 17, g.INCHIOSTRO, sx=(48, 168), grassetto=True)
        self.campo.disegna(sup)
        self.casella.disegna(sup)
        g.testo(sup, t("seg_avviso", repo=segnala.DEPOSITO.replace("https://", "")), 15, g.INK2,
                sx=(48, 310), larghezza=620)
        if self.messaggio:
            g.testo(sup, self.messaggio, 15, g.VERDE_OK, sx=(48, 566), larghezza=620)
        box = pygame.Rect(700, 112, self.w - 748, self.h - 112 - 92)
        g.riquadro(sup, box, 240)
        g.testo(sup, t("seg_anteprima"), 17, g.INCHIOSTRO, sx=(box.x + 16, box.y + 12), grassetto=True)
        sup.set_clip(box.inflate(-20, -50).move(0, 20))
        y = box.y + 44
        for riga in self.testo.splitlines():
            y += g.testo(sup, riga or " ", 13, g.INK2, sx=(box.x + 16, y), larghezza=box.w - 32)
            if y > box.bottom:
                break
        sup.set_clip(None)
        for p in self.pulsanti:
            p.disegna(sup)


class ConsensoDati(Schermata):
    """Secondo livello: i dati di una partita per lo sviluppatore, con consenso esplicito e archivio pseudonimizzato."""
    def costruisci(self):
        if not hasattr(self, "fatto"):
            self.voce, self.fatto, self.ok, self.errore = self.app.voce_da_inviare, None, False, ""
        w, h = self.w, self.h
        larga = min(w - 96, 900)
        self.x0 = (w - larga) // 2
        self.larga = larga
        if self.fatto is None:
            self.casella = Casella(self.x0, h - 200, larga, t("cons_spunta"), self.ok, self.spunta)
            self.pulsanti = [
                g.Pulsante((self.x0, h - 68, 150, 44), t("indietro"), lambda: self.app.vai(Diario)),
                g.Pulsante((self.x0 + 170, h - 68, 280, 44), t("cons_informativa"), lambda: self.app.vai(Informativa)),
                g.Pulsante((self.x0 + larga - 300, h - 68, 300, 44), t("cons_prepara"), self.prepara,
                           primario=True, attivo=self.ok),
            ]
        else:
            self.casella = None
            self.pulsanti = [
                g.Pulsante((self.x0, h - 68, 150, 44), t("diario"), lambda: self.app.vai(Diario)),
                g.Pulsante((self.x0 + 170, h - 68, 260, 44), t("cons_cartella"), lambda: apri(self.fatto[0].parent)),
                g.Pulsante((self.x0 + larga - 300, h - 68, 300, 44), t("cons_email"), self.email, primario=True),
            ]

    def spunta(self, v):
        self.ok = v
        self.costruisci()

    def prepara(self):
        try:
            self.fatto = segnala.prepara_archivio(self.app.imp, self.voce["file"], self.voce["gioco"])
            apri(self.fatto[0].parent)
        except Exception as e:
            self.errore = str(e)[:120]
        self.costruisci()

    def email(self):
        p, codice = self.fatto
        apri(segnala.url_email(f"Ryōkan: dati {codice}", t("cons_email_corpo", file=p.name)))

    def evento(self, ev):
        if self.casella is not None and self.casella.evento(ev):
            return True
        if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
            self.app.vai(Diario)
            return True
        return super().evento(ev)

    def disegna(self, sup):
        self.sfondo(sup)
        v = self.voce
        self.titolo(sup, t("cons_titolo"), t("modo_" + v["gioco"]) + ", " + data_lunga(v["quando"]))
        y = 130
        if self.fatto is None:
            for par in t("cons_testo"):
                y += g.testo(sup, par, 17, g.INK2, sx=(self.x0, y), larghezza=self.larga) + 10
            self.casella.disegna(sup)
            if self.errore:
                g.testo(sup, self.errore, 15, g.VERMIGLIO, sx=(self.x0, self.h - 110), larghezza=self.larga)
        else:
            p, codice = self.fatto
            for par in [x.format(file=p.name, email=segnala.EMAIL) for x in t("cons_fatto")]:
                y += g.testo(sup, par, 18, g.INCHIOSTRO, sx=(self.x0, y), larghezza=self.larga) + 12
        for b in self.pulsanti:
            b.disegna(sup)


class Impostazioni(Schermata):
    """Due colonne con i loro titoletti: a sinistra la partita (durate, compito, livello) e le opzioni per lo sviluppo,
    a destra lingua e suono, scheda e dati."""
    def costruisci(self):
        imp = self.app.imp
        w = self.w
        vecchia_porta = self.campo_porta.valore if hasattr(self, "campo_porta") else imp["porta"]
        vecchi_dati = self.campo_dati.valore if hasattr(self, "campo_dati") else imp["cartella_dati"]
        self.pulsanti = []
        if not hasattr(self, "porte"):
            self.porte = porte_seriali()
        self.righe = []                 # (etichetta, valore, x, y, x_valore)
        self.titoletti = []
        self.interruttori = []
        L0, LC, R0 = 60, 330, 720
        RC = R0 + 190

        def passo(chiave, d, lo, hi, tipo=float):
            def f():
                imp[chiave] = tipo(round(min(hi, max(lo, imp[chiave] + d)), 2))
                imp.salva()
                self.app.suoni.aggiorna(imp)
                self.costruisci()
            return f

        def regolatore(et, valore, chiave, d, lo, hi, tipo, x, xc, y):
            self.righe.append((et, valore, x, y, xc + 52))
            self.pulsanti.append(g.Pulsante((xc, y - 5, 40, 32), "−", passo(chiave, -d, lo, hi, tipo), piccolo=True))
            self.pulsanti.append(g.Pulsante((xc + 164, y - 5, 40, 32), "+", passo(chiave, d, lo, hi, tipo), piccolo=True))

        y = 108
        self.titoletti.append((t("imp_sez_partita"), L0, y))
        y += 46
        regolatore(t("imp_manche"), str(imp["manche"]), "manche", 1, 1, 8, int, L0, LC, y)
        y += 42
        regolatore(t("imp_manche_min"), f"{imp['manche_minuti']:g}", "manche_minuti", 0.5, 1, 10, float, L0, LC, y)
        y += 42
        regolatore(t("imp_riposo"), f"{imp['riposo_s']:g} s", "riposo_s", 10, 40, 180, int, L0, LC, y)
        y += 42
        regolatore(t("imp_respiro"), f"{imp['respiro_minuti']:g} min", "respiro_minuti", 1, 2, 30, int, L0, LC, y)
        y += 50
        self.righe.append((t("imp_compito"), "", L0, y, 0))
        y += 30
        for i, k in enumerate(("parole", "categorie", "numeri")):
            self.pulsanti.append(g.Pulsante((L0 + i * 196, y, 188, 34), t("compito_" + k),
                                            lambda k=k: self.scegli_compito(k), piccolo=True, scelto=imp["compito"] == k))
        y += 52
        self.righe.append((t("imp_difficolta"), "", L0, y, 0))
        y += 30
        for i, k in enumerate(("facile", "normale", "difficile")):
            self.pulsanti.append(g.Pulsante((L0 + i * 196, y, 188, 34), t("diff_" + k),
                                            lambda k=k: self.scegli("difficolta", k), piccolo=True,
                                            scelto=imp.get("difficolta", "normale") == k))
        y += 66
        self.titoletti.append((t("imp_sez_avanzate"), L0, y))
        y += 44
        self.interruttori.append(("collaudo", t("imp_collaudo"), pygame.Rect(L0, y, 580, 34)))
        y += 44
        y = 108
        self.titoletti.append((t("imp_sez_suono"), R0, y))
        y += 46
        for i, (cod, nome) in enumerate(LINGUE.items()):
            self.pulsanti.append(g.Pulsante((R0 + i * 148, y - 5, 140, 34), nome,
                                            lambda c=cod: self.app.cambia_lingua(c, Impostazioni),
                                            piccolo=True, scelto=cod == attuale()))
        y += 48
        regolatore(t("imp_volume"), f"{round(imp['volume'] * 10)}", "volume", 0.1, 0, 1, float, R0, RC, y)
        y += 44
        for i, (k, et) in enumerate((("musica", t("imp_musica")), ("ambiente", t("imp_ambiente")),
                                     ("respiro_tono", t("imp_tono")), ("schermo_intero", t("imp_schermo")))):
            self.interruttori.append((k, et, pygame.Rect(R0 + (i % 2) * 300, y + (i // 2) * 44, 290, 34)))
        y += 112
        self.titoletti.append((t("imp_sez_scheda"), R0, y))
        y += 46
        self.righe.append((t("imp_porta"), "", R0, y, 0))
        self.campo_porta = CampoTesto((RC, y - 6, 170, 36), vecchia_porta)
        for i, (dev, _) in enumerate(self.porte[:2]):
            self.pulsanti.append(g.Pulsante((RC + 180 + i * 112, y - 5, 106, 34), dev,
                                            lambda d=dev: self.usa_porta(d), piccolo=True,
                                            scelto=dev == self.campo_porta.valore))
        if not self.porte:
            self.righe.append(("", t("imp_porte_viste", p=t("imp_nessuna_porta")), R0, y, RC + 180))
        y += 46
        self.righe.append((t("imp_rete"), "", R0, y, 0))
        for i, hz in enumerate((50, 60)):
            self.pulsanti.append(g.Pulsante((RC + i * 118, y - 5, 110, 34), f"{hz} Hz",
                                            lambda hz=hz: self.scegli("rete_hz", hz), piccolo=True,
                                            scelto=int(imp.get("rete_hz", 50)) == hz))
        y += 46
        self.righe.append((t("imp_dati"), "", R0, y, 0))
        self.campo_dati = CampoTesto((RC, y - 6, w - 60 - RC, 36), vecchi_dati, str(config.cartella_dati_predefinita()))
        if imp["collaudo"]:
            # prove dello sviluppatore: colonna destra, sotto la scheda, ognuna con una riga che dice che cosa fa
            y += 58
            self.titoletti.append((t("imp_sez_prove"), R0, y))
            y += 46
            self.y_collaudo, self.x_rigioco = y, R0
            self.pulsanti.append(g.Pulsante((R0, y, 220, 34), t("imp_onesta"), self.inverti_onesta, piccolo=True,
                                            scelto=self.app.onesta_prossima))
            y += 62
            self.pulsanti.append(g.Pulsante((R0, y, 40, 34), "‹", lambda: self.scegli_rigioco(1), piccolo=True))
            self.pulsanti.append(g.Pulsante((R0 + 48, y, 40, 34), "›", lambda: self.scegli_rigioco(-1), piccolo=True))
            self.pulsanti.append(g.Pulsante((R0 + 96, y, 124, 34), t("imp_rigioco_nessuna"),
                                            lambda: self.scegli_rigioco(0), piccolo=True,
                                            attivo=self.app.file_rigioco is not None))
        self.pulsanti.append(g.Pulsante((48, self.h - 68, 240, 44), t("salva_esci"), self.esci, primario=True))
        self.pulsanti.append(g.Pulsante((304, self.h - 68, 300, 44), t("apri_dati"), lambda: apri(self.app.imp.dati)))

    def scegli(self, chiave, valore):
        self.app.imp[chiave] = valore
        self.app.imp.salva()
        if chiave == "rete_hz":
            segnale.imposta_rete(valore)
        self.costruisci()
    def scegli_compito(self, k):
        self.app.imp["compito"] = k
        self.app.imp.salva()
        self.costruisci()

    def usa_porta(self, dev):
        self.campo_porta.valore = dev
        self.costruisci()

    def inverti(self, k):
        self.app.imp[k] = not self.app.imp[k]
        self.app.imp.salva()
        self.app.suoni.aggiorna(self.app.imp)
        if k == "musica":
            self.app.suoni.musica(self.app.imp["musica"])
        if k == "schermo_intero":
            self.app.applica_schermo()
        self.costruisci()

    def inverti_onesta(self):
        self.app.onesta_prossima = not self.app.onesta_prossima
        self.costruisci()

    def candidati_rigioco(self):
        """Le registrazioni EEG delle partite di Temari e Lanterna della persona, dalla piu' recente. Prima la ricerca
        prendeva qualunque CSV con un JSON accanto, anche le tarature degli artefatti."""
        base = self.app.imp.dati
        cand = []
        for cart in ("ryokan-temari", "ryokan-lanterna"):
            for d in (base / self.app.utente / cart, base / cart / self.app.utente):
                if d.is_dir():
                    cand += [c for c in d.glob("**/*.csv") if c.with_suffix(".json").exists()
                             and not c.name.endswith(("_feedback.csv", "_battito.csv", "_rr.csv", "_eventi.csv"))]
        return sorted(set(cand), key=lambda p: p.stat().st_mtime, reverse=True)

    def scegli_rigioco(self, passo=1):
        """‹ va alla registrazione piu' vecchia, › alla piu' recente, 0 toglie il rigioco."""
        cand = self.candidati_rigioco()
        if passo == 0 or not cand:
            self.app.file_rigioco = None
        elif self.app.file_rigioco in cand:
            self.app.file_rigioco = cand[(cand.index(self.app.file_rigioco) + passo) % len(cand)]
        else:
            self.app.file_rigioco = cand[0]
        self.costruisci()

    def esci(self):
        imp = self.app.imp
        imp["porta"] = self.campo_porta.valore.strip() or imp["porta"]
        imp["cartella_dati"] = self.campo_dati.valore.strip()
        imp.salva()
        self.app.vai(Titolo)

    def evento(self, ev):
        self.campo_porta.evento(ev)
        self.campo_dati.evento(ev)
        if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
            for k, _, r in getattr(self, "interruttori", []):
                if r.collidepoint(ev.pos):
                    self.inverti(k)
                    return True
        return super().evento(ev)

    def disegna(self, sup):
        self.sfondo(sup)
        self.titolo(sup, t("impostazioni"))
        for et, x, y in self.titoletti:
            g.testo(sup, et, 21, g.INCHIOSTRO, sx=(x, y), tipo="titolo", grassetto=True)
            pygame.draw.line(sup, (206, 196, 182), (x, y + 32), (x + 586, y + 32), 1)
        for et, val, x, y, xv in self.righe:
            g.testo(sup, et, 18, g.INCHIOSTRO, sx=(x, y))
            if val:
                if xv and et:
                    g.testo(sup, val, 18, g.INCHIOSTRO, centro=(xv + 50, y + 11))
                else:
                    g.testo(sup, val, 15, g.INK2, sx=(xv, y + 2), larghezza=self.w - xv - 60)
        self.campo_porta.disegna(sup)
        self.campo_dati.disegna(sup)
        for k, et, r in self.interruttori:
            acceso = bool(self.app.imp[k])
            pista = pygame.Rect(r.x, r.centery - 11, 40, 22)
            pygame.draw.rect(sup, g.INCHIOSTRO if acceso else (196, 188, 176), pista, border_radius=11)
            g.cerchio_aa(sup, g.BIANCO, (pista.right - 11 if acceso else pista.x + 11, pista.centery), 8)
            g.testo(sup, et, 17, g.INCHIOSTRO if acceso else g.INK2, sx=(r.x + 52, r.centery - 12),
                    larghezza=r.w - 56)
        if self.app.imp["collaudo"]:
            x_, y_ = self.x_rigioco, self.y_collaudo
            L_ = self.w - 60 - (x_ + 236)
            g.testo(sup, t("imp_onesta_spiega"), 15, g.INK2, sx=(x_ + 236, y_ - 2), larghezza=L_)
            f = self.app.file_rigioco
            if f is not None:
                quando = datetime.fromtimestamp(f.stat().st_mtime)
                gioco = "Temari" if "temari" in str(f) else "Lanterna"
                et = f"{gioco}, {quando.day}/{quando.month} {quando:%H:%M}"
            else:
                et = t("imp_rigioco_nessuna")
            g.testo(sup, t("imp_rigioco") + ": " + et, 17, g.INCHIOSTRO, sx=(x_ + 236, y_ + 62))
            g.testo(sup, t("imp_rigioco_spiega"), 15, g.INK2, sx=(x_ + 236, y_ + 88), larghezza=L_)
        for p in self.pulsanti:
            p.disegna(sup)


class Pagina(Schermata):
    """Testo lungo con scorrimento (Crediti, Come si gioca). I collegamenti si aprono con un clic."""
    chiave = ""
    titolo_chiave = ""

    def costruisci(self):
        self.y = 0
        self.pulsanti = [self.indietro(Titolo)]
        self.collegamenti = []

    def distribuisci(self):
        """I pulsanti in basso occupano tutta la larghezza, alla stessa misura."""
        bb = [p for p in self.pulsanti if p.r.y >= self.h - 80]
        if len(bb) > 1:
            gap = 16
            L = (self.w - 96 - gap * (len(bb) - 1)) / len(bb)
            for i, p in enumerate(sorted(bb, key=lambda p: p.r.x)):
                p.r = pygame.Rect(int(48 + i * (L + gap)), self.h - 68, int(L), 44)
        self._distribuiti = True

    def evento(self, ev):
        if ev.type == pygame.MOUSEWHEEL:
            self.y = min(0, self.y + ev.y * 40)
            return True
        if ev.type == pygame.KEYDOWN and ev.key in (pygame.K_DOWN, pygame.K_PAGEDOWN):
            self.y -= 120
        if ev.type == pygame.KEYDOWN and ev.key == pygame.K_HOME:
            self.y = 0
        if ev.type == pygame.KEYDOWN and ev.key in (pygame.K_UP, pygame.K_PAGEUP):
            self.y = min(0, self.y + 120)
        if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
            for r, url in self.collegamenti:
                if r.collidepoint(ev.pos):
                    apri(url)
                    return True
        return super().evento(ev)

    def disegna(self, sup):
        self.sfondo(sup)
        # il testo parte dal margine del titolo e occupa lo schermo; il corpo cresce con la larghezza, cosi' le righe
        # restano leggibili anche a schermo intero
        area = pygame.Rect(48, 100, self.w - 96 - 40, self.h - 190)
        if not getattr(self, "_distribuiti", False):
            self.distribuisci()
        sup.set_clip(area)
        y = area.y + self.y
        self.collegamenti = []
        for par in t(self.chiave):
            if par.startswith("# "):
                y += 10
                y += g.testo(sup, par[2:], 24, g.INCHIOSTRO, sx=(area.x, y), tipo="titolo", grassetto=True) + 6
            elif re.match(r"^\d+\. ", par):            # passo numerato: numero a margine, testo rientrato
                n_, resto = par.split(" ", 1)
                g.testo(sup, n_, 19, g.VERMIGLIO, sx=(area.x, y), grassetto=True)
                y += g.testo(sup, resto, 19, g.INK2, sx=(area.x + 30, y), larghezza=area.w - 50) + 8
            elif par.startswith("http"):
                f = g.font(19)
                img = f.render(par, True, g.INDACO)
                sup.blit(img, (area.x, y))
                pygame.draw.line(sup, g.INDACO, (area.x, y + img.get_height() - 2), (area.x + img.get_width(), y + img.get_height() - 2))
                self.collegamenti.append((pygame.Rect(area.x, y, img.get_width(), img.get_height()), par))
                y += img.get_height() + 6
            else:
                y += g.testo(sup, par, 19, g.INK2, sx=(area.x, y), larghezza=area.w - 20) + 12
        sup.set_clip(None)
        # niente spazio vuoto in fondo: l'ultimo paragrafo si ferma al bordo basso dell'area
        altezza = y - (area.y + self.y)
        self.y = max(self.y, min(0, area.h - altezza - 20))
        self.titolo(sup, t(self.titolo_chiave))
        if altezza > area.h:                           # barra di scorrimento sottile al margine destro del testo
            bx = area.right + 24
            pygame.draw.line(sup, (214, 204, 190), (bx, area.y), (bx, area.bottom), 2)
            hh = max(30, int(area.h * area.h / altezza))
            yb = area.y + int((area.h - hh) * min(1.0, -self.y / max(1, altezza - area.h + 20)))
            pygame.draw.line(sup, g.INK2, (bx, yb), (bx, yb + hh), 3)
        for p in self.pulsanti:
            p.disegna(sup)


class Informativa(Pagina):
    chiave = "informativa_testo"
    titolo_chiave = "cons_informativa"

    def costruisci(self):
        super().costruisci()
        self.pulsanti = [self.indietro(ConsensoDati if getattr(self.app, "voce_da_inviare", None) else Titolo)]


class Crediti(Pagina):
    chiave = "crediti_testo"
    titolo_chiave = "crediti"

    def costruisci(self):
        super().costruisci()
        self.pulsanti.append(g.Pulsante((214, self.h - 68, 300, 44), t("seg_pulsante"), self.segnala))
        self.pulsanti.append(g.Pulsante((524, self.h - 68, 260, 44), t("cons_informativa"), self.informativa))

    def disegna(self, sup):
        super().disegna(sup)
        g.testo(sup, t("versione", v=__version__), 15, g.INK2, dx=(self.w - 104, 40))

    def informativa(self):
        self.app.voce_da_inviare = None
        self.app.vai(Informativa)

    def segnala(self):
        self.app.segnala_da = Crediti
        self.app.vai(Segnala)


class Guida(Pagina):
    chiave = "guida_testo"
    titolo_chiave = "come_si_gioca"

    def costruisci(self):
        super().costruisci()
        doc = trova_guida()
        if doc is not None:
            self.pulsanti.append(g.Pulsante((214, self.h - 68, 340, 44), t("guida_apri"), lambda: apri(doc)))
        self.pulsanti.append(g.Pulsante((574, self.h - 68, 300, 44), t("seg_pulsante"), self.segnala))

    def segnala(self):
        self.app.segnala_da = Guida
        self.app.vai(Segnala)


# ====================================================================== applicazione
class App:
    def __init__(self, simula=False):
        self.imp = config.Impostazioni()
        segnale.imposta_rete(self.imp.get("rete_hz", 50))
        imposta(self.imp["lingua"])
        pygame.init()
        self.schermo_vero = misure_schermo()          # da leggere prima di aprire la finestra
        pygame.display.set_caption("Ryōkan")
        try:
            icona = pygame.Surface((64, 64), pygame.SRCALPHA)
            icona.blit(g.Temari(30, 0, 48).immagine(), (0, 0))
            pygame.display.set_icon(icona)
        except Exception:
            pass
        self.applica_schermo()
        self.suoni = Suoni(self.imp["volume"], self.imp["ambiente"])
        g.Pulsante.suono = self.suoni.clic
        self.utente = self.imp.get("utente") or ""
        if self.utente and self.utente.lower() not in [u["nome"].lower() for u in config.carica_utenti(self.imp)]:
            self.utente = ""
        self.ultima_modalita, self.ultima_sorgente, self.ultimo_cuore = "temari", "casco", "fascia"
        self.sorgente = None
        self.modalita = "temari"
        self.elettrodi, self.pinza, self.mascella = None, None, None
        self.soglie_artefatti, self.info_taratura = None, {"saltata": True}
        self.contatti = []
        self.risultato = None
        self.ultimo_salvataggio = None
        self.errore_rapporto = ""
        self.onesta_prossima = False
        self.file_rigioco = None
        self.prossima = None
        self.attiva = Titolo(self)
        self.suoni.musica(self.imp["musica"])
        self.continua = True

    def applica_schermo(self):
        if self.imp["schermo_intero"]:
            fin = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        else:
            fin = pygame.display.set_mode(dimensioni_finestra(self.schermo_vero), pygame.RESIZABLE)
        self.imposta_tela(fin)

    def imposta_tela(self, finestra):
        """Tela logica su cui disegnano le schermate: uguale alla finestra, o piu' piccola/grande e poi scalata."""
        self.finestra = finestra
        w, h = finestra.get_size()
        self.k = fattore_scala(w, h)
        if self.k == 1.0:
            self.schermo = finestra
        else:
            self.schermo = pygame.Surface((round(w / self.k), round(h / self.k))).convert()
        g.svuota_cache()
        if hasattr(self, "attiva"):
            # Le schermate che misurano o registrano (prova dei compiti, taratura, controllo del contatto,
            # collegamento, fine partita) non si ricreano con F11 o col cambio di finestra, perche' ricrearle
            # perderebbe la registrazione in corso. Si ridispongono solo scena e pulsanti.
            a = self.attiva
            if isinstance(a, (Gioco, Respiro, ProvaCompiti, Taratura, Contatto, Collega, Fine)):
                if hasattr(a, "scena"):
                    a.scena.ridimensiona(pygame.Rect(0, 56, self.schermo.get_width(), self.schermo.get_height() - 56))
                if hasattr(a, "metti_pulsanti"):
                    a.metti_pulsanti()
            else:
                self.attiva = type(a)(self)

    def evento_logico(self, ev):
        """Le coordinate del mouse arrivano in pixel della finestra: si riportano sulla tela logica."""
        if self.k != 1.0 and ev.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP):
            d = dict(ev.dict)
            d["pos"] = (int(ev.pos[0] / self.k), int(ev.pos[1] / self.k))
            if "rel" in d:
                d["rel"] = (int(ev.rel[0] / self.k), int(ev.rel[1] / self.k))
            return pygame.event.Event(ev.type, d)
        return ev

    def mostra(self):
        if self.k != 1.0:
            dim = self.finestra.get_size()
            if self.k == int(self.k):                    # 2x, 3x: ingrandimento netto
                pygame.transform.scale(self.schermo, dim, self.finestra)
            else:
                pygame.transform.smoothscale(self.schermo, dim, self.finestra)
        pygame.display.flip()

    def cambia_schermo_intero(self):
        self.imp["schermo_intero"] = not self.imp["schermo_intero"]
        self.imp.salva()
        self.applica_schermo()

    def vai(self, classe):
        try:
            pygame.key.stop_text_input()      # niente indicatore di scrittura di Windows fuori dai campi di testo
        except Exception:
            pass
        self.attiva = classe(self)
        self.suoni.musica(classe.musica and self.imp["musica"])

    def vai_dopo(self, classe):
        self.prossima = classe          # chiamato da un thread: il cambio avviene nel ciclo principale

    def cambia_lingua(self, cod, dest=None):
        imposta(cod)
        self.imp["lingua"] = cod
        self.imp.salva()
        self.vai(dest or Titolo)

    def montaggio_attivo(self):
        """Montaggio senza gli elettrodi segnati come non montati (solo quelli di config.TOGLIBILI): i loro canali
        non si accendono sulla scheda e non entrano nelle misure."""
        el = self.elettrodi or {}
        return {ch: pos for ch, pos in self.imp.montaggio().items()
                if not (pos in config.TOGLIBILI and el.get(pos) == "tolto")}

    def chiudi_sorgente(self):
        if self.sorgente is not None:
            try:
                self.sorgente.chiudi()
            except Exception:
                pass
        self.sorgente = None

    def avvia_percorso(self, modalita, sorgente):
        self.modalita = modalita
        self.contatti, self.mascella = [], None
        self.soglie_artefatti, self.info_taratura = None, {"saltata": True}
        self.errore_rapporto = ""
        if sorgente == "casco":
            self.vai(Preparazione)
            return
        self.chiudi_sorgente()
        self.elettrodi, self.pinza = None, None
        if modalita == "respiro" and sorgente != "demo_casco":     # respiro senza casco: solo il battito
            self.vai(Respiro)
            return
        mont = self.montaggio_attivo()
        if sorgente == "rigioco" and self.file_rigioco and modalita != "prova_compiti":
            s = Rigioco(self.file_rigioco, mont)
        else:
            s = Dimostrazione(mont)
        s.collega()
        self.sorgente = s
        self.vai(self.schermata_gioco())

    def schermata_gioco(self):
        return {"prova_compiti": ProvaCompiti, "respiro": Respiro}.get(self.modalita, Gioco)

    def prendi_onesta(self):
        """Premi registrati di una partita precedente (stessa modalita') per la prova di onesta'."""
        self.onesta_prossima = False
        cart = self.imp.dati / self.utente
        fb = sorted(cart.glob(f"ryokan-{self.modalita}*/**/*_feedback.csv"), key=lambda p: p.stat().st_mtime)
        for p in reversed(fb):
            try:
                import csv as _csv
                righe = [int(r["premio"]) for r in _csv.DictReader(open(p, encoding="utf-8")) if r["fase"] == "manche"]
                if len(righe) > 100:
                    return righe
            except Exception:
                pass
        return None

    def esci(self):
        self.continua = False

    def esegui(self):
        orologio = pygame.time.Clock()
        try:
            while self.continua:
                dt = orologio.tick(30) / 1000.0
                for ev in pygame.event.get():
                    if ev.type == pygame.QUIT and not isinstance(self.attiva, Gioco):
                        self.continua = False
                    elif ev.type == pygame.VIDEORESIZE and not self.imp["schermo_intero"]:
                        self.imposta_tela(pygame.display.set_mode((max(640, ev.w), max(400, ev.h)), pygame.RESIZABLE))
                    elif ev.type == pygame.KEYDOWN and ev.key == pygame.K_F11:
                        self.cambia_schermo_intero()
                    elif ev.type == pygame.KEYDOWN and ev.key == pygame.K_F1 and not isinstance(self.attiva, Gioco):
                        doc = trova_guida()
                        if doc is not None:
                            apri(doc)
                    else:
                        self.attiva.evento(self.evento_logico(ev))
                self.attiva.aggiorna(dt)
                if self.prossima is not None:
                    c, self.prossima = self.prossima, None
                    self.vai(c)
                self.attiva.disegna(self.schermo)
                self.mostra()
        finally:
            self.chiudi_sorgente()
            try:
                self.suoni.ferma_tutto()
            except Exception:
                pass
            pygame.quit()


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(prog="ryokan", description="Ryōkan - gioco con la NeuroPawn Knight Board")
    ap.add_argument("--versione", action="store_true")
    a = ap.parse_args(argv)
    if a.versione:
        print("Ryokan", __version__)
        return
    try:
        App().esegui()
    except Exception:
        # con pythonw (versione portatile) non c'e' una finestra dei messaggi: l'errore va in un file
        import traceback
        p = config.cartella_utente_sistema() / "errori.log"
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "a", encoding="utf-8") as f:
            f.write(f"\n--- {datetime.now().isoformat(timespec='seconds')} Ryokan {__version__}\n")
            traceback.print_exc(file=f)
        traceback.print_exc()
        sys.exit(1)
