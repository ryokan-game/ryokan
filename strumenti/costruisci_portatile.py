# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Costruisce la versione portatile di Ryōkan: un Python 3.13 autonomo (python-build-standalone), le librerie gia'
installate e il gioco. Non serve installare niente.

- windows (predefinita): una cartella .zip; si scompatta e si fa doppio clic su "Ryokan.bat";
- linux: un pacchetto autoestraibile Ryokan-<versione>-linux-x86_64.run; "sh Ryokan-...run" estrae il gioco in
  ~/Ryokan-<versione> e lo avvia (poi si riavvia con Ryokan.sh);
- macos-arm64 (Mac con chip Apple) e macos-x86_64 (Mac con Intel): uno .zip con l'applicazione Ryokan.app e, in
  alternativa, Ryokan.command.

Uso (da Linux o macOS; la versione Windows si puo' costruire anche da Windows), con Python >= 3.10, pip e packaging:
    python strumenti/costruisci_portatile.py --piattaforma windows --python cpython-...-install_only.tar.gz
                                             --ruote cartella_delle_ruote [--guida Guida.pdf] [--uscita dist]

- il file --python si scarica dalle "release" di github.com/astral-sh/python-build-standalone (vedi PYTHON qui
  sotto per la versione e il nome esatto);
- la cartella --ruote contiene i pacchetti .whl per la piattaforma scelta (una cartella per piattaforma).
Con --scarica lo script prende da solo cio' che manca: le ruote (con pip download) e, se --python non e' indicato,
anche il Python autonomo, di cui controlla l'impronta SHA-256.

Le dipendenze si risolvono qui, non con pip: pip valuta i "marker" (le condizioni del tipo sys_platform == 'win32'
scritte nei pacchetti) sul computer che costruisce, e da Linux chiederebbe per bleak dbus-fast invece dei pacchetti
winrt di Windows. Lo script legge invece le dipendenze dichiarate da ogni ruota e le valuta per la piattaforma di
arrivo; poi installa le ruote scelte con pip --no-deps.
"""
import argparse
import hashlib
import os
import plistlib
import shutil
import stat
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

QUI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(QUI))
from ryokan import __version__  # noqa: E402

DIPENDENZE = ["numpy", "pygame-ce", "brainflow==5.23.0", "matplotlib", "pyserial", "bleak",
              # typing_extensions serve a winrt-runtime ma non e' dichiarato per Python 3.13 (senza,
              # mancava, e la fascia non si collegava con "No module named 'typing_extensions'"; la versione da
              # riga di comando lo trovava nel Python del PC). Si mette ovunque: e' piccolo.
              "typing_extensions",
              # fasce cardiache ANT+ (chiavetta USB): openant parla con la chiavetta attraverso pyusb, e
              # libusb-package porta con se' la libreria libusb, cosi' non va installata a parte
              "openant", "pyusb", "libusb-package"]

# Python autonomo: release di python-build-standalone e versione di CPython. Su Linux e macOS si usa la variante
# "stripped" (senza i simboli di debug: su Linux l'archivio passa da 122 a 34 MB); per Windows i simboli stanno nei
# file .pdb, che lo script toglie comunque.
PYTHON = {"rilascio": "20251120", "versione": "3.13.9",
          "indirizzo": "https://github.com/astral-sh/python-build-standalone/releases/download"}


def _manylinux(massimo=28):
    """Etichette delle ruote Linux accettate, dalla piu' recente: manylinux_2_28 vuol dire "funziona con la
    libreria C di sistema (glibc) 2.28 o successiva", cioe' Debian 10, Ubuntu 20.04, Fedora 29, RHEL 8 e seguenti."""
    et = []
    for v in range(massimo, 4, -1):
        et.append(f"manylinux_2_{v}_x86_64")
        vecchio = {17: "manylinux2014", 12: "manylinux2010", 5: "manylinux1"}.get(v)
        if vecchio:
            et.append(f"{vecchio}_x86_64")
    return et


def _macos(minimo, cpu):
    """Etichette delle ruote macOS accettate: quelle per la versione minima del Python autonomo e le precedenti."""
    from packaging.tags import mac_platforms
    return list(mac_platforms(minimo, cpu))


def _amb(sys_platform, sistema, os_name, cpu):
    """Ambiente con cui valutare i marker delle dipendenze (come se si fosse sul computer di arrivo)."""
    return {"sys_platform": sys_platform, "platform_system": sistema, "os_name": os_name, "platform_machine": cpu,
            "platform_release": "", "platform_version": "", "python_version": "3.13",
            "python_full_version": PYTHON["versione"], "implementation_name": "cpython",
            "implementation_version": PYTHON["versione"], "platform_python_implementation": "CPython", "extra": ""}


# Per ogni piattaforma: nome nel file, sistema di arrivo per python-build-standalone, ambiente dei marker,
# etichette accettate per le ruote, dove stanno l'eseguibile e le librerie nel Python autonomo, e le tre librerie
# di BrainFlow che il modulo Python carica (la ruota di BrainFlow le contiene gia' per tutti i sistemi; quelle per
# macOS sono "universali", cioe' valgono sia per i chip Apple sia per Intel).
PIATTAFORME = {
    "windows": {
        "nome": "windows", "sistema": "x86_64-pc-windows-msvc", "variante": "install_only",
        "amb": _amb("win32", "Windows", "nt", "AMD64"), "ruote": lambda: ["win_amd64"],
        "eseguibile": "python.exe", "librerie": "Lib/site-packages",
        "brainflow": {"BoardController.dll", "DataHandler.dll", "MLModule.dll"}},
    "linux": {
        "nome": "linux-x86_64", "sistema": "x86_64-unknown-linux-gnu", "variante": "install_only_stripped",
        "amb": _amb("linux", "Linux", "posix", "x86_64"), "ruote": _manylinux,
        "eseguibile": "bin/python3.13", "librerie": "lib/python3.13/site-packages",
        "brainflow": {"libBoardController.so", "libDataHandler.so", "libMLModule.so"}},
    "macos-arm64": {
        "nome": "macos-arm64", "sistema": "aarch64-apple-darwin", "variante": "install_only_stripped",
        "amb": _amb("darwin", "Darwin", "posix", "arm64"), "ruote": lambda: _macos((11, 0), "arm64"),
        "macos_minimo": "11.0", "eseguibile": "bin/python3.13", "librerie": "lib/python3.13/site-packages",
        "brainflow": {"libBoardController.dylib", "libDataHandler.dylib", "libMLModule.dylib"}},
    "macos-x86_64": {
        "nome": "macos-x86_64", "sistema": "x86_64-apple-darwin", "variante": "install_only_stripped",
        "amb": _amb("darwin", "Darwin", "posix", "x86_64"), "ruote": lambda: _macos((10, 15), "x86_64"),
        "macos_minimo": "10.15", "eseguibile": "bin/python3.13", "librerie": "lib/python3.13/site-packages",
        "brainflow": {"libBoardController.dylib", "libDataHandler.dylib", "libMLModule.dylib"}},
}

BAT = r"""@echo off
rem Ryokan - versione portatile. Le impostazioni stanno in %APPDATA%\Ryokan: una versione nuova le ritrova.
cd /d "%~dp0"
set PYTHONNOUSERSITE=1
start "" "%~dp0python\pythonw.exe" -m ryokan
"""

BAT_CONSOLE = r"""@echo off
rem Come Ryokan.bat, ma con la finestra dei messaggi: utile se qualcosa non parte.
cd /d "%~dp0"
set PYTHONNOUSERSITE=1
"%~dp0python\python.exe" -m ryokan
echo.
pause
"""

# Si avvia python3.13 e non python3: python3 e' un collegamento simbolico, e se uno strumento di estrazione non lo
# rispetta diventa un file di testo che non parte.
SH_LINUX = """#!/bin/sh
# Ryokan - versione portatile per Linux. Le impostazioni stanno in ~/.config/ryokan: una versione nuova le ritrova.
QUI="$(cd "$(dirname "$0")" && pwd)"
cd "$QUI"
export PYTHONNOUSERSITE=1
exec "$QUI/python/bin/python3.13" -m ryokan "$@"
"""

# Su macOS le impostazioni restano nella cartella normale del gioco (~/.config/ryokan), non accanto al programma:
# un'applicazione scaricata e non ancora spostata viene aperta da macOS in una copia a sola lettura in una
# cartella nascosta ("App Translocation"), dove non si potrebbe scrivere.
SH_MACOS_APP = """#!/bin/sh
# Ryokan per macOS: avvia il Python incluso nell'applicazione (Contents/Resources/python).
R="$(cd "$(dirname "$0")/../Resources" && pwd)"
cd "$R"
export PYTHONNOUSERSITE=1
exec "$R/python/bin/python3.13" -m ryokan
"""

SH_MACOS_COMMAND = """#!/bin/sh
# Ryokan per macOS avviato dal Terminale: fa lo stesso dell'applicazione Ryokan.app qui accanto, ma mostra i
# messaggi. Utile se l'applicazione non parte.
QUI="$(cd "$(dirname "$0")" && pwd)"
R="$QUI/Ryokan.app/Contents/Resources"
cd "$R" || exit 1
export PYTHONNOUSERSITE=1
"$R/python/bin/python3.13" -m ryokan "$@"
"""

LEGGIMI_MACOS = """Ryokan {ver} per macOS ({cpu})
======================================

Primo avvio
-----------
1. Sposta la cartella dove preferisci (per esempio in Applicazioni o in Documenti).
2. macOS blocca le applicazioni non firmate da uno sviluppatore registrato presso Apple. La prima volta:
   - fai clic destro (o Ctrl+clic) su Ryokan.app e scegli "Apri", poi di nuovo "Apri";
   - su macOS 15 (Sequoia) e successivi quel passaggio non basta: prova ad aprire Ryokan.app, chiudi l'avviso,
     poi vai in Impostazioni di Sistema > Privacy e sicurezza e, in fondo, premi "Apri comunque".
3. Se macOS dice che l'applicazione "e' danneggiata" o non si apre comunque, apri il Terminale e scrivi
   (sostituisci il percorso con quello della cartella; puoi trascinarla nella finestra del Terminale):
       xattr -dr com.apple.quarantine ~/Applications/Ryokan-{ver}-{piatt}
   Questo comando toglie il segno "scaricato da Internet" ai file della cartella.
4. Alla prima connessione della fascia cardiaca macOS chiede il permesso di usare il Bluetooth: va concesso.
   La scheda Knight Board si collega con il cavo USB e non chiede permessi.

Se l'applicazione non parte, fai doppio clic su Ryokan.command: apre il Terminale e mostra i messaggi.
Le impostazioni stanno in ~/.config/ryokan, i dati in Documenti/Ryokan/dati.

First launch (English): right-click Ryokan.app > Open; on macOS 15 or later use System Settings > Privacy &
Security > "Open Anyway". If it still refuses, run in Terminal:  xattr -dr com.apple.quarantine <this folder>
"""


# ----------------------------------------------------------------------------------------------------- ruote
def etichette(piatt):
    """Etichette (python, abi, sistema) delle ruote che il Python autonomo puo' usare, dalla preferita."""
    from packaging import tags
    sistemi = piatt["ruote"]()
    et = list(tags.cpython_tags((3, 13), abis=["cp313"], platforms=sistemi))
    et += list(tags.compatible_tags((3, 13), "cp313", platforms=sistemi))
    return {t: i for i, t in enumerate(et)}


def _metadati(ruota):
    with zipfile.ZipFile(ruota) as zf:
        nome = next(n for n in zf.namelist() if n.count("/") == 1 and n.endswith(".dist-info/METADATA"))
        return zf.read(nome).decode("utf-8", errors="replace")


def _richieste(testo):
    from packaging.requirements import Requirement
    return [Requirement(r[len("Requires-Dist:"):].strip()) for r in testo.splitlines()
            if r.startswith("Requires-Dist:")]


def _serve(req, amb, extra=("",)):
    """True se la dipendenza vale sulla piattaforma di arrivo (anche per gli "extra" chiesti)."""
    return req.marker is None or any(req.marker.evaluate({**amb, "extra": e}) for e in extra)


def migliore(cartella, nome, req, posti):
    """La ruota piu' recente di 'nome' nella cartella che rispetta la richiesta e va bene per la piattaforma."""
    from packaging.utils import parse_wheel_filename
    trovate = []
    for w in Path(cartella).glob("*.whl"):
        try:
            n, ver, _, tg = parse_wheel_filename(w.name)
        except Exception:
            continue
        if n != nome or not req.specifier.contains(ver, prereleases=bool(req.specifier.prereleases)):
            continue
        pos = [posti[t] for t in tg if t in posti]
        if pos:
            trovate.append((ver, -min(pos), w))
    return max(trovate)[2] if trovate else None


def risolvi(piatt, cartella, scarica=False):
    """Parte da DIPENDENZE e segue le dipendenze dichiarate da ogni ruota, valutate per la piattaforma di arrivo.
    Restituisce le ruote da installare; con scarica=True chiede a pip quelle che mancano nella cartella."""
    from packaging.requirements import Requirement
    from packaging.utils import canonicalize_name, parse_wheel_filename
    posti = etichette(piatt)
    scelte, vincoli, mancano = {}, {}, []
    da_fare = [(Requirement(d), "Ryokan") for d in DIPENDENZE]
    while da_fare:
        req, chi = da_fare.pop(0)
        n = canonicalize_name(req.name)
        vincoli.setdefault(n, []).append((req, chi))
        if n in scelte:
            continue
        w = migliore(cartella, n, req, posti)
        if w is None and scarica:
            Path(cartella).mkdir(parents=True, exist_ok=True)
            cmd = [sys.executable, "-m", "pip", "download", "--quiet", "--no-deps", "--only-binary=:all:",
                   "--python-version", "3.13", "--implementation", "cp", "-d", str(cartella)]
            for s in piatt["ruote"]():
                cmd += ["--platform", s]
            r = subprocess.run(cmd + [f"{req.name}{req.specifier}"])
            w = migliore(cartella, n, req, posti) if r.returncode == 0 else None
        if w is None:
            mancano.append(f"{req} (per {chi})")
            continue
        scelte[n] = w
        for r in _richieste(_metadati(w)):
            if _serve(r, piatt["amb"], ("",) + tuple(req.extras)):
                da_fare.append((r, n))
    for n, lista in vincoli.items():
        if n in scelte:
            ver = parse_wheel_filename(scelte[n].name)[1]
            for req, chi in lista:
                if not req.specifier.contains(ver, prereleases=True):
                    mancano.append(f"{req} (per {chi}; nella cartella c'e' {n} {ver})")
    if mancano:
        raise SystemExit("ruote mancanti per " + piatt["nome"] + ": " + ", ".join(mancano)
                         + ("" if scarica else "\n(con --scarica lo script prova a scaricarle)"))
    return sorted(scelte.values())


def controlla_dipendenze(sp, amb):
    """Ogni dipendenza dichiarata dai pacchetti installati (valutata per la piattaforma di arrivo, Python 3.13) deve
    esserci, nella versione giusta: con --no-deps pip non lo controlla, e un pacchetto mancante si scopre solo sul
    computer di chi gioca."""
    from packaging.requirements import Requirement
    from packaging.utils import canonicalize_name
    presenti = {}
    for m in sp.glob("*.dist-info/METADATA"):
        testo = m.read_text(encoding="utf-8", errors="replace")
        campi = dict(r.split(":", 1) for r in testo.splitlines()[:20] if r.startswith(("Name:", "Version:")))
        if "Name" in campi:
            presenti[canonicalize_name(campi["Name"].strip())] = (campi.get("Version", "").strip(), testo)
    mancano = set()
    for d in DIPENDENZE:
        if canonicalize_name(Requirement(d).name) not in presenti:
            mancano.add(f"{d} (per Ryokan)")
    for nome, (_, testo) in presenti.items():
        for req in _richieste(testo):
            if not _serve(req, amb):
                continue
            c = canonicalize_name(req.name)
            if c not in presenti:
                mancano.add(f"{req.name} (per {nome})")
            elif not req.specifier.contains(presenti[c][0], prereleases=True):
                mancano.add(f"{req} (per {nome}; installato {presenti[c][0]})")
    if mancano:
        raise SystemExit("dipendenze mancanti nella versione portatile: " + ", ".join(sorted(mancano)))
    print(f"   dipendenze complete ({len(presenti)} pacchetti)")


# --------------------------------------------------------------------------------------------- Python autonomo
def scarica_python(piatt, cartella):
    """Scarica l'archivio di python-build-standalone per la piattaforma e ne controlla l'impronta SHA-256."""
    nome = f"cpython-{PYTHON['versione']}+{PYTHON['rilascio']}-{piatt['sistema']}-{piatt['variante']}.tar.gz"
    dest = Path(cartella) / nome
    base = f"{PYTHON['indirizzo']}/{PYTHON['rilascio']}/"
    somme = Path(cartella) / f"SHA256SUMS-{PYTHON['rilascio']}"
    Path(cartella).mkdir(parents=True, exist_ok=True)
    if not somme.exists():
        subprocess.check_call(["curl", "-sSfL", "-o", str(somme), base + "SHA256SUMS"])
    if not dest.exists():
        print("   scarico", nome)
        subprocess.check_call(["curl", "-sSfL", "-o", str(dest), base + nome.replace("+", "%2B")])
    attesa = next((r.split()[0] for r in somme.read_text().splitlines() if r.endswith(" " + nome)), None)
    if attesa != hashlib.sha256(dest.read_bytes()).hexdigest():
        dest.unlink()
        raise SystemExit(f"impronta SHA-256 sbagliata per {nome}: file tolto, riprovare")
    return dest


def estrai_python(archivio, dove, piatt):
    with tarfile.open(archivio) as tf:
        tf.extractall(dove, filter="data")         # crea dove/python/
    exe = dove / "python" / piatt["eseguibile"]
    if not exe.exists():
        raise SystemExit(f"l'archivio non sembra un Python per {piatt['nome']} (manca {piatt['eseguibile']})")
    # controllo del formato dell'eseguibile, per non mettere un Python per Linux nello .zip per Mac
    inizio = exe.read_bytes()[:20]
    atteso = {"windows": b"MZ", "linux": b"\x7fELF"}.get(piatt["nome"].split("-")[0], None)
    if piatt["nome"].startswith("macos"):
        cpu = int.from_bytes(inizio[4:8], "little")
        if inizio[:4] != b"\xcf\xfa\xed\xfe" or cpu != (0x0100000C if "arm64" in piatt["nome"] else 0x01000007):
            raise SystemExit(f"l'archivio non contiene un Python per {piatt['nome']}")
    elif not inizio.startswith(atteso):
        raise SystemExit(f"l'archivio non contiene un Python per {piatt['nome']}")
    return dove / "python" / piatt["librerie"]


# -------------------------------------------------------------------------------------------------- costruzione
def main():
    ap = argparse.ArgumentParser(description="Costruisce la versione portatile di Ryokan.")
    ap.add_argument("--piattaforma", choices=list(PIATTAFORME), default="windows")
    ap.add_argument("--python", help="archivio install_only di python-build-standalone per la piattaforma "
                                     "(con --scarica si puo' omettere)")
    ap.add_argument("--ruote", required=True, help="cartella con i .whl per la piattaforma")
    ap.add_argument("--scarica", action="store_true", help="scarica le ruote (e il Python) che mancano")
    ap.add_argument("--guida", nargs="*", default=[], help="guide da includere (i PDF; i .docx restano fuori dai pacchetti)")
    ap.add_argument("--uscita", default=str(QUI / "dist"))
    ap.add_argument("--impostazioni", help="impostazioni.json iniziale da mettere nella cartella impostazioni "
                                           "(non per macOS, che usa ~/.config/ryokan)")
    ap.add_argument("--pezzi-mb", type=float, default=20,
                    help="divide anche il file finale in pezzi di questi MB, con ricomponi.bat o ricomponi-*.sh "
                         "(0 = non dividere)")
    a = ap.parse_args()
    piatt = PIATTAFORME[a.piattaforma]
    if piatt["nome"] != "windows" and os.name == "nt":
        raise SystemExit("le versioni per Linux e macOS vanno costruite da Linux o macOS (servono i permessi "
                         "di esecuzione dei file, che Windows non conserva)")

    print("0/4 Ruote", "(scarico quelle che mancano)" if a.scarica else "")
    ruote = risolvi(piatt, a.ruote, a.scarica)
    print(f"   {len(ruote)} ruote per {piatt['nome']}")
    archivio = a.python or (scarica_python(piatt, Path(a.ruote).parent) if a.scarica else None)
    if not archivio:
        raise SystemExit("manca --python (oppure usa --scarica)")

    nome = f"Ryokan-{__version__}-{piatt['nome']}"
    usc = Path(a.uscita)
    base = usc / nome
    shutil.rmtree(base, ignore_errors=True)
    base.mkdir(parents=True)
    # su macOS il Python e il gioco stanno dentro l'applicazione, in Ryokan.app/Contents/Resources
    casa = base / "Ryokan.app" / "Contents" / "Resources" if piatt["nome"].startswith("macos") else base
    casa.mkdir(parents=True, exist_ok=True)

    print("1/4 Python autonomo")
    sp = estrai_python(archivio, casa, piatt)

    print("2/4 Librerie (dalle ruote scelte, senza far risolvere le dipendenze a pip)")
    cmd = [sys.executable, "-m", "pip", "install", "--quiet", "--no-index", "--no-deps", "--target", str(sp),
           "--python-version", "3.13", "--implementation", "cp", "--only-binary=:all:", "--no-compile"]
    for s in piatt["ruote"]():
        cmd += ["--platform", s]
    subprocess.check_call(cmd + [str(w) for w in ruote])
    controlla_dipendenze(sp, piatt["amb"])
    shutil.rmtree(sp / "bin", ignore_errors=True)
    # alleggerire: simboli di debug (.pdb, solo Windows); di BrainFlow restano solo le tre librerie che il modulo
    # Python carica (BoardController, DataHandler, MLModule) per il sistema di arrivo. Le altre servono ad altre
    # schede (Muse, Unicorn, eego, BrainBit, gForce, Bluetooth) e BoardController le apre solo per quelle: la
    # Knight Board passa dalla porta seriale. Alcune sono programmi chiusi dei produttori, quindi toglierle rende
    # anche piu' pulita la licenza.
    via = list((casa / "python").rglob("*.pdb"))
    via += [f for f in (sp / "brainflow" / "lib").glob("*") if f.name not in piatt["brainflow"]]
    for f in via:
        f.unlink()
    print(f"   tolti {len(via)} file non necessari alla Knight Board su {piatt['nome']}")

    print("3/4 Gioco, licenza, guide")
    shutil.copytree(QUI / "ryokan", casa / "ryokan", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for f in ("LICENSE.txt", "LICENSE-CC-BY-NC-SA-4.0.txt", "CREDITI_IT.md", "CREDITS_EN.md", "CREDITS_FR.md", "CREDITOS_ES.md", "README.md", "LEGGIMI.md", "LISEZMOI.md", "LEAME.md"):
        if (QUI / f).exists():
            shutil.copy2(QUI / f, base / f)
    for g in a.guida:
        shutil.copy2(g, base / Path(g).name)
    # copy2 copia anche i permessi: se i sorgenti sono a sola lettura, su Linux e macOS una nuova estrazione
    # nella stessa cartella non riuscirebbe a sovrascriverli. Si rendono scrivibili per il proprietario.
    for p in [casa / "ryokan", *(casa / "ryokan").rglob("*"), *base.glob("*")]:
        p.chmod(p.stat().st_mode | stat.S_IWUSR)
    if piatt["nome"] == "windows":
        (base / "Ryokan.bat").write_text(BAT.replace("\n", "\r\n"), encoding="ascii")
        (base / "Ryokan (con messaggi).bat").write_text(BAT_CONSOLE.replace("\n", "\r\n"), encoding="ascii")
    elif piatt["nome"].startswith("linux"):
        eseguibile(base / "Ryokan.sh", SH_LINUX)
    else:
        prepara_app(base, piatt)
    if a.impostazioni and not piatt["nome"].startswith("macos"):   # impostazioni iniziali: il gioco le prende al
        (base / "impostazioni").mkdir()                                # primo avvio se non ne ha gia'
        shutil.copy2(a.impostazioni, base / "impostazioni" / "impostazioni.json")

    print("4/4 Archivio")
    if piatt["nome"].startswith("linux"):
        fin = autoestraibile(base, usc)
    else:
        fin = usc / f"{nome}.zip"
        with zipfile.ZipFile(fin, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            for p in sorted(base.rglob("*")):
                metti_in_zip(zf, p, p.relative_to(usc))
    print(fin, round(fin.stat().st_size / 1e6, 1), "MB")
    if a.pezzi_mb:
        dividi(fin, a.pezzi_mb, piatt)


def eseguibile(f, testo):
    f.write_text(testo, encoding="utf-8", newline="\n")
    f.chmod(0o755)


def metti_in_zip(zf, p, nome):
    """Come zf.write, ma i collegamenti simbolici (nel Python per macOS: bin/python3 -> python3.13) restano
    collegamenti invece di diventare copie; i permessi di esecuzione restano nello zip."""
    if p.is_symlink():
        zi = zipfile.ZipInfo(str(nome), date_time=(2026, 1, 1, 0, 0, 0))
        zi.create_system = 3                                # 3 = Unix: Archive Utility rispetta i permessi
        zi.external_attr = (stat.S_IFLNK | 0o777) << 16
        zf.writestr(zi, os.readlink(p))
    else:
        zf.write(p, nome)


def prepara_app(base, piatt):
    """Ryokan.app minima: Info.plist, lo script di avvio in Contents/MacOS, l'icona in Contents/Resources."""
    cont = base / "Ryokan.app" / "Contents"
    (cont / "MacOS").mkdir(parents=True, exist_ok=True)
    eseguibile(cont / "MacOS" / "Ryokan", SH_MACOS_APP)
    info = {
        "CFBundleName": "Ryokan", "CFBundleDisplayName": "Ryōkan", "CFBundleIdentifier": "info.casciano.ryokan",
        "CFBundleExecutable": "Ryokan", "CFBundlePackageType": "APPL", "CFBundleInfoDictionaryVersion": "6.0",
        "CFBundleShortVersionString": __version__, "CFBundleVersion": __version__,
        "LSMinimumSystemVersion": piatt["macos_minimo"], "NSHighResolutionCapable": True,
        "LSApplicationCategoryType": "public.app-category.games",
        "NSHumanReadableCopyright": "© 2026 Davide Casciano, PolyForm Noncommercial 1.0.0",
        # senza questa frase macOS chiude il programma la prima volta che usa il Bluetooth (fascia cardiaca)
        "NSBluetoothAlwaysUsageDescription":
            "Ryōkan usa il Bluetooth per collegarsi alla fascia cardiaca. / "
            "Ryōkan uses Bluetooth to connect to the heart-rate strap.",
    }
    if icona_icns(cont / "Resources" / "Ryokan.icns"):
        info["CFBundleIconFile"] = "Ryokan"
    with open(cont / "Info.plist", "wb") as f:
        plistlib.dump(info, f)
    (cont / "PkgInfo").write_text("APPL????", encoding="ascii")
    eseguibile(base / "Ryokan.command", SH_MACOS_COMMAND)
    cpu = "Mac con chip Apple" if "arm64" in piatt["nome"] else "Mac con processore Intel"
    (base / "LEGGIMI-macOS.txt").write_text(
        LEGGIMI_MACOS.format(ver=__version__, cpu=cpu, piatt=piatt["nome"]), encoding="utf-8")


ICONA = """
import os, sys
os.environ["SDL_VIDEODRIVER"] = "dummy"
sys.path.insert(0, sys.argv[1])
import pygame
from ryokan import grafica as g
pygame.init()
grande = g.Temari(510, 0, 48, 48).immagine()       # la stessa palla ricamata dell'icona della finestra
for lato in (128, 256, 512, 1024):
    pygame.image.save(pygame.transform.smoothscale(grande, (lato, lato)), os.path.join(sys.argv[2], f"{lato}.png"))
"""


def icona_icns(dest):
    """Icona dell'applicazione: la palla ricamata (temari) che il gioco usa per la finestra, disegnata con pygame
    del computer che costruisce. Il formato .icns di Apple puo' contenere direttamente immagini PNG
    (ic07 = 128, ic08 = 256, ic09 = 512, ic10 = 1024 pixel). Se pygame o numpy mancano, niente icona."""
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run([sys.executable, "-c", ICONA, str(QUI), tmp], capture_output=True, text=True)
        if r.returncode:
            print("   icona non creata (serve pygame-ce con numpy nel Python che costruisce)")
            return False
        blocchi = b""
        for tipo, lato in ((b"ic07", 128), (b"ic08", 256), (b"ic09", 512), (b"ic10", 1024)):
            png = Path(tmp, f"{lato}.png").read_bytes()
            blocchi += tipo + (8 + len(png)).to_bytes(4, "big") + png
    dest.write_bytes(b"icns" + (8 + len(blocchi)).to_bytes(4, "big") + blocchi)
    return True


TESTA_RUN = """#!/bin/sh
# Ryokan {ver} per Linux (x86_64): pacchetto autoestraibile.
# Uso:  sh {file} [--cartella DOVE] [--solo-estrai]
#   senza opzioni estrae il gioco in ~/Ryokan-{ver} e lo avvia;
#   --cartella DOVE   lo estrae nella cartella DOVE (che viene creata se non c'e');
#   --solo-estrai     lo estrae senza avviarlo.
# Poi si avvia con DOVE/Ryokan.sh. Le impostazioni stanno in ~/.config/ryokan e restano da una versione all'altra.
set -e
DOVE="$HOME/Ryokan-{ver}"
AVVIA=1
while [ $# -gt 0 ]; do
  case "$1" in
    --cartella) [ $# -ge 2 ] || {{ echo "manca la cartella dopo --cartella"; exit 2; }}; DOVE="$2"; shift 2 ;;
    --cartella=*) DOVE="${{1#--cartella=}}"; shift ;;
    --solo-estrai) AVVIA=0; shift ;;
    -h|--help|--aiuto) sed -n '2,8p' "$0"; exit 0 ;;
    *) echo "opzione sconosciuta: $1 (vedi: sh $0 --aiuto)"; exit 2 ;;
  esac
done
RIGA={riga}
if command -v md5sum >/dev/null 2>&1; then
  M=$(tail -n +$RIGA "$0" | md5sum | cut -d' ' -f1)
  if [ "$M" != "{md5}" ]; then
    echo "Il file sembra incompleto o rovinato (impronta MD5 diversa): va scaricato di nuovo."
    exit 1
  fi
fi
mkdir -p "$DOVE"
echo "Estraggo Ryokan in $DOVE ..."
tail -n +$RIGA "$0" | tar -xzf - -C "$DOVE" --strip-components=1
echo "Fatto. Per avviarlo in seguito: $DOVE/Ryokan.sh"
if [ $AVVIA = 1 ]; then
  exec "$DOVE/Ryokan.sh"
fi
exit 0
"""


def autoestraibile(base, usc):
    """Pacchetto .run per Linux, alla maniera di makeself: uno script sh seguito da un archivio tar.gz. Lo script
    conta le proprie righe, passa a tar quello che viene dopo e lo estrae."""
    tgz = usc / f"{base.name}.tar.gz"
    with tarfile.open(tgz, "w:gz", compresslevel=6) as tf:
        tf.add(base, arcname=base.name)                # i collegamenti simbolici e i permessi restano
    dati = tgz.read_bytes()
    tgz.unlink()
    fin = usc / f"{base.name.replace('-linux-x86_64', '')}-linux-x86_64.run"
    campi = {"ver": __version__, "file": fin.name, "md5": hashlib.md5(dati).hexdigest()}
    righe = TESTA_RUN.format(riga=0, **campi).count("\n")     # il numero di righe non dipende da 'riga'
    testa = TESTA_RUN.format(riga=righe + 1, **campi)
    fin.write_bytes(testa.encode("utf-8") + dati)
    fin.chmod(0o755)
    return fin


RICOMPONI = r"""@echo off
rem Ricompone {nome} dai pezzi .001, .002, ... che stanno in questa cartella, poi ne controlla l'impronta (MD5).
cd /d "%~dp0"
copy /b /y {lista} "{nome}" >nul
if errorlevel 1 (
  echo Non riesco a ricomporre lo zip: controlla che ci siano tutti i pezzi.
  pause
  exit /b 1
)
echo Zip ricomposto: {nome}
echo Impronta attesa: {md5}
certutil -hashfile "{nome}" MD5
echo Se le due impronte sono uguali lo zip e' integro: ora si puo' scompattare con "Estrai tutto".
pause
"""

RICOMPONI_SH = """#!/bin/sh
# Ricompone {nome} dai pezzi .001, .002, ... che stanno in questa cartella, poi ne controlla l'impronta (MD5).
# Uso: sh {script}
cd "$(dirname "$0")" || exit 1
cat {lista} > "{nome}" || {{ echo "Non riesco a ricomporre il file: controlla che ci siano tutti i pezzi."; exit 1; }}
if command -v md5sum >/dev/null 2>&1; then M=$(md5sum "{nome}" | cut -d' ' -f1); else M=$(md5 -q "{nome}"); fi
if [ "$M" = "{md5}" ]; then
  echo "File ricomposto e integro: {nome}"
else
  echo "Attenzione: impronta diversa ($M invece di {md5}): un pezzo manca o e' rovinato."
  exit 1
fi
"""


def dividi(z, mb, piatt):
    """Divide il file finale in pezzi da 'mb' megabyte (file.001, .002, ...) e scrive lo script che li ricompone:
    ricomponi.bat per Windows (copy /b, senza programmi in piu'; anche 7-Zip apre direttamente il .001),
    ricomponi-<piattaforma>.sh per Linux e macOS (cat)."""
    dati = z.read_bytes()
    passo = int(mb * 1024 * 1024)
    pezzi = []
    for k, i in enumerate(range(0, len(dati), passo), 1):
        p = z.with_name(f"{z.name}.{k:03d}")
        p.write_bytes(dati[i:i + passo])
        pezzi.append(p.name)
    md5 = hashlib.md5(dati).hexdigest()
    if piatt["nome"] == "windows":
        bat = RICOMPONI.format(nome=z.name, lista="+".join(f'"{p}"' for p in pezzi), md5=md5)
        (z.parent / "ricomponi.bat").write_text(bat.replace("\n", "\r\n"), encoding="ascii")
    else:
        script = f"ricomponi-{piatt['nome']}.sh"
        eseguibile(z.parent / script, RICOMPONI_SH.format(nome=z.name, script=script, md5=md5,
                                                         lista=" ".join(f'"{p}"' for p in pezzi)))
    print(len(pezzi), "pezzi da", mb, "MB, md5", md5)


if __name__ == "__main__":
    main()
