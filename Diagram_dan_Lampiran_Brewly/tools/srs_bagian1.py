"""Cover, daftar isi, BAB I, dan BAB II dokumen SRS Brewly."""

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

from docx_helpers import daftar, judul_bab, paragraf, subbab, tabel


def cover(doc):
    for _ in range(3):
        paragraf(doc, "", spasi=1.0)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run("UJI LEVEL KOMPETENSI KEAHLIAN RPL")
    run.bold = True
    run.font.size = Pt(16)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(
        "( Perancangan dan Pembuatan Sistem Aplikasi\n"
        "Brewly – Coffee Shop Application )"
    )
    run.bold = True
    run.font.size = Pt(14)

    for _ in range(2):
        paragraf(doc, "", spasi=1.0)

    for teks in (
        "Disusun Untuk Memenuhi Syarat Uji Level",
        "Kompetensi Keahlian Rekayasa Perangkat Lunak (RPL)",
    ):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(teks)
        run.font.size = Pt(12)

    for _ in range(2):
        paragraf(doc, "", spasi=1.0)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.5
    p.add_run("Disusun Oleh :").bold = True

    for baris in (
        ("Nama", "Sultan Azzam Fawwaz"),
        ("Kelas", "XI RPL-2"),
        ("Mata Pelajaran", "MAPIL"),
    ):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.5
        p.add_run(f"{baris[0]}\t: {baris[1]}")

    for _ in range(3):
        paragraf(doc, "", spasi=1.0)

    for teks, tebal in (
        ("Sekolah Menengah Kejuruan (SMK) Taruna Bhakti", True),
        ("TAHUN PELAJARAN 2026/2027", True),
    ):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.5
        run = p.add_run(teks)
        run.bold = tebal
        run.font.size = Pt(13)


def bab_satu(doc):
    judul_bab(doc, "BAB I\nPENDAHULUAN")

    subbab(doc, "1.1 Latar Belakang")
    paragraf(
        doc,
        "Kedai kopi merupakan usaha yang kegiatan utamanya menjual minuman dan makanan "
        "pendamping. Pada praktiknya, pengelolaan kedai kopi tidak hanya berhenti pada "
        "proses menjual produk kepada pelanggan, tetapi juga mencakup pencatatan menu, "
        "penentuan harga, pemantauan stok bahan, serta pencatatan transaksi harian. "
        "Apabila seluruh kegiatan tersebut dilakukan secara manual, data produk dan "
        "transaksi mudah tercecer, stok sulit dipantau, dan laporan penjualan baru dapat "
        "disusun setelah dilakukan perhitungan ulang.",
    )
    paragraf(
        doc,
        "Perkembangan teknologi informasi memungkinkan proses pengelolaan tersebut "
        "dilakukan secara digital. Pemanfaatan aplikasi tidak hanya membantu pemilik usaha "
        "dalam mengelola data, tetapi juga memberikan pengalaman yang lebih praktis bagi "
        "pelanggan ketika melihat menu dan melakukan pemesanan. Salah satu bentuk "
        "pemanfaatannya adalah aplikasi coffee shop yang menghubungkan halaman pemesanan "
        "untuk pelanggan, halaman kasir untuk petugas, dan halaman pengelolaan untuk admin "
        "dalam satu sistem yang sama.",
    )
    paragraf(
        doc,
        "Berdasarkan kebutuhan tersebut, dikembangkan Aplikasi Brewly – Coffee Shop "
        "Application, yaitu aplikasi yang digunakan untuk mengelola data kategori dan "
        "produk, memantau stok, mencatat transaksi pemesanan, serta menampilkan laporan "
        "penjualan. Sistem ini membedakan tiga jenis pengguna, yaitu admin yang mengelola "
        "data master dan laporan, kasir yang melayani transaksi di kedai, serta user atau "
        "pelanggan yang memesan produk melalui aplikasi. Pembagian hak akses tersebut "
        "diperlukan agar setiap pengguna hanya dapat mengakses data dan tindakan yang "
        "menjadi tanggung jawabnya.",
    )
    paragraf(
        doc,
        "Aplikasi Brewly dikembangkan menggunakan Flutter sebagai aplikasi client, "
        "Node.js dan Express.js sebagai backend yang menyediakan REST API, serta MySQL "
        "sebagai basis data. Komunikasi antara aplikasi Flutter dan basis data tidak "
        "dilakukan secara langsung, tetapi melalui REST API dengan pertukaran data "
        "berformat JSON. Autentikasi pengguna menggunakan JSON Web Token (JWT), sedangkan "
        "kata sandi disimpan dalam bentuk hash menggunakan bcrypt. Gambar produk disimpan "
        "pada layanan Cloudinary, sehingga berkas gambar tidak dibebankan pada server "
        "aplikasi.",
    )
    paragraf(
        doc,
        "Pengembangan Aplikasi Brewly menjadi salah satu penerapan kompetensi Rekayasa "
        "Perangkat Lunak, khususnya dalam analisis kebutuhan, perancangan basis data, "
        "perancangan REST API, pembangunan antarmuka aplikasi, pengujian, serta penggunaan "
        "version control. Oleh karena itu, diperlukan dokumen Software Requirements "
        "Specification (SRS) sebagai acuan yang menjelaskan kebutuhan, ruang lingkup, "
        "metode pengembangan, rancangan sistem, dan batasan Aplikasi Brewly secara "
        "terstruktur.",
    )

    subbab(doc, "1.2 Rumusan Masalah")
    paragraf(
        doc,
        "Berdasarkan latar belakang yang telah dijelaskan, rumusan masalah dalam "
        "pengembangan Aplikasi Brewly adalah sebagai berikut:",
    )
    daftar(doc, [
        "Bagaimana merancang sistem yang dapat digunakan untuk mengelola data kategori, "
        "produk, dan stok pada kedai kopi secara terstruktur?",
        "Bagaimana menyediakan pembedaan hak akses antara admin, kasir, dan pelanggan "
        "sehingga setiap pengguna hanya dapat mengakses fitur sesuai perannya?",
        "Bagaimana merancang alur pemesanan mulai dari pemilihan produk, keranjang, "
        "checkout, hingga transaksi tersimpan pada basis data?",
        "Bagaimana memastikan harga, subtotal, dan total transaksi dihitung oleh backend "
        "sehingga data yang dikirim aplikasi tidak dapat dimanipulasi?",
        "Bagaimana menjaga konsistensi stok ketika terjadi transaksi dan pembatalan "
        "transaksi?",
        "Bagaimana menghubungkan aplikasi Flutter dengan basis data MySQL melalui REST API "
        "yang dibangun menggunakan Node.js dan Express.js?",
        "Bagaimana menyusun laporan penjualan berdasarkan transaksi yang telah dibayar "
        "pada periode tertentu?",
    ])

    subbab(doc, "1.3 Tujuan Penulisan Dokumen")
    paragraf(
        doc,
        "Dokumen Software Requirements Specification (SRS) ini disusun dengan tujuan "
        "sebagai berikut:",
    )
    daftar(doc, [
        "Mendokumentasikan kebutuhan sistem Aplikasi Brewly secara terstruktur dan jelas.",
        "Menjelaskan ruang lingkup, fitur, serta batasan yang dimiliki Aplikasi Brewly.",
        "Mendefinisikan kebutuhan fungsional dan non-fungsional yang menjadi acuan "
        "pengembangan sistem.",
        "Menjelaskan metode pengembangan yang digunakan beserta jadwal pengembangan sistem.",
        "Menjelaskan rancangan sistem melalui Activity Diagram, Use Case Diagram, Class "
        "Diagram, Sequence Diagram, Entity Relationship Diagram, Component Diagram, "
        "Deployment Diagram, dan State Machine Diagram.",
        "Menjelaskan struktur basis data, aturan bisnis, serta skenario pengujian yang "
        "digunakan pada Aplikasi Brewly.",
        "Menjadi acuan dalam proses pengujian sehingga penilaian kesesuaian sistem dengan "
        "kebutuhan dapat dilakukan secara objektif.",
    ])

    subbab(doc, "1.4 Manfaat")
    paragraf(
        doc,
        "Penyusunan dokumen SRS dan pengembangan Aplikasi Brewly diharapkan memberikan "
        "manfaat sebagai berikut:",
    )
    daftar(doc, [
        "**Bagi Pengembang.** Menjadi acuan dalam perancangan dan pengembangan Aplikasi "
        "Brewly agar sistem yang dibuat sesuai dengan kebutuhan yang telah ditentukan, "
        "termasuk pembagian hak akses dan aturan perhitungan transaksi.",
        "**Bagi Pengguna.** Membantu admin dalam mengelola produk, kategori, stok, akun "
        "kasir, dan laporan; membantu kasir dalam mencatat transaksi; serta membantu "
        "pelanggan dalam melihat menu dan melakukan pemesanan.",
        "**Bagi Penguji.** Memudahkan penguji dalam memahami kebutuhan, rancangan, alur "
        "kerja, dan batasan Aplikasi Brewly sehingga proses pengujian dapat dilakukan "
        "secara terarah.",
        "**Bagi Pembelajaran.** Menjadi sarana penerapan kompetensi Rekayasa Perangkat "
        "Lunak, khususnya dalam penyusunan SRS, perancangan sistem, perancangan basis "
        "data, penggunaan REST API, autentikasi JWT, pengujian, dan version control "
        "menggunakan GitHub.",
    ])


def bab_dua(doc):
    judul_bab(doc, "BAB II\nMETODE PENGEMBANGAN")

    subbab(doc, "2.1 Metode Pengembangan")
    paragraf(
        doc,
        "Metode pengembangan yang digunakan dalam pembangunan Aplikasi Brewly adalah "
        "metode Agile. Agile merupakan metode pengembangan perangkat lunak yang dilakukan "
        "secara bertahap dan berulang dengan membagi pekerjaan menjadi beberapa bagian "
        "atau fitur. Setiap bagian dikembangkan, diuji, dan diperbaiki sebelum "
        "pengembangan dilanjutkan ke fitur berikutnya.",
    )
    paragraf(
        doc,
        "Metode Agile dipilih karena kebutuhan Aplikasi Brewly berkembang selama proses "
        "pengerjaan. Pada awal pengembangan, sistem hanya mengenal dua peran pengguna, "
        "yaitu admin dan kasir. Selanjutnya kebutuhan berubah menjadi tiga peran dengan "
        "penambahan peran user atau pelanggan, disertai penyesuaian hak akses pada "
        "backend, penambahan dashboard per peran, laporan penjualan, serta pengelolaan "
        "akun kasir. Perubahan tersebut menuntut proses pengembangan yang fleksibel dan "
        "dapat diuji ulang pada setiap tahap, bukan pendekatan yang seluruh kebutuhannya "
        "dibekukan sejak awal.",
    )
    paragraf(
        doc,
        "Tahapan pengembangan Aplikasi Brewly dengan metode Agile adalah sebagai berikut:",
    )
    daftar(doc, [
        "**Perencanaan.** Menentukan kebutuhan, fitur utama, teknologi, dan ruang lingkup "
        "Aplikasi Brewly, termasuk penentuan tiga peran pengguna.",
        "**Analisis dan Perancangan.** Merancang basis data, struktur REST API, alur "
        "sistem, serta antarmuka aplikasi Flutter.",
        "**Pengembangan Fitur.** Mengimplementasikan fitur secara bertahap, dimulai dari "
        "autentikasi, pengelolaan kategori dan produk, transaksi, hingga dashboard dan "
        "laporan.",
        "**Pengujian.** Menguji setiap fitur menggunakan aplikasi Flutter, alat pengujian "
        "REST API, serta pengujian otomatis pada sisi aplikasi.",
        "**Evaluasi dan Perbaikan.** Mengevaluasi hasil pengujian dan memperbaiki "
        "kesalahan yang ditemukan, misalnya penyesuaian koneksi basis data pada hosting "
        "dan perbaikan hak akses.",
        "**Pengembangan Fitur Berikutnya.** Setelah satu fitur selesai dan diperbaiki, "
        "proses dilanjutkan ke fitur berikutnya hingga kebutuhan sistem terpenuhi.",
    ])
    paragraf(
        doc,
        "Penerapan metode Agile terlihat pada riwayat commit repository. Repository "
        "backend mencatat empat commit dan repository Flutter mencatat lima commit pada "
        "periode 28 November sampai 1 Desember 2026. Commit tersebut menunjukkan "
        "penambahan fitur, perbaikan koneksi API, penyesuaian koneksi basis data pada "
        "hosting, serta persiapan deployment yang dilakukan secara bertahap.",
    )

    subbab(doc, "2.2 Jadwal Pengembangan Sistem")
    paragraf(
        doc,
        "Pengembangan Aplikasi Brewly dilakukan secara bertahap menggunakan metode Agile. "
        "Setiap tahap dikerjakan berdasarkan prioritas kebutuhan sistem, kemudian "
        "dilanjutkan dengan pengujian dan perbaikan sebelum masuk ke fitur berikutnya. "
        "Rancangan jadwal pengembangan sistem adalah sebagai berikut:",
    )
    tabel(
        doc,
        ["No.", "Kegiatan", "Minggu 1", "Minggu 2", "Minggu 3", "Minggu 4"],
        [
            ["1", "Analisis kebutuhan sistem", "Selesai", "", "", ""],
            ["2", "Perancangan basis data dan struktur API", "Selesai", "", "", ""],
            ["3", "Pembuatan basis data MySQL", "", "Selesai", "", ""],
            ["4", "Pengembangan REST API dan autentikasi JWT", "", "Selesai", "", ""],
            ["5", "Pengembangan aplikasi Flutter", "", "", "Selesai", ""],
            ["6", "Integrasi Flutter dengan REST API", "", "", "Selesai", ""],
            ["7", "Pengujian dan perbaikan", "", "", "", "Selesai"],
            ["8", "Penyusunan dokumentasi SRS", "", "", "", "Selesai"],
        ],
        lebar=[1.2, 5.6, 2.2, 2.2, 2.2, 2.2],
        judul="Jadwal Pengembangan Sistem",
    )
    paragraf(
        doc,
        "Jadwal tersebut merupakan rancangan tahapan pengembangan, bukan catatan waktu "
        "pengerjaan per kegiatan. Urutan tahapan mengikuti ketergantungan antar bagian, "
        "yaitu basis data dan REST API diselesaikan lebih dahulu karena aplikasi Flutter "
        "membutuhkan endpoint yang siap dipanggil.",
    )
