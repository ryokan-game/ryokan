# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Battito cardiaco per la modalita' Respiro.

FasciaBLE: qualsiasi fascia o sensore con il servizio standard Bluetooth del battito (0x180D), provata con la Magene
H303 (battito al minuto ogni 0,5 s).
FasciaANT: fascia ANT+ con una chiavetta USB ANT+ (openant, pyusb, libusb-package), provata con la Magene H303 e una
chiavetta CooSpo: circa 2 valori al secondo con il Wi-Fi lontano dal canale di ANT+ (2457 MHz).
Gli intervalli fra i battiti (RR) sono veri solo se la fascia li misura: la H303 li ricava dal battito al minuto, in
Bluetooth e in ANT+ (rr_battito_per_battito li riconosce). Quando sono veri, valori() calcola il battito da ognuno di
essi, e l'onda del respiro si vede intera.
CuoreFinto: battito simulato che oscilla con il respiro guidato (modalita' dimostrazione).

Interfaccia: avvia(), collegato, stato, valori(da) -> [(t, bpm, valido)], rr(da) -> [(t, ms)], ferma(),
salva(base, t0) -> campi per il JSON.
"""
import asyncio
import csv
import math
import threading
import time
from pathlib import Path

import numpy as np

HR_SERVIZIO = "0000180d-0000-1000-8000-00805f9b34fb"
HR_MISURA = "00002a37-0000-1000-8000-00805f9b34fb"
NOMI_PREFERITI = ("H303", "MAGENE", "POLAR", "HRM", "HEART")


def decodifica(dati: bytes):
    """Formato standard 2A37: (bpm, contatto o None, lista di RR in ms)."""
    f = dati[0]
    i = 1
    if f & 1:
        bpm = int.from_bytes(dati[i:i + 2], "little"); i += 2
    else:
        bpm = dati[i]; i += 1
    contatto = bool(f & 2) if f & 4 else None
    if f & 8:
        i += 2
    rr = []
    if f & 16:
        while i + 1 < len(dati):
            rr.append(int.from_bytes(dati[i:i + 2], "little") * 1000 / 1024); i += 2
    return bpm, contatto, rr


class _Base:
    descrizione = "?"

    def __init__(self):
        self._lock = threading.Lock()
        self._v, self._rr = [], []
        self._ferma = threading.Event()
        self._collegato = threading.Event()
        self.stato = "fermo"
        self.ultimo_errore = None
        self.tentativi = 0               # ricerche fatte (fascia): per dire a chi gioca da quanto si cerca
        self.visti = None                # apparecchi Bluetooth visti nell'ultima ricerca (diagnosi)
        self.visti_nomi = []
        self.indirizzo = self.nome = None
        self._rr_veri, self._rr_controllo = False, 0.0
        self.battito_da_rr = False       # il gioco ha usato almeno una volta il battito calcolato dagli intervalli

    @property
    def collegato(self):
        return self._collegato.is_set()

    def valori_grezzi(self, da=None):
        """Il battito al minuto come lo manda la fascia (quello che si salva nel file _battito.csv)."""
        with self._lock:
            return [v for v in self._v if da is None or v[0] >= da]

    def rr_veri_ora(self):
        """True se gli ultimi intervalli fra i battiti sono misurati battito per battito (fasce come la Polar H10).
        Si ricontrolla ogni 5 s sugli intervalli dell'ultimo minuto."""
        ora = time.time()
        if ora - self._rr_controllo >= 5.0:
            self._rr_controllo = ora
            self._rr_veri = rr_battito_per_battito([x for _, x in self.rr(ora - 60)])
            self.battito_da_rr = self.battito_da_rr or self._rr_veri
        return self._rr_veri

    def valori(self, da=None):
        """Battito al minuto per il gioco. Se la fascia manda gli intervalli veri fra i battiti, il battito si calcola
        da ognuno di essi (60000 / intervallo in ms): l'onda del respiro si vede intera, mentre il battito al minuto
        della fascia e' spesso una media di piu' battiti che la appiattisce. Altrimenti si usa quello della fascia."""
        if not self.rr_veri_ora():
            return self.valori_grezzi(da)
        return battito_da_intervalli(self.rr(da))

    def rr(self, da=None):
        with self._lock:
            return [v for v in self._rr if da is None or v[0] >= da]

    def ultimo(self):
        with self._lock:
            return self._v[-1] if self._v else None

    def battito_vivo(self, secondi=3.0):
        """True se negli ultimi secondi e' arrivato almeno un battito valido (fascia indossata e collegata)."""
        u = self.ultimo()
        return u is not None and u[2] and time.time() - u[0] <= secondi

    def ferma(self):
        self._ferma.set()

    def salva(self, base, t0):
        vv = self.valori_grezzi(t0)
        with open(f"{base}_battito.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["tempo_unix", "secondi", "bpm", "valido"])
            for tt, b, ok in vv:
                w.writerow([f"{tt:.3f}", f"{tt - t0:.2f}", b, int(ok)])
        rr = self.rr(t0)
        out = {"dispositivo": self.descrizione, "indirizzo": self.indirizzo, "nome": self.nome,
               "valori": len(vv), "file_battito": Path(f"{base}_battito.csv").name, "rr_registrati": len(rr),
               "stato_finale": self.stato, "ricerche": self.tentativi, "ultimo_errore": self.ultimo_errore,
               "visti_ultima_ricerca": self.visti, "nomi_visti": self.visti_nomi,
               "battito_dagli_intervalli": self.battito_da_rr,
               "valori_al_secondo": round(len(vv) / max(1e-6, vv[-1][0] - vv[0][0]), 2) if len(vv) > 1 else None}
        if rr:
            with open(f"{base}_rr.csv", "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(["tempo_unix", "secondi", "rr_ms"])
                for tt, x in rr:
                    w.writerow([f"{tt:.3f}", f"{tt - t0:.2f}", f"{x:.1f}"])
            out["file_rr"] = Path(f"{base}_rr.csv").name
            out["rr_veri"] = rr_battito_per_battito([x for _, x in rr])
        return out


def battito_da_intervalli(rr):
    """[(tempo, intervallo in ms)] -> [(tempo, battito al minuto, True)], un valore per battito (60000 / intervallo).
    Si scartano i battiti spuri: intervalli fuori da 300-2000 ms o che cambiano piu' del 30% dal precedente."""
    out, prec = [], None
    for tt, x in rr:
        if 300 <= x <= 2000 and (prec is None or abs(x - prec) <= 0.3 * prec):
            out.append((tt, 60000.0 / x, True))
        prec = x
    return out


def rr_battito_per_battito(rr):
    """False se piu' del 30% degli intervalli e' uguale al precedente: non sono battito per battito e l'HRV calcolata su di essi sarebbe falsa."""
    if len(rr) < 20:
        return False
    uguali = sum(1 for a, b in zip(rr, rr[1:]) if abs(a - b) < 0.5)
    return uguali / (len(rr) - 1) <= 0.3


class FasciaBLE(_Base):
    descrizione = "fascia o sensore Bluetooth con il servizio standard del battito"

    def avvia(self):
        self._t = threading.Thread(target=lambda: asyncio.run(self._ciclo()), daemon=True)
        self._t.start()

    async def _ciclo(self):
        while not self._ferma.is_set():
            try:
                await self._sessione()
            except Exception as e:
                self.ultimo_errore = f"{type(e).__name__}: {e}"
            self._collegato.clear()
            if self._ferma.is_set():
                break
            self.stato = "riprovo"
            for _ in range(15):
                if self._ferma.is_set():
                    break
                await asyncio.sleep(0.2)
        self.stato = "fermo"

    def _su_battito(self, _, dati):
        bpm, contatto, rr = decodifica(bytes(dati))
        tt = time.time()
        with self._lock:
            self._v.append((tt, int(bpm), contatto is not False and bpm > 0))
            # piu' intervalli nello stesso messaggio: l'ultimo finisce adesso, i precedenti prima
            nuovi, dopo = [], 0.0
            for x in reversed(rr):
                nuovi.append((tt - dopo / 1000.0, x))
                dopo += x
            self._rr.extend(reversed(nuovi))

    async def _trova(self):
        from bleak import BleakScanner
        if self.indirizzo:
            return await BleakScanner.find_device_by_address(self.indirizzo, timeout=15.0)
        trovati = await BleakScanner.discover(timeout=10.0, return_adv=True)
        self.visti = len(trovati)
        self.visti_nomi = sorted({(adv.local_name or dev.name or dev.address) for dev, adv in trovati.values()})[:12]
        cand = []
        for dev, adv in trovati.values():
            nome = (adv.local_name or dev.name or "").upper()
            per_nome = any(n in nome for n in NOMI_PREFERITI)
            per_serv = HR_SERVIZIO in [u.lower() for u in (adv.service_uuids or [])]
            if per_serv or (per_nome and "KR82" not in nome):
                cand.append((per_serv, per_nome, adv.rssi or -999, dev, adv.local_name or dev.name))
        if not cand:
            return None
        cand.sort(key=lambda c: (c[0], c[1], c[2]), reverse=True)
        dev = cand[0][3]
        self.indirizzo, self.nome = dev.address, cand[0][4]
        return dev

    async def _sessione(self):
        from bleak import BleakClient
        self.stato = "cerco"
        self.tentativi += 1
        dev = await self._trova()
        if dev is None:
            self.stato = "non trovata"
            return
        caduto = {"si": False}
        async with BleakClient(dev, timeout=30.0, disconnected_callback=lambda _c: caduto.update(si=True)) as c:
            await c.start_notify(HR_MISURA, self._su_battito)
            self._collegato.set()
            self.stato = "collegata"
            while not self._ferma.is_set() and c.is_connected and not caduto["si"]:
                await asyncio.sleep(0.2)


def _usb_con_libusb_incluso():
    """pyusb cerca la libreria libusb del sistema, che su Windows e macOS di solito manca: libusb-package ne porta una
    copia. openant chiama usb.core.find senza indicare la libreria, quindi gliela si passa qui una volta per tutte.
    Si corregge anche un difetto di openant: se la chiavetta si apre ma non risponde subito (Ant.__init__ fallisce
    dopo averla aperta), openant non la richiude, e da li' in poi ogni nuovo tentativo trova la chiavetta occupata
    (su Windows "Access denied"). Qui, in quel caso, la si richiude prima di lasciar passare l'errore."""
    import usb.core
    if getattr(usb.core.find, "_ryokan", False):
        return
    try:
        import libusb_package
        be = libusb_package.get_libusb1_backend()
    except Exception:
        be = None
    originale = usb.core.find

    def trova(*a, **k):
        if be is not None:
            k.setdefault("backend", be)
        return originale(*a, **k)
    trova._ryokan = True
    usb.core.find = trova

    try:
        from openant.base.ant import Ant
        init_originale = Ant.__init__

        def init_sicuro(self, *a, **k):
            try:
                init_originale(self, *a, **k)
            except Exception:
                _chiudi_ant(self)
                raise
        Ant.__init__ = init_sicuro
    except Exception:
        pass

    # Secondo difetto: quando trova la prima fascia, openant chiude il canale e lo riapre legato a quella fascia,
    # ma lo riapre senza aspettare che la chiavetta abbia finito di chiuderlo. Se la chiavetta e' ancora a meta',
    # risponde CHANNEL_IN_WRONG_STATE e tutto si ferma. Nella prova da sola andava, nel gioco quasi mai: dipende
    # dai tempi. Qui l'apertura si ritenta per qualche decimo di secondo.
    try:
        from openant.easy.channel import Channel
        apri_originale = Channel.open

        def apri_sicuro(self):
            for i in range(20):
                try:
                    return apri_originale(self)
                except Exception as e:
                    if "WRONG_STATE" not in str(e) or i == 19:
                        raise
                    time.sleep(0.15)
        Channel.open = apri_sicuro
    except Exception:
        pass

    # Terzo: se la chiavetta viene staccata, openant ripete all'infinito, senza pause, l'avviso di errore USB e non
    # esce mai. Un filtro sui suoi messaggi se ne accorge, avverte la fascia in uso (che chiude e riprova) e tiene
    # nel registro solo i primi avvisi.
    import logging
    logging.getLogger("openant.base.ant").addFilter(_FiltroUSB())


_FASCIA_ATTIVA = None


class _FiltroUSB:
    def __init__(self):
        self.n = 0
        self.t = 0.0

    def filter(self, record):
        if "USBError" not in record.getMessage():
            self.n = 0
            return True
        ora = time.time()
        if ora - self.t > 5.0:
            self.n = 0
        self.t = ora
        self.n += 1
        if self.n == 5 and _FASCIA_ATTIVA is not None:
            _FASCIA_ATTIVA._usb_perso()
        return self.n <= 3


def _chiudi_ant(ant):
    """Ferma il filo di lettura di openant e rilascia la chiavetta, qualunque sia lo stato in cui si trova."""
    try:
        ant._running = False
        t = getattr(ant, "_worker_thread", None)
        if t is not None and t.is_alive() and t is not threading.current_thread():
            t.join(3.0)
    except Exception:
        pass
    drv = getattr(ant, "_driver", None)
    if drv is not None:
        try:
            drv.close()
        except Exception:
            pass
        try:
            import usb.util
            if getattr(drv, "dev", None) is not None:
                usb.util.dispose_resources(drv.dev)
        except Exception:
            pass


_REGISTRO_ANT = None


def registro_ant(percorso):
    """Scrive i messaggi di openant e della fascia ANT+ in un file (uno per sessione del gioco, sovrascritto)."""
    global _REGISTRO_ANT
    import logging
    if _REGISTRO_ANT is not None or percorso is None:
        return
    try:
        import logging.handlers
        h = logging.handlers.RotatingFileHandler(percorso, mode="w", maxBytes=2_000_000, backupCount=1,
                                                 encoding="utf-8")
        h.setFormatter(logging.Formatter("%(asctime)s %(name)s %(levelname)s %(message)s"))
        for nome in ("openant", "ryokan.ant"):
            lg = logging.getLogger(nome)
            lg.addHandler(h)
            lg.setLevel(logging.INFO)
            lg.propagate = False
        _REGISTRO_ANT = h
    except Exception:
        pass


def _FasciaCanaleNormale(nodo, device_id=0):
    """HeartRate di openant con un canale normale. openant apre di proposito i canali dei sensori in «background
    scanning» (assegnazione estesa 0x01), un modo pensato per cercare apparecchi a bassa priorita': la chiavetta
    allora riceve un messaggio ogni 13 circa (uno ogni 3,2 s invece di 4 al secondo). Con un canale normale li
    riceve quasi tutti (provato con prova_ant2.py: 96-98%)."""
    from openant.devices.heart_rate import HeartRate

    class Fascia(HeartRate):
        def open_channel(self, extended=True, channel_type=None, ext_assign=None):
            super().open_channel(extended=extended, channel_type=channel_type, ext_assign=None)

    return Fascia(nodo, device_id=device_id)


class FasciaANT(_Base):
    """Fascia ANT+ (profilo Heart Rate) attraverso una chiavetta USB ANT+ (Garmin, Dynastream, CooSpo e simili).
    Libreria openant. La fascia manda circa 4 messaggi al secondo con il battito al minuto, l'ora dell'ultimo battito e
    il contatore dei battiti: da questi si ricavano gli intervalli veri fra i battiti (RR), quando il contatore cresce
    di uno fra due messaggi. Provata con la Magene H303 e una chiavetta CooSpo (USB 0FCF:1008).
    I difetti di openant corretti qui sono descritti in _usb_con_libusb_incluso().
    Windows: la chiavetta deve usare il driver WinUSB (si installa una volta con Zadig). Linux: serve il permesso
    sull'apparecchio USB (regola udev).
    Chiusura: ferma() chiede solo di uscire; e' il filo della sessione a chiudere il canale e poi la chiavetta, in
    quest'ordine, cosi' la chiavetta resta libera per la sessione successiva."""
    descrizione = "fascia ANT+ con chiavetta USB"

    def __init__(self, registro=None):
        super().__init__()
        self._nodo = None
        self._ultimo_conto = None
        self._ultimo_tempo = None
        self.primo_errore = None
        self._staccata = False
        registro_ant(registro)
        import logging
        self._log = logging.getLogger("ryokan.ant")

    def avvia(self):
        self._t = threading.Thread(target=self._ciclo, daemon=True, name="fascia ANT+")
        self._t.start()

    def ferma(self):
        super().ferma()
        nodo = self._nodo
        if nodo is not None:
            nodo._running = False                      # Node.start() esce entro un secondo; il resto lo fa _sessione

    def _ciclo(self):
        import traceback
        attesa = 3.0
        while not self._ferma.is_set():
            try:
                self._sessione()
                attesa = 3.0
            except Exception as e:
                msg = f"{type(e).__name__}: {e}"
                self._log.error("tentativo %d: %s\n%s", self.tentativi, msg, traceback.format_exc())
                self.ultimo_errore = msg
                if self.primo_errore is None:
                    self.primo_errore = msg
                if "not found" in str(e).lower() or type(e).__name__ in ("DriverNotFound", "NoBackendError"):
                    self.stato = "nessuna chiavetta"
                attesa = min(attesa * 1.5, 10.0)
            self._collegato.clear()
            self._nodo = None
            if self._ferma.is_set():
                break
            if self.stato != "nessuna chiavetta":
                self.stato = "riprovo"
            self._ferma.wait(attesa)
        self.stato = "fermo"
        self._log.info("fascia ANT+ fermata")

    def _sessione(self):
        _usb_con_libusb_incluso()
        from openant.easy.node import Node
        from openant.devices import ANTPLUS_NETWORK_KEY
        from openant.devices.heart_rate import HeartRateData
        self.stato = "cerco"
        self.tentativi += 1
        self._log.info("tentativo %d: apro la chiavetta", self.tentativi)
        self._staccata = False
        nodo = Node()
        self._nodo = nodo
        global _FASCIA_ATTIVA
        _FASCIA_ATTIVA = self
        fascia = None
        try:
            nodo.set_network_key(0x00, ANTPLUS_NETWORK_KEY)
            fascia = _FasciaCanaleNormale(nodo, device_id=0)      # 0 = la prima fascia che si sente

            def trovata():
                try:
                    self._collegato.set()
                    self.stato = "collegata"
                    self.nome = f"ANT+ {fascia.device_id}" if fascia.device_id else "ANT+"
                    self._log.info("fascia trovata: %s", self.nome)
                except Exception:
                    self._log.exception("errore in trovata()")

            def dati(_pagina, _nome, d):
                # un errore qui non deve uscire: fermerebbe il ciclo di openant e lascerebbe la chiavetta occupata
                try:
                    if isinstance(d, HeartRateData):
                        self._su_dati(d.heart_rate, d.beat_time, d.beat_count)
                except Exception:
                    self._log.exception("errore nei dati della fascia")

            fascia.on_found = trovata
            fascia.on_device_data = dati
            if not self._ferma.is_set():
                nodo.start()                           # resta qui finche' ferma() non mette nodo._running = False
        finally:
            self._chiudi(nodo, fascia)

    def _usb_perso(self):
        """La chiavetta non risponde piu' (staccata): si esce dalla sessione, che chiude tutto e riprova."""
        self._staccata = True
        self._log.warning("chiavetta staccata o bloccata: chiudo e riprovo")
        self.ultimo_errore = "USB: chiavetta staccata"
        nodo = self._nodo
        if nodo is not None:
            nodo._running = False
            try:
                nodo.ant._running = False
            except Exception:
                pass

    def _chiudi(self, nodo, fascia):
        """Prima il canale (mentre la chiavetta e' ancora aperta), poi il nodo e la chiavetta."""
        if fascia is not None and not self._staccata:
            try:
                fascia.close_channel()
            except Exception:
                pass
        try:
            nodo.channels = []                         # openant altrimenti prova a richiuderli a chiavetta chiusa
        except Exception:
            pass
        try:
            nodo._running = True                       # perche' stop() faccia il suo lavoro anche dopo ferma()
            nodo.stop()
        except Exception:
            self._log.exception("errore chiudendo il nodo")
        _chiudi_ant(nodo.ant)
        self._log.info("chiavetta chiusa")
        global _FASCIA_ATTIVA
        if _FASCIA_ATTIVA is self:
            _FASCIA_ATTIVA = None

    def _su_dati(self, bpm, tempo_battito, conto):
        """Un messaggio della fascia: bpm, ora dell'ultimo battito (s, giro ogni 64 s), contatore (giro ogni 256)."""
        tt = time.time()
        if not self._collegato.is_set():
            self._collegato.set()
            self.stato = "collegata"
        rr = None
        if self._ultimo_conto is not None and conto != self._ultimo_conto:
            passi = (conto - self._ultimo_conto) % 256
            if passi == 1 and self._ultimo_tempo is not None:     # battiti persi in mezzo: niente RR
                rr = ((tempo_battito - self._ultimo_tempo) % 64.0) * 1000
        if conto != self._ultimo_conto:
            self._ultimo_conto, self._ultimo_tempo = conto, tempo_battito
        with self._lock:
            self._v.append((tt, int(bpm), bpm > 0))
            if rr is not None and 250 <= rr <= 2000:
                self._rr.append((tt, round(rr, 1)))


class CuoreFinto(_Base):
    """Battito simulato. Durante l'ascolto (guida -> None): 68 al minuto con un respiro spontaneo di 4 s e un'onda
    piccola. Durante il respiro guidato: sale inspirando e scende espirando e l'onda cresce. La media si sposta solo
    con i tasti: comando +1 la alza, -1 la abbassa (circa 1,2 battiti al secondo), 0 la tiene dov'e'."""
    PASSO = 0.6                  # battiti per ogni mezzo secondo con il tasto premuto
    SPINTA = (-18.0, 30.0)       # quanto si puo' scendere o salire rispetto a 68
    descrizione = "battito simulato (dimostrazione)"
    simulazione = True

    def __init__(self, guida):
        super().__init__()
        self.guida = guida          # funzione t -> fase del respiro 0-1 (0 inizio inspirazione)
        self.comando = 0            # +1, -1 o 0, dai tasti della prova
        self.spinta = 0.0

    def avvia(self):
        self._collegato.set()
        self.stato = "simulato"
        self._t = threading.Thread(target=self._ciclo, daemon=True)
        self._t.start()

    def _ciclo(self):
        rng = np.random.default_rng()
        t_guida = None
        while not self._ferma.is_set():
            tt = time.time()
            fase = self.guida(tt)
            self.spinta = float(np.clip(self.spinta + self.PASSO * self.comando, *self.SPINTA))
            media = 68 + self.spinta
            if fase is None:                             # ascolto: respiro spontaneo, onda piccola
                bpm = media + 2 * math.sin(2 * math.pi * tt / 4.0) + rng.normal(0, 0.8)
            else:
                t_guida = t_guida or tt
                g = tt - t_guida
                amp = min(9.0, 3 + g / 30)               # l'onda cresce con il tempo, come nell'allenamento vero
                bpm = media + amp * math.sin(2 * math.pi * (fase - 0.15)) + rng.normal(0, 0.6)
            with self._lock:
                self._v.append((tt, int(round(bpm)), True))
            time.sleep(0.5)


# ------------------------------------------------------------------ misure
def ampiezze_per_ciclo(valori, t_cicli):
    """Per ogni ciclo di respiro [t_i, t_i+1): massimo meno minimo del battito (bpm). Lista di (t_inizio, ampiezza)."""
    out = []
    if not valori:
        return out
    tt = np.array([v[0] for v in valori if v[2]])
    bb = np.array([v[1] for v in valori if v[2]], float)
    for a, b in zip(t_cicli, t_cicli[1:]):
        sel = (tt >= a) & (tt < b)
        if sel.sum() >= 4:
            out.append((a, float(bb[sel].max() - bb[sel].min())))
    return out


def coerenza(valori, a, b, periodo):
    """Quanto il battito fra a e b segue il respiro (0-1): parte della variazione del battito spiegata da un'onda
    sinusoidale con il periodo del respiro, qualunque sia il suo ritardo (R^2 di sin, cos e una retta per la
    deriva lenta). Vicino a 1: il battito sale e scende con ogni respiro; vicino a 0: va per conto suo. None con
    meno di 6 valori."""
    v = [(tt, x) for tt, x, ok in valori if ok and a <= tt <= b]
    if len(v) < 6 or periodo <= 0:
        return None
    tt = np.array([x[0] for x in v]) - a
    y = np.array([x[1] for x in v], float)
    w = 2 * np.pi / periodo
    X = np.column_stack([np.sin(w * tt), np.cos(w * tt), tt, np.ones_like(tt)])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    deriva = X[:, 2:] @ coef[2:]
    tot = float(np.sum((y - deriva) ** 2))
    if tot <= 1e-9:
        return None
    res = float(np.sum((y - X @ coef) ** 2))
    return float(max(0.0, 1.0 - res / tot))


def onda_fra(valori, a, b, periodo):
    """Onda tipica fra a e b: massimo meno minimo del battito in finestre lunghe un respiro, mediana. None se mancano
    dati."""
    v = [(tt, x) for tt, x, ok in valori if ok and a <= tt <= b]
    if len(v) < 6:
        return None
    tt = np.array([x[0] for x in v])
    bb = np.array([x[1] for x in v], float)
    onde = []
    for s in np.arange(a, b - periodo + 1e-6, periodo / 2):
        sel = (tt >= s) & (tt < s + periodo)
        if sel.sum() >= 4:
            onde.append(float(bb[sel].max() - bb[sel].min()))
    return float(np.median(onde)) if onde else None


def rmssd(rr):
    """RMSSD in ms con una pulizia minima (300-2000 ms, differenze sotto il 20%)."""
    rr = np.array([x for x in rr if 300 <= x <= 2000], float)
    if len(rr) < 21:
        return None
    d = np.diff(rr)
    ok = np.abs(d) < 0.2 * rr[:-1]
    if ok.sum() < 20:
        return None
    return float(np.sqrt(np.mean(d[ok] ** 2)))


def riferimento_ascolto(valori, da, a, finestra_s=10.0):
    """Ascolto a respiro libero fra 'da' e 'a' (tempi unix): (battito mediano, onda tipica). L'onda e' il massimo
    meno il minimo del battito in finestre di 10 s (un respiro spontaneo dura 3-5 s), mediana delle finestre."""
    v = [(tt, b) for tt, b, ok in valori if ok and da <= tt < a]
    if len(v) < 20:
        return None, None
    tt = np.array([x[0] for x in v])
    bb = np.array([x[1] for x in v], float)
    onde = []
    for s in np.arange(da, a - finestra_s, finestra_s / 2):
        sel = (tt >= s) & (tt < s + finestra_s)
        if sel.sum() >= 6:
            onde.append(float(bb[sel].max() - bb[sel].min()))
    return float(np.median(bb)), (float(np.median(onde)) if onde else None)


POCHI_AL_SECONDO = 0.7      # sotto questo ritmo di valori l'onda di un respiro di 10 s ha troppi pochi punti.
# Non 1: la Polar H10 in Bluetooth manda il battito al minuto una volta al secondo, e con gli intervalli veri si ha un
# valore per battito, cioe' meno di uno al secondo sotto i 60 battiti al minuto.


def copertura_rr(rr, ora, secondi=30.0):
    """Parte degli ultimi 'secondi' coperta dagli intervalli ricevuti (1 = nessun battito perso)."""
    return sum(x for tt, x in rr if ora - secondi <= tt <= ora) / 1000.0 / secondi


def valori_al_secondo(valori, ora, secondi=30.0):
    """Quanti valori del battito arrivano al secondo negli ultimi 'secondi' (None se la fascia manda dati da meno
    tempo). Una fascia Bluetooth ne manda circa 2, una ANT+ circa 4 se la chiavetta li riceve tutti."""
    if not valori or valori[0][0] > ora - secondi:
        return None
    return sum(1 for tt, _, _ in valori if ora - secondi <= tt <= ora) / secondi


def media_recente(valori, ora, secondi=30.0):
    """Battito medio negli ultimi 'secondi' (None se i valori validi sono troppo pochi o coprono troppo poco tempo).
    Non si conta il numero di valori ma il tempo coperto: una fascia Bluetooth ne manda 2 al secondo, una ANT+ con
    ricezione debole anche uno ogni 3 s, e la media resta buona in entrambi i casi."""
    v = [(tt, b) for tt, b, ok in valori if ok and ora - secondi <= tt <= ora]
    if len(v) < 4 or v[-1][0] - v[0][0] < 0.6 * secondi:
        return None
    return float(np.mean([b for _, b in v]))
