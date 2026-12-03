"""BAB V Penutup dan lampiran: pengujian, dokumentasi, repository."""

from pathlib import Path

from docx_helpers import daftar, gambar, judul_bab, paragraf, subbab, tabel

PNG = Path(__file__).resolve().parents[1] / "diagrams" / "png"
SS = Path(__file__).resolve().parents[1] / "lampiran" / "screenshots"


def bab_lima(doc):
    judul_bab(doc, "BAB V\nPENUTUP")

    subbab(doc, "5.1 Kesimpulan")
    paragraf(
        doc,
        "Berdasarkan proses perancangan dan pengembangan yang telah dilakukan, dapat "
        "disimpulkan bahwa Aplikasi Brewly merupakan sistem yang dapat digunakan untuk "
        "mengelola data kategori, produk, stok, akun kasir, serta transaksi pemesanan pada "
        "kedai kopi secara terstruktur. Sistem menyediakan tiga peran pengguna dengan hak "
        "akses yang berbeda, yaitu admin sebagai pengelola data dan laporan, kasir sebagai "
        "pelayan transaksi, serta user atau pelanggan sebagai pemesan produk melalui "
        "aplikasi.",
    )
    paragraf(
        doc,
        "Aplikasi dikembangkan menggunakan Flutter sebagai client, Node.js dan Express.js "
        "sebagai backend REST API, serta MySQL sebagai basis data. Aplikasi tidak "
        "mengakses basis data secara langsung, tetapi melalui REST API dengan pertukaran "
        "data berformat JSON. Autentikasi menggunakan JWT dengan pemeriksaan ulang peran "
        "dan status akun pada setiap permintaan, sedangkan kata sandi disimpan sebagai "
        "hash bcrypt. Gambar produk disimpan pada Cloudinary.",
    )
    paragraf(
        doc,
        "Basis data Brewly terdiri dari lima tabel, yaitu users, categories, products, "
        "orders, dan order_details, dengan empat relasi berkardinalitas satu banding "
        "banyak. Nilai transaksi disimpan pada tabel orders dan order_details sehingga "
        "nilai transaksi lama tetap dapat ditelusuri ketika harga produk berubah. Stok "
        "dikurangi di dalam transaksi basis data dengan penguncian baris dan dikembalikan "
        "apabila transaksi dibatalkan.",
    )
    paragraf(
        doc,
        "Rancangan sistem telah digambarkan menggunakan sebelas Activity Diagram, satu Use "
        "Case Diagram, satu Class Diagram, enam Sequence Diagram, satu Entity Relationship "
        "Diagram, satu Component Diagram, satu Deployment Diagram, dan satu State Machine "
        "Diagram. Seluruh diagram disusun berdasarkan source code dan struktur basis data "
        "yang digunakan pada proyek, serta disertai berkas sumber PlantUML agar dapat "
        "diperbaiki dan dibuat ulang.",
    )
    paragraf(
        doc,
        "Pengujian yang telah dilakukan menunjukkan bahwa aplikasi Flutter bebas dari "
        "temuan analisis statis, seluruh sepuluh pengujian otomatis lulus, dan empat puluh "
        "satu kasus pengujian REST API pada lingkungan lokal memberi respons sesuai "
        "harapan. Meskipun demikian, pengujian alur lengkap melalui antarmuka aplikasi "
        "belum didokumentasikan pada dokumen ini, dan deployment produksi belum melayani "
        "seluruh jalur API. Kedua hal tersebut dicatat sebagai bagian dari batasan dan "
        "rekomendasi, bukan dinyatakan sebagai kondisi yang telah selesai.",
    )
    paragraf(
        doc,
        "Dengan adanya dokumen Software Requirements Specification ini, kebutuhan, ruang "
        "lingkup, alur, arsitektur, struktur basis data, aturan bisnis, serta rancangan "
        "Aplikasi Brewly terdokumentasi secara terstruktur dan dapat menjadi acuan dalam "
        "proses pengembangan, pengujian, dan pengembangan lanjutan.",
    )

    subbab(doc, "5.2 Lampiran")
    paragraf(
        doc,
        "Lampiran berisi dokumentasi pendukung yang menunjukkan hasil perancangan, "
        "pengembangan, dan pengujian Aplikasi Brewly. Dokumentasi yang dilampirkan meliputi "
        "skenario dan hasil pengujian, dokumentasi antarmuka aplikasi, dokumentasi "
        "repository dan branching, serta tautan repository.",
    )

    # ------------------------------------------------------------- 5.2.1 pengujian
    subbab(doc, "5.2.1 Skenario dan Hasil Pengujian", level=3)
    paragraf(
        doc,
        "Pengujian Aplikasi Brewly dibedakan menjadi tiga kelompok, yaitu pengujian "
        "otomatis pada aplikasi Flutter, pengujian endpoint REST API, dan pengujian alur "
        "aplikasi melalui antarmuka. Status setiap skenario dibedakan menjadi tiga, yaitu "
        "teruji apabila telah dijalankan dan hasilnya dicatat, direncanakan apabila "
        "skenarionya telah disusun tetapi belum dijalankan pada dokumen ini, dan belum "
        "tersedia apabila fitur yang diuji belum diimplementasikan.",
    )

    paragraf(doc, "**A. Pengujian Otomatis Aplikasi Flutter**")
    paragraf(
        doc,
        "Pengujian otomatis dijalankan menggunakan perintah flutter test pada folder "
        "aplikasi. Seluruh sepuluh pengujian lulus tanpa kegagalan, dan pemeriksaan "
        "analisis statis menggunakan perintah flutter analyze menghasilkan pesan no issues "
        "found.",
    )
    tabel(
        doc,
        ["No.", "Pengujian", "Yang Diperiksa", "Hasil"],
        [
            ["1", "Halaman login tampil", "Judul Brewly, tombol masuk, dan dua kolom isian "
                                           "tampil.", "Lulus"],
            ["2", "Format rupiah", "Nilai 24000 diformat menjadi 24.000.", "Lulus"],
            ["3", "Label pembayaran dan status", "qris menjadi QRIS, pending menjadi "
                                                 "Menunggu.", "Lulus"],
            ["4", "URL gambar dari backend", "Nilai gambar_url dipakai apa adanya.",
             "Lulus"],
            ["5", "Penggabungan path gambar", "Path relatif digabung tanpa garis miring "
                                              "ganda.", "Lulus"],
            ["6", "Gambar kosong", "Nilai kosong atau spasi menghasilkan null.", "Lulus"],
            ["7", "Pembacaan gambar produk", "gambar_url diutamakan daripada gambar.",
             "Lulus"],
            ["8", "Nama berkas tanpa ekstensi", "Berkas kopi menjadi kopi.jpeg.", "Lulus"],
            ["9", "Tipe konten unggahan", "Tidak mengirim application/octet-stream.",
             "Lulus"],
            ["10", "Tipe konten dari pemilih gambar", "MimeType image/png dipertahankan.",
             "Lulus"],
        ],
        lebar=[1.1, 4.4, 8.0, 2.8],
        judul="Hasil Pengujian Otomatis Aplikasi Flutter",
        ukuran=10,
    )
    paragraf(
        doc,
        "Hasil perintah: flutter test melaporkan All tests passed dengan jumlah 10 "
        "pengujian, dan flutter analyze melaporkan No issues found. Pengujian dijalankan "
        "pada 3 Desember 2026.",
    )

    paragraf(doc, "**B. Pengujian Endpoint REST API**")
    paragraf(
        doc,
        "Pengujian endpoint dijalankan terhadap backend lokal pada alamat "
        "http://localhost:5000 dengan basis data brewly_db. Pengujian menggunakan skrip "
        "yang hanya memuat permintaan pembacaan, penolakan autentikasi, dan validasi input, "
        "sehingga tidak membuat, mengubah, atau menghapus data. Hasil lengkap setiap "
        "permintaan disertakan pada berkas lampiran hasil-uji-api.md.",
    )
    paragraf(
        doc,
        "Ringkasan hasil pengujian endpoint adalah sebagai berikut:",
    )
    tabel(
        doc,
        ["No.", "Kelompok Pengujian", "Jumlah Kasus", "Sesuai Harapan", "Keterangan"],
        [
            ["1", "Koneksi basis data dan pembacaan publik",
             "6", "6", "Kategori, produk, filter kategori, pencarian, dan validasi filter."],
            ["2", "Data tidak ditemukan", "2", "2",
             "Produk dan kategori dengan identitas tidak ada menjawab 404."],
            ["3", "Penolakan autentikasi", "7", "7",
             "Tanpa token menjawab 401 untuk order, dashboard, laporan, akun, produk, dan "
             "kategori; token palsu juga 401."],
            ["4", "Validasi login dan registrasi", "8", "8",
             "Isian kosong, email tidak terdaftar, kata sandi salah, peran admin, kata "
             "sandi pendek, format email salah, dan email ganda."],
            ["5", "Pembacaan dengan token admin", "5", "5",
             "Profil, daftar transaksi, filter status, dashboard admin, dan laporan."],
            ["6", "Pembatasan akses antar peran", "2", "2",
             "Dashboard kasir dan dashboard user menjawab 403 untuk admin."],
            ["7", "Validasi laporan penjualan", "2", "2",
             "Tanggal mulai melebihi tanggal akhir dan format tanggal salah menjawab 400."],
            ["8", "Validasi pengelolaan akun", "2", "2",
             "Filter peran kasir berhasil, filter peran tidak valid menjawab 400."],
            ["9", "Validasi input data", "5", "5",
             "Nama produk kosong, nama kategori kosong, items kosong, metode pembayaran "
             "salah, dan status transaksi salah menjawab 400."],
            ["10", "Transaksi tidak ditemukan", "2", "2",
             "Pembacaan dan perubahan status transaksi yang tidak ada menjawab 404."],
            ["11", "Total", "41", "41", "Seluruh kasus memberi status sesuai harapan."],
        ],
        lebar=[1.1, 5.0, 2.1, 2.6, 5.5],
        judul="Ringkasan Hasil Pengujian Endpoint REST API",
        ukuran=10,
    )
    paragraf(
        doc,
        "Pengujian pada tabel di atas belum mencakup alur yang mengubah data, yaitu "
        "penambahan, perubahan, dan penghapusan kategori maupun produk, pembuatan transaksi "
        "dengan stok sebenarnya, perubahan status transaksi, penyetujuan akun kasir, serta "
        "unggah gambar ke Cloudinary. Alur tersebut membutuhkan data uji yang disiapkan "
        "khusus agar data contoh tidak ikut berubah, sehingga dicatat sebagai skenario "
        "yang direncanakan pada tabel berikut.",
    )

    paragraf(doc, "**C. Skenario Pengujian Alur Aplikasi**")
    paragraf(
        doc,
        "Tabel berikut memuat skenario pengujian alur aplikasi beserta status pelaksanaannya. "
        "Skenario ditandai teruji apabila telah dijalankan dan hasilnya dicatat, "
        "direncanakan apabila belum dijalankan, dan belum tersedia apabila fitur yang diuji "
        "belum diimplementasikan.",
    )
    tabel(
        doc,
        ["Kode", "Skenario", "Langkah dan Data Uji", "Hasil yang Diharapkan", "Status"],
        [
            ["TC-01", "Login berhasil",
             "Masukkan email dan kata sandi akun admin, pilih peran Admin, tekan Masuk.",
             "Sistem menampilkan Dashboard Admin dan menyimpan token.", "Teruji"],
            ["TC-02", "Login gagal karena kata sandi salah",
             "Masukkan email benar dengan kata sandi salah.",
             "Sistem menampilkan pesan Email atau password salah dan tetap di halaman "
             "masuk.", "Teruji"],
            ["TC-03", "Login gagal karena peran tidak sesuai",
             "Masuk dengan akun admin tetapi memilih peran User.",
             "Sistem menampilkan pesan bahwa peran tidak sesuai dan menyebutkan peran yang "
             "terdaftar.", "Teruji"],
            ["TC-04", "Login kasir belum disetujui",
             "Daftar sebagai kasir, lalu login sebelum disetujui admin.",
             "Sistem menampilkan pesan bahwa akun kasir menunggu persetujuan admin.",
             "Direncanakan"],
            ["TC-05", "Registrasi user",
             "Isi nama, email baru, kata sandi minimal enam karakter, pilih User, tekan "
             "Daftar.",
             "Akun dibuat aktif, sistem menyimpan token, dan halaman beranda pelanggan "
             "terbuka.", "Direncanakan"],
            ["TC-06", "Registrasi kasir",
             "Isi data dengan memilih Kasir, tekan Daftar.",
             "Sistem menampilkan dialog menunggu persetujuan dan kembali ke halaman masuk "
             "tanpa token.", "Direncanakan"],
            ["TC-07", "Registrasi dengan email ganda",
             "Daftar menggunakan email yang sudah terdaftar.",
             "Sistem menampilkan pesan Email sudah terdaftar.", "Teruji"],
            ["TC-08", "Tambah kategori",
             "Isi nama kategori baru, tekan Simpan.",
             "Kategori muncul pada daftar dan tersimpan pada basis data.", "Direncanakan"],
            ["TC-09", "Tambah kategori dengan nama sama",
             "Isi nama kategori yang sudah ada.",
             "Sistem menampilkan pesan nama kategori sudah ada.", "Direncanakan"],
            ["TC-10", "Ubah kategori",
             "Pilih kategori, ubah nama atau deskripsi, tekan Simpan.",
             "Perubahan tersimpan dan daftar kategori diperbarui.", "Direncanakan"],
            ["TC-11", "Hapus kategori yang masih dipakai",
             "Pilih kategori yang memiliki produk, tekan Hapus, konfirmasi.",
             "Sistem menolak penghapusan dan menampilkan pesan kategori masih dipakai "
             "produk.", "Direncanakan"],
            ["TC-12", "Tambah produk dengan gambar",
             "Isi nama, kategori, harga, stok, pilih gambar di bawah 2 MB, tekan Simpan.",
             "Produk tersimpan, gambar terunggah ke Cloudinary, dan daftar produk "
             "diperbarui.", "Direncanakan"],
            ["TC-13", "Tambah produk dengan harga negatif",
             "Isi harga dengan tanda minus atau huruf.",
             "Sistem menolak penyimpanan dan menampilkan pesan validasi harga.",
             "Direncanakan"],
            ["TC-14", "Tambah produk dengan berkas bukan gambar",
             "Pilih berkas berformat selain JPG, PNG, atau WEBP.",
             "Sistem menolak unggahan dan menampilkan pesan format gambar.",
             "Direncanakan"],
            ["TC-15", "Ubah produk tanpa mengganti gambar",
             "Ubah harga atau stok tanpa memilih gambar baru.",
             "Perubahan tersimpan dan gambar lama tetap digunakan.", "Direncanakan"],
            ["TC-16", "Hapus produk tanpa riwayat transaksi",
             "Pilih produk yang belum pernah dipesan, tekan Hapus, konfirmasi.",
             "Produk terhapus dan gambar pada Cloudinary ikut dihapus.", "Direncanakan"],
            ["TC-17", "Hapus produk dengan riwayat transaksi",
             "Pilih produk yang sudah dipesan, tekan Hapus, konfirmasi.",
             "Sistem menolak penghapusan dan menyarankan penonaktifan produk.",
             "Direncanakan"],
            ["TC-18", "Nonaktifkan produk",
             "Ubah status ketersediaan produk menjadi nonaktif.",
             "Produk tidak dapat ditambahkan ke keranjang maupun transaksi.",
             "Direncanakan"],
            ["TC-19", "Pengurangan stok setelah checkout",
             "Catat stok produk, lakukan checkout sebanyak n unit.",
             "Stok berkurang tepat sebanyak n unit.", "Direncanakan"],
            ["TC-20", "Checkout melebihi stok",
             "Lakukan checkout dengan jumlah melebihi stok yang tersedia.",
             "Sistem menolak transaksi, menampilkan sisa stok, dan tidak menyimpan data.",
             "Direncanakan"],
            ["TC-21", "Keranjang",
             "Tambah produk yang sama dua kali, kurangi jumlah, lalu hapus item.",
             "Jumlah bertambah, berkurang, dan item terhapus; total sementara menyesuaikan.",
             "Direncanakan"],
            ["TC-22", "Checkout berhasil",
             "Isi nama pemesan, pilih QRIS, tekan Buat Pesanan.",
             "Pesanan tersimpan berstatus pending, keranjang dikosongkan, dan nomor pesanan "
             "ditampilkan.", "Direncanakan"],
            ["TC-23", "Transaksi kasir dan pembayaran",
             "Pilih produk, atur jumlah, pilih cash, tekan Bayar Sekarang.",
             "Transaksi tersimpan, status berubah menjadi paid, dan struk tampil.",
             "Direncanakan"],
            ["TC-24", "Pembatalan transaksi",
             "Buka transaksi pending, tekan Batalkan, konfirmasi.",
             "Status berubah menjadi cancelled dan stok produk kembali.",
             "Direncanakan"],
            ["TC-25", "Perubahan status transaksi final",
             "Coba ubah transaksi yang sudah paid.",
             "Sistem menolak dengan pesan transaksi sudah final.", "Direncanakan"],
            ["TC-26", "Riwayat pesanan pelanggan",
             "Masuk sebagai pelanggan, buka tab Riwayat.",
             "Hanya pesanan milik pelanggan tersebut yang tampil.", "Direncanakan"],
            ["TC-27", "Akses pesanan pelanggan lain",
             "Buka detail pesanan milik pelanggan lain melalui alamat data.",
             "Sistem menolak dengan status 403 dan pesan akses ditolak.", "Direncanakan"],
            ["TC-28", "Validasi hak akses kasir",
             "Masuk sebagai kasir, coba buka pengelolaan produk dan laporan.",
             "Menu tidak ditampilkan pada aplikasi dan permintaan langsung dijawab 403.",
             "Teruji"],
            ["TC-29", "Validasi hak akses tanpa token",
             "Panggil endpoint order, dashboard, laporan, dan pengelolaan akun tanpa token.",
             "Sistem menjawab 401 untuk seluruh endpoint tersebut.", "Teruji"],
            ["TC-30", "Ubah profil",
             "Ubah nama dan email pada dialog Edit Profil.",
             "Data tersimpan dan profil menampilkan nilai terbaru.", "Direncanakan"],
            ["TC-31", "Ganti kata sandi",
             "Isi kata sandi lama dengan benar dan kata sandi baru minimal enam karakter.",
             "Sistem menampilkan pesan berhasil dan pengguna diminta login ulang.",
             "Direncanakan"],
            ["TC-32", "Ganti kata sandi dengan kata sandi lama salah",
             "Isi kata sandi lama secara tidak benar.",
             "Sistem menolak dan menampilkan pesan kata sandi lama salah.",
             "Direncanakan"],
            ["TC-33", "Logout",
             "Tekan Logout pada halaman profil dan konfirmasi.",
             "Token dan data pengguna terhapus, keranjang dikosongkan, halaman masuk "
             "tampil.", "Direncanakan"],
            ["TC-34", "Dashboard per peran",
             "Buka dashboard admin, kasir, dan pelanggan secara bergantian.",
             "Setiap peran hanya dapat membuka dashboard miliknya.", "Teruji"],
            ["TC-35", "Laporan penjualan",
             "Pilih periode yang memuat transaksi lunas.",
             "Ringkasan, penjualan per hari, metode pembayaran, dan produk terlaris "
             "tampil.", "Direncanakan"],
            ["TC-36", "Persetujuan akun kasir",
             "Admin membuka Kelola Kasir, memilih kasir menunggu, tekan Setujui.",
             "Status akun berubah aktif dan kasir dapat login.", "Direncanakan"],
            ["TC-37", "Pencarian produk",
             "Ketik kata kunci pada kolom pencarian beranda.",
             "Daftar produk tersaring sesuai kata kunci setelah jeda pencarian.",
             "Direncanakan"],
            ["TC-38", "Alur lengkap melalui aplikasi",
             "Jalankan aplikasi web, lakukan login admin, kelola produk, login kasir, buat "
             "transaksi, lalu login pelanggan dan checkout.",
             "Seluruh alur berjalan tanpa kesalahan pada antarmuka aplikasi.",
             "Direncanakan"],
        ],
        lebar=[1.3, 3.1, 4.4, 4.9, 2.2],
        judul="Skenario Pengujian Alur Aplikasi",
        ukuran=9,
    )
    paragraf(
        doc,
        "Ringkasan status skenario: delapan skenario telah teruji melalui pengujian REST "
        "API dan pemeriksaan hak akses, tiga puluh skenario masih berstatus direncanakan "
        "dan perlu dijalankan dengan data uji khusus, sedangkan skenario pengujian alur "
        "lengkap melalui antarmuka aplikasi belum didokumentasikan pada dokumen ini. Hasil "
        "pengujian yang belum dijalankan tidak dinyatakan sebagai hasil yang telah lulus.",
    )

    # --------------------------------------------------------- 5.2.2 dokumentasi
    subbab(doc, "5.2.2 Dokumentasi Antarmuka Aplikasi", level=3)
    paragraf(
        doc,
        "Dokumentasi antarmuka disertakan untuk menunjukkan tampilan halaman utama "
        "Aplikasi Brewly. Tangkapan layar berikut diambil dari aplikasi yang dijalankan "
        "pada lingkungan pengembangan dengan backend lokal dan basis data brewly_db.",
    )

    berkas_gambar = sorted(
        list(SS.glob("*.png")) + list(SS.glob("*.jpg"))
    ) if SS.exists() else []

    if berkas_gambar:
        for i, berkas in enumerate(berkas_gambar, start=1):
            # "01-halaman-login" -> "Halaman Login"
            judul = berkas.stem.split("-", 1)[-1].replace("-", " ").replace("_", " ").title()
            gambar(doc, berkas, f"5.{i}", judul)
    else:
        paragraf(
            doc,
            "Tangkapan layar antarmuka belum dapat disertakan pada dokumen ini karena "
            "proses pengambilan gambar aplikasi tidak berhasil diselesaikan. Sebagai "
            "gantinya, daftar halaman beserta fungsinya telah dijelaskan pada subbab "
            "3.4.4, dan struktur tampilan dapat diverifikasi langsung dengan menjalankan "
            "aplikasi Flutter.",
        )

    # ------------------------------------------------------ 5.2.3 repository
    subbab(doc, "5.2.3 Dokumentasi Repository", level=3)
    paragraf(
        doc,
        "Source code Aplikasi Brewly disimpan pada dua repository GitHub yang terpisah. "
        "Tautan repository adalah sebagai berikut:",
    )
    daftar(doc, [
        "Repository aplikasi Flutter: https://github.com/zamm57729-pixel/brewly-frontend",
        "Repository backend: https://github.com/zamm57729-pixel/brewly-backend",
    ])
    paragraf(
        doc,
        "Struktur folder kedua repository telah dijelaskan pada subbab 4.2.1 dan 4.2.2, "
        "sedangkan kondisi branch dan rencana alur branching dijelaskan pada subbab 4.2.3. "
        "Berkas pendukung dokumentasi yang disertakan pada repository backend meliputi "
        "dokumentasi kontrak API dan hak akses per peran, panduan pengujian endpoint, "
        "berkas struktur basis data, berkas sumber diagram PlantUML, serta skrip pembuat "
        "diagram dan penguji endpoint.",
    )

    # ------------------------------------------------------------- 5.3 catatan
    subbab(doc, "5.3 Catatan dan Rekomendasi")
    paragraf(
        doc,
        "Selama penyusunan dokumen ini, ditemukan beberapa hal yang perlu diperhatikan "
        "atau diselesaikan. Catatan berikut disusun berdasarkan pemeriksaan source code, "
        "struktur basis data, dan pengujian yang telah dijalankan.",
    )
    tabel(
        doc,
        ["No.", "Temuan", "Dampak", "Rekomendasi"],
        [
            ["1", "Seluruh jalur /api pada alamat produksi Vercel menjawab 404, sedangkan "
                  "alamat akar menjawab 200.",
             "Aplikasi hasil build rilis belum dapat memakai backend produksi.",
             "Tambahkan konfigurasi fungsi serverless beserta aturan penulisan ulang "
             "alamat, lakukan deployment ulang, lalu uji setiap endpoint."],
            ["2", "Commit terakhir pada repository backend belum dipush, dan terdapat "
                  "perubahan berkas controller yang belum di-commit.",
             "Perubahan terbaru belum tercatat pada repository remote.",
             "Lakukan peninjauan perubahan, commit dengan pesan yang menjelaskan "
             "perubahan, lalu push ke branch main."],
            ["3", "Branch fitur belum dibuat pada kedua repository.",
             "Riwayat perubahan seluruh fitur tercatat langsung pada branch main.",
             "Terapkan alur branch fitur dan Pull Request sebagaimana dijelaskan pada "
             "subbab 4.2.3."],
            ["4", "Belum tersedia pengujian otomatis pada backend.",
             "Regresi pada endpoint hanya dapat diketahui melalui pengujian manual.",
             "Tambahkan pengujian endpoint, khususnya untuk alur transaksi dan "
             "pembatalan."],
            ["5", "Keranjang hanya disimpan pada memori aplikasi.",
             "Isi keranjang hilang ketika aplikasi ditutup atau dimuat ulang.",
             "Simpan keranjang pada penyimpanan lokal apabila diperlukan."],
            ["6", "Kata sandi akun admin contoh masih bernilai bawaan pada seeder.",
             "Akun admin rentan digunakan pihak lain apabila kredensial bawaan tidak "
             "diganti.",
             "Ganti kata sandi akun admin setelah instalasi dan simpan kredensial di luar "
             "source code."],
            ["7", "Alur lengkap melalui antarmuka aplikasi belum didokumentasikan.",
             "Kesesuaian perilaku antarmuka dengan kebutuhan belum seluruhnya terbukti "
             "pada dokumen.",
             "Jalankan skenario TC-01 sampai TC-38 dengan data uji khusus, catat hasilnya, "
             "dan lampirkan tangkapan layar."],
        ],
        lebar=[1.1, 4.8, 4.6, 5.8],
        judul="Catatan Temuan dan Rekomendasi",
        ukuran=9.5,
    )
    paragraf(
        doc,
        "Temuan pada tabel tersebut tidak mengubah kesimpulan bahwa fungsi utama Aplikasi "
        "Brewly telah tersedia pada source code dan berjalan pada lingkungan pengembangan. "
        "Temuan tersebut menjadi dasar perbaikan sebelum aplikasi digunakan secara "
        "operasional dan sebelum seluruh skenario pengujian dinyatakan lulus.",
    )
