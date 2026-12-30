# Ryōkan - Copyright (C) 2026 Davide Casciano
# SPDX-License-Identifier: LicenseRef-PolyForm-Noncommercial-1.0.0
"""Costruisce la guida Word di Ryōkan da un file di contenuti (strumenti/guida/<lingua>.py).

Uso: python strumenti/guida_docx.py it --immagini cartella_schermate --foto cartella_foto --uscita Guida_Ryokan_IT.docx

Il file di contenuti definisce TITOLO, SOTTOTITOLO, RIGA_AUTORE, INDICE_TITOLO, PAGINA e BLOCCHI, una lista di tuple:
  ("h1", testo) ("h2", testo) ("p", testo) ("ul", [voci]) ("ol", [voci]) ("nota", testo)
  ("tab", [intestazioni], [[celle], ...], [larghezze in cm]) ("img", file, didascalia) ("foto", file, didascalia)
  ("rif", testo)  voce di bibliografia con rientro sporgente
Nel testo: **grassetto**, *corsivo*, [testo](https://indirizzo).
"""
import argparse
import importlib.util
import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

INCHIOSTRO = RGBColor(0x26, 0x22, 0x1E)
VERMIGLIO = RGBColor(0xB0, 0x3A, 0x28)
GRIGIO = RGBColor(0x60, 0x58, 0x50)
CORPO = "Calibri"
TITOLI = "Georgia"


def immagine(percorso):
    """Le schermate PNG diventano JPEG di buona qualita': la guida pesa un quarto e a stampa non cambia nulla."""
    from io import BytesIO
    from PIL import Image
    if not str(percorso).lower().endswith(".png"):
        return str(percorso)
    buf = BytesIO()
    Image.open(percorso).convert("RGB").save(buf, "JPEG", quality=88, optimize=True)
    buf.seek(0)
    return buf


def carica(lingua):
    p = Path(__file__).resolve().parent / "guida" / f"{lingua}.py"
    spec = importlib.util.spec_from_file_location(f"guida_{lingua}", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def collegamento(par, testo, url):
    parte = par.part
    r_id = parte.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
                           is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), r_id)
    r = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    st = OxmlElement("w:rStyle")
    st.set(qn("w:val"), "Hyperlink")
    rpr.append(st)
    col = OxmlElement("w:color"); col.set(qn("w:val"), "2C3E60"); rpr.append(col)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rpr.append(u)
    r.append(rpr)
    t = OxmlElement("w:t"); t.text = testo; t.set(qn("xml:space"), "preserve")
    r.append(t)
    h.append(r)
    par._p.append(h)


TOKEN = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|\[[^\]]+\]\([^)]+\))")


def scrivi(par, testo, grassetto=False, colore=None, dimensione=None):
    for pezzo in TOKEN.split(testo):
        if not pezzo:
            continue
        if pezzo.startswith("**"):
            r = par.add_run(pezzo[2:-2]); r.bold = True
        elif pezzo.startswith("*"):
            r = par.add_run(pezzo[1:-1]); r.italic = True
            r.bold = grassetto or None
        elif pezzo.startswith("["):
            m = re.match(r"\[([^\]]+)\]\(([^)]+)\)", pezzo)
            collegamento(par, m.group(1), m.group(2))
            continue
        else:
            r = par.add_run(pezzo)
            if grassetto:
                r.bold = True
        if colore is not None:
            r.font.color.rgb = colore
        if dimensione:
            r.font.size = Pt(dimensione)


def ombreggia(cella, colore):
    tcpr = cella._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), colore)
    tcpr.append(sh)


def bordi_tabella(tab, colore="B9AE9C"):
    tblpr = tab._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for lato in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{lato}")
        e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:space"), "0"); e.set(qn("w:color"), colore)
        b.append(e)
    tblpr.append(b)


def larghezze_fisse(tab, cm):
    """Larghezze vere delle colonne: Word e LibreOffice leggono la griglia e il layout fisso, non solo le celle."""
    tw = [int(Cm(x).twips) for x in cm]
    tblpr = tab._tbl.tblPr
    for vecchio in tblpr.findall(qn("w:tblW")) + tblpr.findall(qn("w:tblLayout")):
        tblpr.remove(vecchio)
    w = OxmlElement("w:tblW"); w.set(qn("w:w"), str(sum(tw))); w.set(qn("w:type"), "dxa"); tblpr.append(w)
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblpr.append(lay)
    griglia = tab._tbl.tblGrid
    for i, gc in enumerate(griglia.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(tw[i]))
    for riga in tab.rows:
        for i, c in enumerate(riga.cells):
            tcpr = c._tc.get_or_add_tcPr()
            for vecchio in tcpr.findall(qn("w:tcW")):
                tcpr.remove(vecchio)
            e = OxmlElement("w:tcW"); e.set(qn("w:w"), str(tw[i])); e.set(qn("w:type"), "dxa")
            tcpr.insert(0, e)


def nuova_numerazione(doc):
    """Un elenco numerato che riparte da 1: nuova istanza w:num sullo stesso modello di «List Number»."""
    numeri = doc.part.numbering_part.numbering_definitions._numbering
    stile = doc.styles["List Number"]
    num_id = stile.element.pPr.numPr.numId.val
    astratto = None
    for n in numeri.findall(qn("w:num")):
        if n.get(qn("w:numId")) == str(num_id):
            astratto = n.find(qn("w:abstractNumId")).get(qn("w:val"))
    nuovo = max(int(n.get(qn("w:numId"))) for n in numeri.findall(qn("w:num"))) + 1
    n = OxmlElement("w:num"); n.set(qn("w:numId"), str(nuovo))
    a = OxmlElement("w:abstractNumId"); a.set(qn("w:val"), astratto); n.append(a)
    o = OxmlElement("w:lvlOverride"); o.set(qn("w:ilvl"), "0")
    so = OxmlElement("w:startOverride"); so.set(qn("w:val"), "1"); o.append(so); n.append(o)
    numeri.append(n)
    return nuovo


def numera(par, num_id):
    ppr = par._p.get_or_add_pPr()
    np_ = OxmlElement("w:numPr")
    il = OxmlElement("w:ilvl"); il.set(qn("w:val"), "0"); np_.append(il)
    ni = OxmlElement("w:numId"); ni.set(qn("w:val"), str(num_id)); np_.append(ni)
    ppr.insert(0, np_)


def ripeti_intestazione(riga):
    trpr = riga._tr.get_or_add_trPr()
    e = OxmlElement("w:tblHeader"); e.set(qn("w:val"), "true")
    trpr.append(e)


def campo(par, istruzione, segnaposto=""):
    r = par.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = istruzione
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t"); t.text = segnaposto
    f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end")
    for e in (f1, it, f2, t, f3):
        r._r.append(e)


def stili(doc):
    st = doc.styles
    n = st["Normal"]
    n.font.name = CORPO; n.font.size = Pt(11); n.font.color.rgb = INCHIOSTRO
    n.element.rPr.rFonts.set(qn("w:eastAsia"), CORPO)
    n.paragraph_format.space_after = Pt(6); n.paragraph_format.line_spacing = 1.12
    for nome, dim, prima, dopo in (("Heading 1", 18, 18, 8), ("Heading 2", 13.5, 12, 4), ("Title", 30, 0, 4)):
        s = st[nome]
        s.font.name = TITOLI; s.font.size = Pt(dim); s.font.bold = nome != "Title"
        s.font.color.rgb = INCHIOSTRO if nome != "Heading 2" else VERMIGLIO
        rpr = s.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts"); rpr.append(rf)
        for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rf.set(qn(k), TITOLI)
        s.paragraph_format.space_before = Pt(prima); s.paragraph_format.space_after = Pt(dopo)
        s.paragraph_format.keep_with_next = True
    for nome in ("List Bullet", "List Number"):
        st[nome].font.name = CORPO; st[nome].font.size = Pt(11)
        st[nome].paragraph_format.space_after = Pt(3)
    cap = st["Caption"]
    cap.font.name = CORPO; cap.font.size = Pt(9.5); cap.font.italic = True; cap.font.bold = False
    cap.font.color.rgb = GRIGIO


def stile_indice(doc, nome, rientro):
    """Stili «TOC 1» e «TOC 2» (quelli che Word usa per l'indice), con il numero di pagina a destra e i puntini."""
    from docx.enum.style import WD_STYLE_TYPE
    from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
    try:
        s = doc.styles[nome]
    except KeyError:
        s = doc.styles.add_style(nome, WD_STYLE_TYPE.PARAGRAPH)
    s.base_style = doc.styles["Normal"]
    s.font.name = CORPO; s.font.size = Pt(11 if nome.endswith("1") else 10.5)
    s.font.bold = nome.endswith("1")
    pf = s.paragraph_format
    pf.left_indent = Cm(rientro); pf.space_before = Pt(6 if nome.endswith("1") else 0); pf.space_after = Pt(1)
    pf.tab_stops.add_tab_stop(Cm(16.6), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    return s


def indice(doc, m, pagine):
    """L'indice gia' scritto (titoli dei capitoli e delle sezioni con la pagina), dentro un campo TOC: si legge subito
    in Word e in LibreOffice, e Word lo puo' comunque aggiornare. pagine: {titolo: pagina}, dalla prima costruzione."""
    voci = [(b[0], b[1]) for b in m.BLOCCHI if b[0] in ("h1", "h2")]
    st = {"h1": stile_indice(doc, "TOC 1", 0), "h2": stile_indice(doc, "TOC 2", 0.6)}
    for i, (tipo, testo) in enumerate(voci):
        p = doc.add_paragraph(style=st[tipo])
        if i == 0:
            r = p.add_run()
            f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = 'TOC \\o "1-2" \\z \\u'
            f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate")
            for e in (f1, it, f2):
                r._r.append(e)
        p.add_run(re.sub(r"\*\*", "", testo))
        p.add_run("\t" + str((pagine or {}).get(testo, 88)))
        if i == len(voci) - 1:
            r = p.add_run()
            f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end")
            r._r.append(f3)


def pagine_dei_titoli(docx, titoli):
    """Pagina di ogni titolo, dal PDF fatto da LibreOffice (stessa impaginazione A4, stessi caratteri)."""
    import subprocess, tempfile, shutil, unicodedata
    tmp = Path(tempfile.mkdtemp())
    shutil.copy(docx, tmp / "g.docx")
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(tmp), str(tmp / "g.docx")],
                   check=True, capture_output=True, timeout=600)
    testo = subprocess.run(["pdftotext", "-layout", str(tmp / "g.pdf"), "-"], check=True, capture_output=True,
                           text=True).stdout
    norm = lambda x: re.sub(r"\s+", " ", unicodedata.normalize("NFC", x)).strip()
    fogli = [[norm(r) for r in f.splitlines()] for f in testo.split("\f")]
    out, da = {}, 1                                   # dopo il frontespizio
    for t_ in titoli:
        cerca = norm(re.sub(r"\*\*", "", t_))[:38]
        for k in range(da, len(fogli)):
            if any(r.startswith(cerca) and not re.search(r"\.{4,}|…", r) for r in fogli[k]):   # non le righe dell'indice
                out[t_] = k + 1; da = k
                break
    shutil.rmtree(tmp, ignore_errors=True)
    return out


def ripulisci_metadati(percorso, titolo, lingua):
    """Metadati senza nomi di persone o di programmi: niente autore, «generated by python-docx», applicazione e
    modello del file di partenza, anteprima, identificativi delle revisioni; data fissa dell'uscita."""
    import zipfile
    z = zipfile.ZipFile(percorso)
    parti = {n: z.read(n) for n in z.namelist()}
    z.close()
    esc = lambda x: x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    data = "2026-12-30T00:00:00Z"
    parti["docProps/core.xml"] = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        f'<dc:title>{esc(titolo)}</dc:title><dc:language>{lingua}</dc:language>'
        f'<dcterms:created xsi:type="dcterms:W3CDTF">{data}</dcterms:created>'
        f'<dcterms:modified xsi:type="dcterms:W3CDTF">{data}</dcterms:modified></cp:coreProperties>').encode()
    parti["docProps/app.xml"] = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" '
        'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"></Properties>').encode()
    parti.pop("docProps/thumbnail.jpeg", None)
    rel = parti["_rels/.rels"].decode()
    rel = re.sub(r'<Relationship [^>]*thumbnail[^>]*/>', "", rel)
    parti["_rels/.rels"] = rel.encode()
    ct = parti["[Content_Types].xml"].decode()
    ct = re.sub(r'<Override [^>]*thumbnail[^>]*/>', "", ct)
    parti["[Content_Types].xml"] = ct.encode()
    se = parti["word/settings.xml"].decode()
    se = re.sub(r"<w:rsids>.*?</w:rsids>", "", se, flags=re.S)
    se = re.sub(r'<w:attachedTemplate [^>]*/>', "", se)
    parti["word/settings.xml"] = se.encode()
    for n in list(parti):
        if n.startswith("word/") and n.endswith(".xml"):
            parti[n] = re.sub(rb' w:rsid[A-Za-z]*="[0-9A-F]{8}"', b"", parti[n])
    with zipfile.ZipFile(percorso, "w", zipfile.ZIP_DEFLATED) as zo:
        for n, v in parti.items():
            zi = zipfile.ZipInfo(n, date_time=(2026, 12, 30, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED
            zo.writestr(zi, v)


def costruisci(lingua, immagini, foto, uscita, pagine=None, pdf=False):
    m = carica(lingua)
    doc = Document()
    stili(doc)
    sez = doc.sections[0]
    sez.page_height, sez.page_width = Cm(29.7), Cm(21.0)
    for lato in ("left_margin", "right_margin"):
        setattr(sez, lato, Cm(2.2))
    sez.top_margin, sez.bottom_margin = Cm(2.0), Cm(2.0)

    # piè di pagina: numero di pagina
    pf = sez.footer.paragraphs[0]; pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = pf.add_run(f"Ryōkan · {m.PAGINA} "); r.font.size = Pt(9); r.font.color.rgb = GRIGIO
    campo(pf, "PAGE", "1")

    # frontespizio
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run("良寛"); r.font.size = Pt(44); r.font.color.rgb = INCHIOSTRO
    doc.add_paragraph(m.TITOLO, style="Title")
    p = doc.add_paragraph(); scrivi(p, m.SOTTOTITOLO, colore=VERMIGLIO, dimensione=13)
    for riga in m.RIGHE_FRONTESPIZIO:
        p = doc.add_paragraph(); scrivi(p, riga, colore=GRIGIO, dimensione=10)
    if getattr(m, "FOTO_FRONTESPIZIO", None):
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(18)
        p.add_run().add_picture(immagine(Path(immagini) / m.FOTO_FRONTESPIZIO), width=Cm(14))
    p = doc.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE)
    p = doc.add_paragraph(); r = p.add_run(m.INDICE_TITOLO); r.bold = True; r.font.size = Pt(16)
    r.font.name = TITOLI
    indice(doc, m, pagine)
    p = doc.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE)

    primo_h1 = True
    for b in m.BLOCCHI:
        tipo = b[0]
        if tipo == "h1":
            if not primo_h1:
                doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
            primo_h1 = False
            doc.add_heading(b[1], level=1)
        elif tipo == "h2":
            doc.add_heading(b[1], level=2)
        elif tipo == "p":
            scrivi(doc.add_paragraph(), b[1])
        elif tipo in ("ul", "ol"):
            num_id = nuova_numerazione(doc) if tipo == "ol" else None
            for v in b[1]:
                par = doc.add_paragraph(style="List Bullet" if tipo == "ul" else "List Number")
                if num_id:
                    numera(par, num_id)
                scrivi(par, v)
        elif tipo == "nota":
            t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
            c = t.rows[0].cells[0]; ombreggia(c, "F3EEE3")
            bordi_tabella(t, "D8CDB8"); larghezze_fisse(t, [16.6])
            par = c.paragraphs[0]; scrivi(par, b[1]); par.paragraph_format.space_after = Pt(2)
            doc.add_paragraph().paragraph_format.space_after = Pt(0)
        elif tipo == "tab":
            intest, righe, larg = b[1], b[2], b[3]
            t = doc.add_table(rows=1 + len(righe), cols=len(intest)); t.alignment = WD_TABLE_ALIGNMENT.CENTER
            bordi_tabella(t)
            t.autofit = False
            for i, h in enumerate(intest):
                c = t.rows[0].cells[i]; ombreggia(c, "EAE2D2")
                scrivi(c.paragraphs[0], h, grassetto=True, dimensione=10)
            ripeti_intestazione(t.rows[0])
            for j, riga in enumerate(righe, 1):
                for i, testo in enumerate(riga):
                    c = t.rows[j].cells[i]
                    scrivi(c.paragraphs[0], testo, dimensione=10)
            larghezze_fisse(t, larg)
            for riga in t.rows:
                for c in riga.cells:
                    for par in c.paragraphs:
                        par.paragraph_format.space_after = Pt(2)
            doc.add_paragraph().paragraph_format.space_after = Pt(0)
        elif tipo in ("img", "foto"):
            cart = immagini if tipo == "img" else foto
            larghezza = Cm(16.6) if tipo == "img" else Cm(b[3] if len(b) > 3 else 9)
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True; p.paragraph_format.space_after = Pt(2)
            p.add_run().add_picture(immagine(Path(cart) / b[1]), width=larghezza)
            cap = doc.add_paragraph(style="Caption"); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            scrivi(cap, b[2])
        elif tipo == "foto2":
            # due foto affiancate in una tabella senza bordi
            t = doc.add_table(rows=2, cols=2); t.alignment = WD_TABLE_ALIGNMENT.CENTER
            larghezze_fisse(t, [8.3, 8.3])
            for i, (f, d) in enumerate(b[1]):
                c = t.rows[0].cells[i]; c.width = Cm(8.2)
                pp = c.paragraphs[0]; pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pp.add_run().add_picture(str(Path(foto) / f), width=Cm(7.6))
                cc = t.rows[1].cells[i]; cc.width = Cm(8.2)
                pc = cc.paragraphs[0]; pc.style = doc.styles["Caption"]; pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
                scrivi(pc, d)
            doc.add_paragraph().paragraph_format.space_after = Pt(0)
        elif tipo == "rif":
            p = doc.add_paragraph(); scrivi(p, b[1])
            p.paragraph_format.left_indent = Cm(1.0); p.paragraph_format.first_line_indent = Cm(-1.0)
            p.paragraph_format.space_after = Pt(4)
            for r in p.runs:
                r.font.size = Pt(10)
        elif tipo == "pb":
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        else:
            raise ValueError(tipo)
    # proprieta' del documento
    doc.save(uscita)
    ripulisci_metadati(uscita, f"{m.TITOLO}: {m.SOTTOTITOLO}", lingua)
    if pagine is None:                            # seconda costruzione con i numeri di pagina veri dell'indice
        titoli = [b[1] for b in m.BLOCCHI if b[0] in ("h1", "h2")]
        pag = pagine_dei_titoli(uscita, titoli)
        mancano = [x for x in titoli if x not in pag]
        if mancano:
            print("titoli non trovati nel PDF:", mancano[:5])
        return costruisci(lingua, immagini, foto, uscita, pag, pdf)
    print("scritta", uscita)
    if pdf:
        fai_pdf(uscita, f"{m.TITOLO}: {m.SOTTOTITOLO}", lingua)


def fai_pdf(docx, titolo, lingua):
    """Il PDF della guida, accanto al .docx, con la stessa impaginazione da cui vengono i numeri dell'indice.
    Metadati: solo titolo e lingua (niente programma che l'ha prodotto, autore o date di creazione)."""
    import subprocess, tempfile, shutil
    docx = Path(docx)
    tmp = Path(tempfile.mkdtemp())
    shutil.copy(docx, tmp / docx.name)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(tmp), str(tmp / docx.name)],
                   check=True, capture_output=True, timeout=600)
    import pypdf
    r = pypdf.PdfReader(str(tmp / (docx.stem + ".pdf")))
    w = pypdf.PdfWriter(clone_from=r)
    w._info = None
    w.add_metadata({"/Title": titolo, "/Lang": lingua})
    if "/Metadata" in w._root_object:
        del w._root_object["/Metadata"]
    from pypdf.generic import NameObject, TextStringObject
    w._root_object[NameObject("/Lang")] = TextStringObject(lingua)
    uscita = docx.with_suffix(".pdf")
    with open(uscita, "wb") as f:
        w.write(f)
    shutil.rmtree(tmp, ignore_errors=True)
    print("scritto", uscita)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("lingua")
    ap.add_argument("--immagini", required=True)
    ap.add_argument("--foto", required=True)
    ap.add_argument("--uscita", required=True)
    ap.add_argument("--pdf", action="store_true", help="fa anche il PDF accanto al .docx")
    a = ap.parse_args()
    costruisci(a.lingua, a.immagini, a.foto, a.uscita, pdf=a.pdf)
