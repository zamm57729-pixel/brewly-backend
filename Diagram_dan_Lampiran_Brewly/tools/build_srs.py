"""Membentuk dokumen SRS Brewly (.docx) dari modul isi dan diagram PNG.

Jalankan dari folder docs/srs/tools:
    python build_srs.py

Hasil: docs/srs/Brewly_SRS.docx

Setelah dibangun, buka berkas dengan Microsoft Word dan perbarui daftar isi
(klik kanan pada daftar isi, pilih Update Field, lalu Update entire table).
Field TOC tidak dapat dihitung oleh python-docx karena nomor halaman baru
diketahui saat dokumen ditata oleh Word.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))

from docx.shared import Pt  # noqa: E402

from docx_helpers import (  # noqa: E402
    daftar_isi,
    dokumen_baru,
    halaman_putus,
    nomor_halaman,
    paragraf,
)
from srs_bagian1 import bab_dua, bab_satu, cover  # noqa: E402
from srs_bagian2 import bab_tiga  # noqa: E402
from srs_bagian3 import bab_empat  # noqa: E402
from srs_bagian4 import bab_lima  # noqa: E402

KELUARAN = pathlib.Path(__file__).resolve().parents[1] / "Brewly_SRS.docx"


def main():
    doc = dokumen_baru()
    nomor_halaman(doc)

    cover(doc)
    halaman_putus(doc)

    dari = paragraf(doc, "Daftar Isi", rata="center")
    dari.runs[0].bold = True
    dari.runs[0].font.size = Pt(14)
    daftar_isi(doc)
    halaman_putus(doc)

    bab_satu(doc)
    bab_dua(doc)
    bab_tiga(doc)
    bab_empat(doc)
    bab_lima(doc)

    doc.core_properties.title = "SRS Brewly - Coffee Shop Application"
    doc.core_properties.subject = "Software Requirements Specification"
    doc.core_properties.author = "Sultan Azzam Fawwaz"
    doc.core_properties.comments = (
        "Dokumen SRS Aplikasi Brewly. Diagram dibuat dengan PlantUML, "
        "berkas sumber tersedia pada docs/srs/diagrams."
    )

    doc.save(KELUARAN)
    print(f"Dokumen dibuat: {KELUARAN}")
    print(f"Ukuran: {KELUARAN.stat().st_size / 1024:.0f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
