"""Fungsi bantu pembentuk dokumen .docx dengan format mengikuti contoh SRS.

Format yang diikuti dari dokumen contoh (SRS Blog Artikel):
- kertas A4, margin 2,54 cm di keempat sisi
- Times New Roman 12 pt, spasi 1,5, paragraf rata kanan-kiri
- judul bab kapital, rata tengah, 14 pt tebal, selalu di halaman baru
- subbab 13 pt tebal, sub-subbab 12 pt tebal
- tabel bergaris (Table Grid) dengan baris kepala tebal dan berlatar abu muda
- keterangan gambar di bawah gambar, rata tengah
- nomor halaman di footer, rata tengah
"""

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Times New Roman"
BIRU = RGBColor(0x1F, 0x38, 0x64)
ABU = "EDEDED"
LEBAR_TEKS = 15.9  # cm; A4 21 cm dikurangi margin 2 x 2,54 cm


def dokumen_baru() -> Document:
    doc = Document()

    bagian = doc.sections[0]
    bagian.page_width = Cm(21)
    bagian.page_height = Cm(29.7)
    bagian.top_margin = Cm(2.54)
    bagian.bottom_margin = Cm(2.54)
    bagian.left_margin = Cm(2.54)
    bagian.right_margin = Cm(2.54)
    bagian.header_distance = Cm(1.27)
    bagian.footer_distance = Cm(1.27)

    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(12)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.space_before = Pt(0)

    for nama, ukuran, sebelum, sesudah in (
        ("Heading 1", 14, 0, 12),
        ("Heading 2", 13, 14, 6),
        ("Heading 3", 12, 10, 4),
    ):
        gaya = doc.styles[nama]
        gaya.font.name = FONT
        gaya.font.size = Pt(ukuran)
        gaya.font.bold = True
        gaya.font.color.rgb = RGBColor(0, 0, 0)
        gaya.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        gaya.paragraph_format.space_before = Pt(sebelum)
        gaya.paragraph_format.space_after = Pt(sesudah)
        gaya.paragraph_format.line_spacing = 1.5

    doc.styles["Heading 1"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return doc


# --------------------------------------------------------------------------- teks


def judul_bab(doc, teks: str, halaman_baru: bool = True):
    paragraf = doc.add_heading(teks, level=1)
    paragraf.paragraph_format.page_break_before = halaman_baru
    paragraf.paragraph_format.keep_with_next = True
    return paragraf


def subbab(doc, teks: str, level: int = 2):
    paragraf = doc.add_heading(teks, level=level)
    paragraf.paragraph_format.keep_with_next = True
    return paragraf


def paragraf(doc, teks: str = "", rata: str = "justify", spasi: float = 1.5):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = spasi
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.alignment = {
        "justify": WD_ALIGN_PARAGRAPH.JUSTIFY,
        "center": WD_ALIGN_PARAGRAPH.CENTER,
        "left": WD_ALIGN_PARAGRAPH.LEFT,
        "right": WD_ALIGN_PARAGRAPH.RIGHT,
    }[rata]

    if not teks:
        return p

    # **tebal** dipakai untuk menandai istilah penting di dalam paragraf.
    for i, potong in enumerate(teks.split("**")):
        if not potong:
            continue
        run = p.add_run(potong)
        run.bold = i % 2 == 1
    return p


def daftar(doc, butir, bernomor: bool = True):
    for i, isi in enumerate(butir, start=1):
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.left_indent = Cm(0.75)
        p.paragraph_format.first_line_indent = Cm(-0.75)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.add_run(f"{i}. " if bernomor else "• ")
        for j, potong in enumerate(str(isi).split("**")):
            if not potong:
                continue
            run = p.add_run(potong)
            run.bold = j % 2 == 1


def keterangan(doc, teks: str, sebelum: bool = False):
    p = doc.add_paragraph()
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(14 if not sebelum else 2)
    run = p.add_run(teks)
    run.font.size = Pt(10)
    run.font.bold = True
    run.font.color.rgb = BIRU
    return p


def _latar(sel, warna: str):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), warna)
    sel._tc.get_or_add_tcPr().append(shd)


def tabel(doc, kepala, isi, lebar=None, nomor: str = None, judul: str = None,
          ukuran: float = 10.5):
    if nomor and judul:
        keterangan(doc, f"Tabel {nomor} {judul}", sebelum=True)

    # Lebar kolom diskalakan agar totalnya tidak melebihi lebar teks halaman.
    # Tanpa penskalaan, tabel lima kolom menyusut tidak merata sehingga isi
    # sel terbungkus menjadi banyak baris pendek.
    if lebar:
        total = sum(lebar)
        if total > LEBAR_TEKS:
            lebar = [cm * LEBAR_TEKS / total for cm in lebar]
    else:
        lebar = [LEBAR_TEKS / len(kepala)] * len(kepala)

    tabel_ = doc.add_table(rows=1, cols=len(kepala))
    tabel_.style = "Table Grid"
    tabel_.alignment = WD_TABLE_ALIGNMENT.CENTER
    tabel_.autofit = False

    # Tata letak tetap: Word memakai lebar yang diminta, bukan membagi rata.
    tblPr = tabel_._tbl.tblPr
    tata_letak = OxmlElement("w:tblLayout")
    tata_letak.set(qn("w:type"), "fixed")
    tblPr.append(tata_letak)

    lebar_total = OxmlElement("w:tblW")
    lebar_total.set(qn("w:type"), "dxa")
    lebar_total.set(qn("w:w"), str(int(sum(lebar) * 567)))
    tblPr.append(lebar_total)

    grid = tabel_._tbl.find(qn("w:tblGrid"))
    if grid is None:
        grid = OxmlElement("w:tblGrid")
        tabel_._tbl.insert(1, grid)
    for anak in list(grid):
        grid.remove(anak)
    for cm in lebar:
        kolom = OxmlElement("w:gridCol")
        kolom.set(qn("w:w"), str(int(cm * 567)))
        grid.append(kolom)

    def isi_sel(sel, nilai, tebal: bool, rata: str, ukuran_huruf: float):
        sel.text = ""
        p = sel.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.alignment = rata
        for j, potong in enumerate(str(nilai).split("**")):
            if not potong:
                continue
            run = p.add_run(potong)
            run.bold = tebal or j % 2 == 1
            run.font.size = Pt(ukuran_huruf)
            run.font.name = FONT

    baris_kepala = tabel_.rows[0]
    for i, judul_kolom in enumerate(kepala):
        sel = baris_kepala.cells[i]
        sel.width = Cm(lebar[i])
        isi_sel(sel, judul_kolom, True, WD_ALIGN_PARAGRAPH.CENTER, ukuran)
        _latar(sel, ABU)

    # Ulangi baris kepala bila tabel berlanjut ke halaman berikutnya.
    trpr = baris_kepala._tr.get_or_add_trPr()
    ulang = OxmlElement("w:tblHeader")
    ulang.set(qn("w:val"), "true")
    trpr.append(ulang)

    for baris in isi:
        sel_baris = tabel_.add_row().cells
        for i, nilai in enumerate(baris):
            sel = sel_baris[i]
            sel.width = Cm(lebar[i])
            rata = (
                WD_ALIGN_PARAGRAPH.CENTER
                if i == 0 and str(nilai).replace(".", "").isdigit()
                else WD_ALIGN_PARAGRAPH.LEFT
            )
            isi_sel(sel, nilai, False, rata, ukuran)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    return tabel_


def gambar(doc, path, nomor: str, judul: str, lebar_maks: float = LEBAR_TEKS):
    from PIL import Image

    with Image.open(path) as img:
        rasio = img.width / img.height

    if rasio > 1.6:
        lebar = lebar_maks
    elif rasio > 1.2:
        lebar = lebar_maks * 0.92
    elif rasio > 0.95:
        lebar = lebar_maks * 0.80
    else:
        lebar = lebar_maks * 0.68

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(path), width=Cm(lebar))
    keterangan(doc, f"Gambar {nomor} {judul}")


# ------------------------------------------------------------------------ field


def _field(paragraf_, instruksi: str, placeholder: str = "1"):
    run = paragraf_.add_run()
    awal = OxmlElement("w:fldChar")
    awal.set(qn("w:fldCharType"), "begin")

    kode = OxmlElement("w:instrText")
    kode.set(qn("xml:space"), "preserve")
    kode.text = instruksi

    pisah = OxmlElement("w:fldChar")
    pisah.set(qn("w:fldCharType"), "separate")

    teks = OxmlElement("w:t")
    teks.text = placeholder

    akhir = OxmlElement("w:fldChar")
    akhir.set(qn("w:fldCharType"), "end")

    for bagian in (awal, kode, pisah, teks, akhir):
        run._r.append(bagian)


def nomor_halaman(doc):
    footer = doc.sections[0].footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    _field(p, " PAGE ", "1")
    for run in p.runs:
        run.font.name = FONT
        run.font.size = Pt(11)


def daftar_isi(doc):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    _field(p, r' TOC \o "1-3" \h \z \u ', "Daftar isi akan diperbarui oleh Microsoft Word.")


def halaman_putus(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
