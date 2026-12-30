# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Schermate per la guida di Ryōkan, in una lingua: python strumenti/schermate_guida.py it [parti] [cartella_dati]
Gioca davvero con il segnale simulato e salva le schermate in <cartella dello script>/schermate/<lingua>.
Il controllo del contatto usa le righe di un controllo vero (guida/contatto_esempio.json). La schermata del Diario
usa una cartella di dati con partite vere (terzo argomento, o la variabile RYOKAN_DATI_DIARIO): senza, la salta."""
import json, os, sys, time
os.environ["SDL_VIDEODRIVER"] = "dummy"; os.environ["SDL_AUDIODRIVER"] = "dummy"
L = sys.argv[1]
PARTI = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else ["menu", "taratura", "temari", "lanterna",
                                                                          "respiro", "diario"]
DATI_DIARIO = sys.argv[3] if len(sys.argv) > 3 else os.environ.get("RYOKAN_DATI_DIARIO")
BASE = os.path.dirname(os.path.abspath(__file__))
B = f"{BASE}/schermate/{L}"; os.makedirs(B, exist_ok=True)
os.environ["RYOKAN_CONFIG"] = f"{BASE}/schermate/cfg_{L}"
sys.path.insert(0, os.path.dirname(BASE))
import pygame
from ryokan import app as A
A.segno_modo = lambda *a, **k: None    # niente etichetta «PROVA SENZA CASCO» nelle schermate della guida
_t = A.t                                # ne' i promemoria della dimostrazione nella taratura
A.t = lambda chiave_, **kw: "" if chiave_ in ("tar_demo_pigro", "tar_demo_tasti") else _t(chiave_, **kw)
A.dimensioni_finestra = lambda *a: (1366, 768)
a = A.App(); a.imp["cartella_dati"] = f"{BASE}/schermate/dati_{L}"; a.cambia_lingua(L)
a.imp["musica"] = False
NOME = {"it": "Davide", "en": "Davide", "fr": "Davide", "es": "Davide"}[L]
a.utente = NOME
c = pygame.time.Clock()


def foto(nome):
    a.attiva.disegna(a.schermo)
    pygame.image.save(a.schermo, f"{B}/{nome}.png")
    print("foto", nome, flush=True)


def premi(k):
    a.attiva.evento(pygame.event.Event(pygame.KEYDOWN, key=k, mod=0, unicode=""))


if "menu" in PARTI:
    a.vai(A.Titolo); foto("01_titolo")
    a.imp["collaudo"] = True
    A.porte_seriali = lambda: [("COM5", "USB Serial Device"), ("COM3", "Bluetooth")]
    vecchia, a.imp["cartella_dati"], a.imp["porta"] = a.imp["cartella_dati"], "C:\\Users\\Davide\\Documents\\Ryokan\\dati", "COM5"
    a.vai(A.Impostazioni); foto("02_impostazioni")
    a.imp["cartella_dati"] = vecchia
    a.imp["collaudo"] = False
    a.modalita = "temari"; a.vai(A.Modalita); foto("03_modalita")
    a.vai(A.Preparazione); foto("04_casco")
    a.modalita = "lanterna"; a.vai(A.Preparazione); p = a.attiva
    while p.el.get("AF8") != "tolto":
        p.cambia("AF8")
    foto("04b_casco_lanterna_af8_tolto")
    p.cambia("AF8")
    a.vai(A.Contatto); co = a.attiva
    co.righe = json.load(open(f"{BASE}/guida/contatto_esempio.json", encoding="utf-8"))["righe"]
    co.ok = False; co.fase = "fatto"; co.identici = False; co.ronzio_ovunque = False; co.altra_rete = False
    co.metti_pulsanti(); foto("05_contatto")

if "taratura" in PARTI:
    s = A.Dimostrazione(a.montaggio_attivo()); s.collega(); a.sorgente = s
    a.mascella = None
    a.vai(A.Taratura); ta = a.attiva
    ta.avvia("breve")
    t0 = time.time(); esito_fatto = False
    while time.time() - t0 < 400:
        dt = c.tick(30) / 1000
        if a.attiva is not ta:
            break
        nome = ta.passi[ta.i]["nome"] if ta.i < len(ta.passi) else ""
        s.pigro = (nome == "deglutizione")
        if ta.stato == "passo" and ta.attesa:
            premi(pygame.K_SPACE)
        if ta.stato == "esito":
            if not esito_fatto:
                foto("06_taratura_esito"); esito_fatto = True
            premi(pygame.K_SPACE)
        ta.aggiorna(dt)
        if ta.stato not in ("passo", "esito"):
            break
    ta.disegna(a.schermo); foto("07_taratura_riassunto")
    a.sorgente = None


def fine_attesa():
    """La schermata finale mostra prima i segni guadagnati, poi il biglietto: si aspetta il biglietto."""
    for _ in range(90):
        a.attiva.aggiorna(0.1); time.sleep(0.1)
    premi(pygame.K_SPACE)
    for _ in range(10):
        a.attiva.aggiorna(0.1); time.sleep(0.05)


def gioca(modo):
    a.imp.update({"manche": 2, "manche_minuti": 1.0, "riposo_s": 40, "difficolta": "normale"})
    a.modalita = modo
    s = A.Dimostrazione(a.montaggio_attivo()); s.collega(); a.sorgente = s
    a.vai(A.Gioco); g_ = a.attiva; g_.demo = False
    t0 = time.time(); fatte = set(); t_voto = 0
    while time.time() - t0 < 500:
        dt = c.tick(30) / 1000
        if type(a.attiva).__name__ != "Gioco":
            break
        p = g_.partita
        if getattr(g_, "voto", None):                  # voto prima e dopo la partita
            if time.time() - t_voto > 1:
                t_voto = time.time(); g_.voto_preso(5 if g_.voto == "prima" else 7)
            continue
        if p.fase == "istruzioni" and "istr" not in fatte:
            fatte.add("istr"); foto(f"10_{modo}_istruzioni")
        if p.fase in ("pronto", "istruzioni") or (p.fase == "pausa" and p.tempo_fase() > 3):
            if p.fase == "pausa" and getattr(g_, "rivedi", None):
                premi(pygame.K_SPACE)                    # salta il rivedere i punti
            if p.fase == "pausa" and "pausa" not in fatte:
                fatte.add("pausa"); foto(f"12_{modo}_pausa")
            premi(pygame.K_SPACE)
        if modo == "temari":
            s.rilassamento = 0.85 if p.fase == "manche" else 0.45
        else:
            s.rilassamento = 0.1 if p.fase in ("manche", "compito") else 0.6
        s.sonno = 0.0
        g_.aggiorna(dt)
        if p.fase == "manche" and p.tempo_fase() > 35 and "manche" not in fatte:
            fatte.add("manche"); foto(f"11_{modo}_ripresa")
        if p.fase == "finito" and g_.salvataggio == "fatto":
            break
    for _ in range(300):
        if getattr(a, "prossima", None) is not None:
            a.vai(a.prossima); a.prossima = None
        if type(a.attiva).__name__ == "Fine":
            break
        time.sleep(0.1)
        if hasattr(a.attiva, "aggiorna"):
            a.attiva.aggiorna(0.03)
    if type(a.attiva).__name__ == "Fine":
        fine_attesa(); foto(f"13_{modo}_fine")
    a.sorgente = None


for modo in ("temari", "lanterna"):
    if modo in PARTI:
        gioca(modo)

if "respiro" in PARTI:
    a.imp["respiro_minuti"] = 3.0; a.imp["respiro_ascolto_s"] = 60; a.imp["respiro_guidato"] = True
    a.imp["collaudo"] = True                         # il battito simulato c'e' solo in modalita' sviluppatore
    a.modalita = "respiro"; a.sorgente = None
    a.vai(A.Respiro); r = a.attiva; r.imposta_cuore("fascia"); foto("20_respiro_scelta")
    r.imposta_cuore("simulato"); r.inizia()
    A.segno_modo = lambda *a_, **k_: None; A.tasti_demo = lambda *a_, **k_: None
    t0 = time.time(); fatto = False
    while type(a.attiva).__name__ == "Respiro" and time.time() - t0 < 400:
        dt = c.tick(30) / 1000
        if r.fase == "voto_prima":
            r.voto_preso_prima(6)
        elif r.fase == "voto_dopo":
            r.voto_preso_dopo(3)
        a.attiva.aggiorna(dt)
        if getattr(a, "prossima", None) is not None:
            a.vai(a.prossima); a.prossima = None
        if not fatto and r.fase == "guida" and ((time.time() - r.t0 > 75 and r.premio) or time.time() - r.t0 > 150):
            fatto = True; foto("21_respiro_onda")
    for _ in range(300):
        if getattr(a, "prossima", None) is not None:
            a.vai(a.prossima); a.prossima = None
        if type(a.attiva).__name__ == "Fine":
            break
        time.sleep(0.1)
        if hasattr(a.attiva, "aggiorna"):
            a.attiva.aggiorna(0.03)
    if type(a.attiva).__name__ == "Fine":
        fine_attesa(); foto("22_respiro_fine")
a.imp["collaudo"] = False

if "diario" in PARTI and DATI_DIARIO:
    a.imp["cartella_dati"] = DATI_DIARIO
    a.vai(A.Diario); d = a.attiva; d.cambia_gioco("respiro"); foto("diario")
print("finito", L, flush=True)
