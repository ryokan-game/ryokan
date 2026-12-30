# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Riduce Shippori Mincho ai caratteri usati dal gioco e aggiunge ō/Ō (composti da o/O + macron).

Uso: python strumenti/prepara_fonti.py <cartella con i file originali>
Il font e' sotto SIL Open Font License 1.1: la versione ridotta e' un "Modified Version" e mantiene la licenza;
il nome riservato non e' dichiarato, quindi il nome resta (vedi OFL_ShipporiMincho.txt)."""
import glob
import sys
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent

QUI = Path(__file__).resolve().parent.parent
PACCHETTO = QUI / "ryokan"


def caratteri_usati():
    testo = "".join(open(f, encoding="utf-8").read() for f in glob.glob(str(PACCHETTO / "testi" / "*.json")))
    testo += open(PACCHETTO / "poesie.py", encoding="utf-8").read()
    testo += open(PACCHETTO / "app.py", encoding="utf-8").read() + open(PACCHETTO / "grafica.py", encoding="utf-8").read()
    base = {chr(c) for c in range(0x20, 0x7F)} | {chr(c) for c in range(0xA0, 0x180)}
    base |= set("‘’“”«»–—…·•")
    return sorted((set(testo) | base) - {"ō", "Ō"})


def limiti(font, nome):
    gs = font.getGlyphSet()
    p = BoundsPen(gs)
    gs[nome].draw(p)
    return p.bounds


def aggiungi_macron(font):
    glyf, hmtx = font["glyf"], font["hmtx"]
    xm0, ym0, xm1, ym1 = limiti(font, "macron")
    ordine = font.getGlyphOrder()
    for base, nuovo, cod in (("o", "omacron", 0x014D), ("O", "Omacron", 0x014C)):
        bx0, by0, bx1, by1 = limiti(font, base)
        dx = int(round((bx0 + bx1) / 2 - (xm0 + xm1) / 2))
        alto = by1 + (40 if base == "o" else 60)   # un po' sopra la lettera
        dy = int(round(alto - ym0))
        g = Glyph()
        g.numberOfContours = -1
        c1, c2 = GlyphComponent(), GlyphComponent()
        c1.glyphName, c1.x, c1.y, c1.flags = base, 0, 0, 0x4 | 0x200  # ROUND_XY_TO_GRID, USE_MY_METRICS
        c2.glyphName, c2.x, c2.y, c2.flags = "macron", dx, dy, 0x4
        g.components = [c1, c2]
        glyf.glyphs[nuovo] = g
        if nuovo not in ordine:
            ordine.append(nuovo)
        hmtx.metrics[nuovo] = hmtx.metrics[base]
        if "vmtx" in font:                       # font giapponese: anche le misure verticali
            font["vmtx"].metrics[nuovo] = font["vmtx"].metrics[base]
        for t in font["cmap"].tables:
            if t.isUnicode():
                t.cmap[cod] = nuovo
    font.setGlyphOrder(ordine)
    glyf.glyphOrder = ordine
    font["maxp"].numGlyphs = len(ordine)


def main(origine):
    car = "".join(caratteri_usati())
    for nome in ("ShipporiMincho-Regular.ttf", "ShipporiMincho-Bold.ttf"):
        f = TTFont(Path(origine) / nome)
        op = Options()
        op.layout_features = ["*"]
        op.name_IDs = ["*"]
        op.notdef_outline = True
        s = Subsetter(op)
        s.populate(text=car + "o" + "O" + "¯")
        s.subset(f)
        aggiungi_macron(f)
        dest = PACCHETTO / "risorse" / "fonti" / nome
        f.save(dest)
        print(nome, dest.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
