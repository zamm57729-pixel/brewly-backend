"""BAB III Analisis Kebutuhan Sistem."""

from docx_helpers import daftar, judul_bab, paragraf, subbab, tabel


def bab_tiga(doc):
    judul_bab(doc, "BAB III\nANALISIS KEBUTUHAN SISTEM")

    subbab(doc, "3.1 Nama Sistem")
    paragraf(
        doc,
        "Nama sistem yang dikembangkan adalah Brewly – Coffee Shop Application. Brewly "
        "merupakan aplikasi kedai kopi yang digunakan untuk mengelola data kategori dan "
        "produk, memantau stok, mencatat transaksi pemesanan, serta menampilkan laporan "
        "penjualan. Aplikasi ini membedakan tiga jenis pengguna, yaitu admin, kasir, dan "
        "user atau pelanggan, dengan hak akses yang berbeda pada setiap peran.",
    )
    paragraf(
        doc,
        "Aplikasi Brewly terdiri dari tiga komponen utama, yaitu aplikasi Flutter sebagai "
        "client, backend Node.js dan Express.js yang menyediakan REST API, serta basis "
        "data MySQL dengan nama basis data brewly_db. Aplikasi Flutter tidak mengakses "
        "basis data secara langsung. Seluruh permintaan data dikirim ke REST API, "
        "diproses oleh controller pada backend, kemudian hasilnya dikembalikan dalam "
        "format JSON untuk ditampilkan oleh aplikasi. Gambar produk disimpan pada layanan "
        "Cloudinary, sedangkan identitas pengguna diverifikasi menggunakan token JWT.",
    )
    paragraf(
        doc,
        "Source code project dikelola menggunakan Git dan disimpan pada dua repository "
        "GitHub yang terpisah, yaitu repository aplikasi Flutter dan repository backend. "
        "Pemisahan tersebut dilakukan karena kedua komponen memiliki teknologi, "
        "ketergantungan, dan proses rilis yang berbeda.",
    )

    subbab(doc, "3.2 Latar Belakang Sistem")
    paragraf(
        doc,
        "Pengelolaan kedai kopi membutuhkan pencatatan data yang rapi, mulai dari daftar "
        "menu, harga, stok, hingga transaksi harian. Apabila pencatatan dilakukan secara "
        "manual, data produk cenderung tidak seragam, stok tidak diketahui secara pasti "
        "setelah terjadi penjualan, dan laporan penjualan sulit disusun karena transaksi "
        "tersebar pada catatan yang berbeda.",
    )
    paragraf(
        doc,
        "Berdasarkan kebutuhan tersebut, dikembangkan Aplikasi Brewly yang menyatukan "
        "pengelolaan data master dan pencatatan transaksi dalam satu sistem. Admin "
        "mengelola kategori, produk, harga, stok, dan akun kasir, serta memantau laporan "
        "penjualan. Kasir mencatat transaksi yang terjadi di kedai, memilih metode "
        "pembayaran, dan mencetak struk. Pelanggan melihat menu, memasukkan produk ke "
        "keranjang, dan melakukan checkout melalui aplikasi.",
    )
    paragraf(
        doc,
        "Aplikasi Brewly menggunakan basis data MySQL sebagai tempat penyimpanan data dan "
        "REST API sebagai penghubung antara aplikasi Flutter dengan basis data. Harga, "
        "subtotal, dan total transaksi dihitung oleh backend berdasarkan data produk pada "
        "basis data, bukan berdasarkan nilai yang dikirim aplikasi. Stok dikurangi di "
        "dalam transaksi basis data dengan penguncian baris, sehingga dua transaksi yang "
        "berjalan bersamaan tidak dapat mengambil stok yang sama. Hak akses diperiksa "
        "kembali di backend pada setiap permintaan, bukan hanya dengan menyembunyikan "
        "tombol pada aplikasi.",
    )
    paragraf(
        doc,
        "Dengan adanya sistem ini, data produk dan transaksi tersimpan pada satu sumber "
        "data, stok dapat dipantau, dan laporan penjualan dapat disusun berdasarkan "
        "periode tertentu. Aplikasi ini juga menjadi penerapan kompetensi Rekayasa "
        "Perangkat Lunak dalam perancangan basis data, perancangan REST API, autentikasi, "
        "pengujian, dan penggunaan version control.",
    )

    subbab(doc, "3.3 Ruang Lingkup")
    paragraf(
        doc,
        "Ruang lingkup Aplikasi Brewly mencakup pengelolaan data master kedai kopi, "
        "pencatatan transaksi pemesanan, serta penyajian informasi penjualan. Sistem "
        "dikembangkan dengan aplikasi Flutter sebagai client yang terhubung ke backend "
        "melalui REST API.",
    )
    paragraf(doc, "Ruang lingkup sistem meliputi:")
    daftar(doc, [
        "Autentikasi pengguna berupa registrasi, login dengan pemilihan peran, dan logout, "
        "serta pembatasan akses berdasarkan peran admin, kasir, dan user.",
        "Pengelolaan akun oleh admin, meliputi pembuatan akun kasir, penyetujuan akun "
        "kasir yang mendaftar sendiri, serta pengaktifan dan penonaktifan akun.",
        "Pengelolaan kategori produk berupa penambahan, perubahan, penghapusan, dan "
        "penampilan daftar kategori.",
        "Pengelolaan produk berupa penambahan, perubahan, penghapusan, pengaturan harga, "
        "pengaturan stok, penandaan produk tersedia atau nonaktif, serta unggah gambar "
        "produk.",
        "Pemesanan oleh pelanggan berupa penelusuran menu, pencarian produk, penyaringan "
        "berdasarkan kategori, keranjang, checkout, dan pemilihan metode pembayaran.",
        "Transaksi kasir berupa pemilihan produk, pengaturan jumlah, perhitungan total, "
        "penyimpanan transaksi, pemrosesan pembayaran, pembatalan transaksi, dan struk.",
        "Riwayat dan detail transaksi dengan pembatasan data sesuai peran pengguna.",
        "Dashboard untuk masing-masing peran serta laporan penjualan untuk admin.",
        "Penyimpanan data pada basis data MySQL dan penyimpanan gambar produk pada "
        "Cloudinary.",
        "Pertukaran data antara aplikasi Flutter dan backend melalui REST API dengan "
        "format JSON.",
    ])
    paragraf(
        doc,
        "Ruang lingkup tersebut memberikan manfaat berupa tersedianya satu sumber data "
        "produk dan transaksi, kemudahan pemantauan stok, percepatan penyusunan laporan, "
        "serta pembatasan akses data sesuai tanggung jawab setiap peran.",
    )
    paragraf(
        doc,
        "Aplikasi Brewly tidak mencakup pembayaran daring melalui payment gateway, "
        "pemesanan meja, program loyalitas pelanggan, pengelolaan bahan baku, pencatatan "
        "perpindahan stok, verifikasi email, serta pemulihan kata sandi melalui email. "
        "Batasan tersebut dijelaskan lebih lanjut pada subbab 3.6.",
    )

    subbab(doc, "3.4 Kebutuhan Fungsional")
    paragraf(
        doc,
        "Kebutuhan fungsional merupakan kebutuhan yang menjelaskan fungsi atau layanan "
        "yang harus tersedia pada Aplikasi Brewly agar sistem dapat berjalan sesuai "
        "tujuan. Kebutuhan fungsional disusun berdasarkan fitur yang telah tersedia pada "
        "source code aplikasi Flutter dan backend, kemudian diberi kode FR-01 sampai "
        "FR-50 agar dapat dirujuk pada bagian aturan bisnis dan skenario pengujian.",
    )

    subbab(doc, "3.4.1 Fitur Sistem", level=3)
    paragraf(
        doc,
        "Fitur yang terdapat pada Aplikasi Brewly beserta ringkasan fungsinya adalah "
        "sebagai berikut:",
    )
    tabel(
        doc,
        ["No.", "Fitur", "Keterangan"],
        [
            ["1", "Autentikasi dan Otorisasi",
             "Registrasi, login dengan pemilihan peran, logout, serta pemeriksaan token "
             "JWT dan peran pada setiap endpoint terproteksi."],
            ["2", "Pengelolaan Akun",
             "Admin mengelola akun kasir, termasuk menyetujui akun kasir yang mendaftar "
             "sendiri dan menonaktifkan akun."],
            ["3", "Pengelolaan Kategori",
             "Menampilkan, menambah, mengubah, dan menghapus kategori produk."],
            ["4", "Pengelolaan Produk",
             "Menampilkan, menambah, mengubah, dan menghapus produk, termasuk unggah "
             "gambar produk."],
            ["5", "Pengelolaan Stok",
             "Pengaturan stok oleh admin, pengurangan stok otomatis saat transaksi, "
             "pengembalian stok saat transaksi dibatalkan, dan penanda stok menipis."],
            ["6", "Pemesanan Pelanggan",
             "Menelusuri menu, mencari produk, menyaring kategori, dan melihat detail "
             "produk."],
            ["7", "Keranjang",
             "Menambah produk, mengubah jumlah, menghapus item, dan menghitung total "
             "sementara pada aplikasi."],
            ["8", "Checkout",
             "Membuat pesanan dari keranjang dengan metode pembayaran dan catatan."],
            ["9", "Transaksi Kasir",
             "Membuat transaksi di kedai, memproses pembayaran, membatalkan transaksi, "
             "dan menampilkan struk."],
            ["10", "Riwayat Pesanan",
             "Menampilkan riwayat dan detail transaksi sesuai hak akses pengguna."],
            ["11", "Dashboard",
             "Menampilkan ringkasan statistik sesuai peran admin, kasir, atau pelanggan."],
            ["12", "Laporan Penjualan",
             "Menampilkan ringkasan penjualan, penjualan per hari, per metode pembayaran, "
             "dan produk terlaris pada periode tertentu."],
            ["13", "Validasi Data",
             "Memeriksa kelengkapan, format, dan batas nilai data sebelum disimpan atau "
             "diproses."],
            ["14", "REST API",
             "Menyediakan endpoint untuk pengambilan dan pengelolaan data dengan metode "
             "HTTP dan status code yang sesuai."],
            ["15", "Response JSON",
             "Mengembalikan hasil proses dalam format JSON kepada aplikasi Flutter."],
        ],
        lebar=[1.2, 4.7, 10.0],
        judul="Daftar Fitur Sistem",
    )

    paragraf(
        doc,
        "Rincian kebutuhan fungsional Aplikasi Brewly beserta pelaku dan kode kebutuhan "
        "adalah sebagai berikut:",
    )
    tabel(
        doc,
        ["Kode", "Kebutuhan Fungsional", "Pelaku"],
        [
            ["FR-01", "Sistem menyediakan registrasi akun dengan pilihan peran user atau "
                      "kasir. Akun user langsung aktif dan memperoleh token, sedangkan akun "
                      "kasir dibuat tidak aktif dan menunggu persetujuan admin.", "Publik"],
            ["FR-02", "Sistem menolak registrasi dengan peran admin dan menolak registrasi "
                      "dengan email yang sudah terdaftar.", "Publik"],
            ["FR-03", "Sistem menyediakan login dengan email, kata sandi, dan peran yang "
                      "dipilih, serta membandingkan peran pilihan dengan peran pada basis "
                      "data.", "Semua"],
            ["FR-04", "Sistem menolak login apabila email atau kata sandi salah, peran tidak "
                      "sesuai, atau akun belum diaktifkan.", "Semua"],
            ["FR-05", "Sistem menyediakan logout yang menghapus token dan data pengguna "
                      "dari penyimpanan lokal aplikasi.", "Semua"],
            ["FR-06", "Sistem memeriksa token JWT pada setiap endpoint terproteksi dan "
                      "membaca ulang data pengguna dari basis data.", "Semua"],
            ["FR-07", "Sistem menolak permintaan tanpa token atau dengan token tidak valid "
                      "menggunakan status 401.", "Semua"],
            ["FR-08", "Sistem menolak permintaan dengan peran yang tidak berhak atau akun "
                      "nonaktif menggunakan status 403.", "Semua"],
            ["FR-09", "Sistem menampilkan profil pengguna yang sedang login.", "Semua"],
            ["FR-10", "Sistem menyediakan perubahan nama dan email pada profil sendiri "
                      "dengan pemeriksaan email ganda.", "Semua"],
            ["FR-11", "Sistem menyediakan perubahan kata sandi dengan verifikasi kata sandi "
                      "lama dan panjang kata sandi baru minimal enam karakter.", "Semua"],
            ["FR-12", "Sistem menampilkan daftar akun kasir dengan penyaringan peran, "
                      "status aktif, dan kata kunci pencarian.", "Admin"],
            ["FR-13", "Sistem menyediakan pembuatan akun kasir yang langsung aktif.", "Admin"],
            ["FR-14", "Sistem menyediakan perubahan data akun kasir, termasuk penggantian "
                      "kata sandi secara opsional.", "Admin"],
            ["FR-15", "Sistem menyediakan penyetujuan akun kasir dan penonaktifan akun "
                      "kasir.", "Admin"],
            ["FR-16", "Sistem menolak perubahan data maupun status akun admin melalui "
                      "endpoint pengelolaan akun kasir.", "Admin"],
            ["FR-17", "Sistem menampilkan daftar kategori yang dapat diakses tanpa login.",
             "Publik"],
            ["FR-18", "Sistem menampilkan detail kategori berdasarkan identitas kategori.",
             "Publik"],
            ["FR-19", "Sistem menyediakan penambahan kategori dengan nama yang unik.",
             "Admin"],
            ["FR-20", "Sistem menyediakan perubahan kategori dengan pemeriksaan nama ganda.",
             "Admin"],
            ["FR-21", "Sistem menyediakan penghapusan kategori dan menolak penghapusan "
                      "apabila kategori masih digunakan produk.", "Admin"],
            ["FR-22", "Sistem menampilkan daftar produk beserta nama kategori, dengan "
                      "dukungan pencarian nama dan penyaringan kategori.", "Publik"],
            ["FR-23", "Sistem menampilkan detail produk berdasarkan identitas produk.",
             "Publik"],
            ["FR-24", "Sistem menyediakan penambahan produk dengan kategori, nama, harga, "
                      "stok, deskripsi, status ketersediaan, dan gambar opsional.", "Admin"],
            ["FR-25", "Sistem menyediakan perubahan produk dan mempertahankan gambar lama "
                      "apabila tidak ada gambar baru yang diunggah.", "Admin"],
            ["FR-26", "Sistem menyediakan penghapusan produk dan menolak penghapusan apabila "
                      "produk sudah tercatat pada detail transaksi.", "Admin"],
            ["FR-27", "Sistem mengunggah gambar produk ke Cloudinary dan menghapus gambar "
                      "lama ketika gambar diganti atau produk dihapus.", "Admin"],
            ["FR-28", "Sistem memvalidasi harga dan stok berupa angka yang tidak negatif, "
                      "serta memastikan kategori produk benar-benar tersedia.", "Admin"],
            ["FR-29", "Sistem menyediakan penandaan produk tersedia atau nonaktif melalui "
                      "atribut ketersediaan.", "Admin"],
            ["FR-30", "Sistem mengurangi stok produk secara otomatis ketika transaksi "
                      "berhasil dibuat.", "Sistem"],
            ["FR-31", "Sistem mengunci baris produk selama transaksi berjalan sehingga stok "
                      "tidak dapat diambil oleh dua transaksi sekaligus.", "Sistem"],
            ["FR-32", "Sistem mengembalikan stok seluruh produk pada transaksi yang "
                      "dibatalkan.", "Sistem"],
            ["FR-33", "Sistem menampilkan daftar produk dengan stok menipis pada dashboard "
                      "admin.", "Admin"],
            ["FR-34", "Sistem menampilkan keranjang berisi produk yang dipilih beserta "
                      "jumlah dan subtotal.", "User"],
            ["FR-35", "Sistem menyediakan perubahan jumlah dan penghapusan item keranjang "
                      "dengan batas maksimal sesuai stok produk.", "User"],
            ["FR-36", "Sistem menyediakan checkout yang mengirim daftar produk dan jumlah "
                      "ke backend untuk dibuat sebagai pesanan.", "User"],
            ["FR-37", "Sistem menyediakan pemilihan metode pembayaran cash, QRIS, atau "
                      "transfer pada saat checkout dan transaksi kasir.", "User, Kasir"],
            ["FR-38", "Sistem menghitung harga satuan, subtotal, dan total transaksi "
                      "berdasarkan data produk pada basis data.", "Sistem"],
            ["FR-39", "Sistem menyimpan transaksi beserta rincian produk dalam satu "
                      "transaksi basis data dan membatalkan seluruh perubahan apabila "
                      "terdapat kegagalan.", "Sistem"],
            ["FR-40", "Sistem menampilkan riwayat transaksi sesuai hak akses, yaitu seluruh "
                      "transaksi untuk admin dan transaksi milik sendiri untuk kasir dan "
                      "user.", "Semua"],
            ["FR-41", "Sistem menampilkan detail transaksi beserta rincian produk dan "
                      "menolak akses terhadap transaksi milik pengguna lain.", "Semua"],
            ["FR-42", "Sistem menyediakan pembuatan transaksi langsung oleh kasir dengan "
                      "pemilihan produk, jumlah, nama pelanggan, dan catatan.", "Kasir"],
            ["FR-43", "Sistem menyediakan pemrosesan pembayaran yang mengubah status "
                      "transaksi dari pending menjadi paid.", "Admin, Kasir"],
            ["FR-44", "Sistem menyediakan pembatalan transaksi yang mengubah status menjadi "
                      "cancelled dan mengembalikan stok.", "Admin, Kasir"],
            ["FR-45", "Sistem menolak perubahan status transaksi yang sudah berstatus paid "
                      "atau cancelled.", "Sistem"],
            ["FR-46", "Sistem membatasi kasir agar hanya dapat memproses transaksi yang "
                      "dilayaninya sendiri.", "Kasir"],
            ["FR-47", "Sistem menampilkan struk pembayaran berisi nomor transaksi, rincian "
                      "produk, total, metode pembayaran, dan status.", "Semua"],
            ["FR-48", "Sistem menyediakan dashboard admin berisi statistik produk, stok, "
                      "pengguna, transaksi, pendapatan, stok menipis, dan transaksi "
                      "terbaru.", "Admin"],
            ["FR-49", "Sistem menyediakan dashboard kasir berisi statistik transaksi yang "
                      "dilayani kasir tersebut.", "Kasir"],
            ["FR-50", "Sistem menyediakan dashboard pelanggan berisi statistik pesanan "
                      "milik pelanggan tersebut.", "User"],
            ["FR-51", "Sistem menyediakan laporan penjualan per periode berisi ringkasan, "
                      "penjualan per hari, per metode pembayaran, dan produk terlaris.",
             "Admin"],
        ],
        lebar=[1.8, 11.4, 2.7],
        judul="Kebutuhan Fungsional Aplikasi Brewly",
        ukuran=10,
    )
    paragraf(
        doc,
        "Kode kebutuhan fungsional pada tabel di atas digunakan secara konsisten pada "
        "subbab aturan bisnis (3.4.7) dan skenario pengujian (5.2.1).",
    )

    subbab(doc, "3.4.2 Karakteristik Pengguna", level=3)
    paragraf(
        doc,
        "Aplikasi Brewly digunakan oleh tiga jenis pengguna dengan kebutuhan dan tingkat "
        "kemampuan yang berbeda. Karakteristik masing-masing pengguna adalah sebagai "
        "berikut:",
    )
    tabel(
        doc,
        ["No.", "Pengguna", "Karakteristik", "Hak Akses Utama"],
        [
            ["1", "Admin",
             "Pemilik atau pengelola kedai. Memahami data menu, harga, dan stok. "
             "Bertanggung jawab atas kebenaran data master serta akun kasir.",
             "Seluruh data dan fitur pengelolaan, termasuk laporan penjualan."],
            ["2", "Kasir",
             "Petugas yang melayani pelanggan di kedai. Bekerja dengan cepat pada jam "
             "sibuk dan membutuhkan alur transaksi yang singkat.",
             "Produk, transaksi yang dilayani, riwayat transaksi sendiri, profil."],
            ["3", "User / Pelanggan",
             "Pelanggan yang memesan melalui aplikasi. Mengenal penggunaan aplikasi "
             "mobile pada umumnya dan tidak perlu memahami istilah teknis.",
             "Menu, detail produk, keranjang, checkout, riwayat pesanan sendiri, profil."],
        ],
        lebar=[1.3, 3.0, 6.4, 5.2],
        judul="Karakteristik Pengguna",
    )

    subbab(doc, "3.4.3 Kamus Data", level=3)
    paragraf(
        doc,
        "Kamus data digunakan untuk menjelaskan struktur data yang digunakan dalam "
        "Aplikasi Brewly. Data disimpan pada basis data MySQL bernama brewly_db yang "
        "terdiri dari lima tabel, yaitu users, categories, products, orders, dan "
        "order_details. Seluruh tabel menggunakan mesin InnoDB agar mendukung transaksi "
        "dan kunci asing.",
    )

    paragraf(doc, "**A. Tabel users**")
    paragraf(
        doc,
        "Tabel users menyimpan data akun pengguna, meliputi admin, kasir, dan pelanggan. "
        "Kata sandi tidak disimpan dalam bentuk asli, melainkan dalam bentuk hash.",
    )
    tabel(
        doc,
        ["No.", "Nama Field", "Tipe Data", "Kunci", "Keterangan"],
        [
            ["1", "id_user", "INT AUTO_INCREMENT", "Primary Key", "Identitas akun."],
            ["2", "nama", "VARCHAR(100)", "-", "Nama lengkap pengguna, wajib diisi."],
            ["3", "email", "VARCHAR(100)", "UNIQUE", "Email untuk login, wajib dan unik."],
            ["4", "password_hash", "VARCHAR(255)", "-",
             "Hash kata sandi menggunakan bcrypt."],
            ["5", "role", "ENUM('admin','kasir','user')", "-",
             "Peran pengguna, menentukan hak akses."],
            ["6", "is_active", "BOOLEAN", "-",
             "Status akun; 1 aktif, 0 menunggu persetujuan atau nonaktif."],
            ["7", "created_at", "TIMESTAMP", "-", "Waktu akun dibuat."],
            ["8", "updated_at", "TIMESTAMP", "-", "Waktu data akun terakhir diubah."],
        ],
        lebar=[1.2, 3.5, 5.4, 2.6, 5.2],
        judul="Struktur Tabel users",
    )

    paragraf(doc, "**B. Tabel categories**")
    paragraf(
        doc,
        "Tabel categories menyimpan data kategori produk yang digunakan untuk "
        "mengelompokkan menu pada aplikasi.",
    )
    tabel(
        doc,
        ["No.", "Nama Field", "Tipe Data", "Kunci", "Keterangan"],
        [
            ["1", "id_category", "INT AUTO_INCREMENT", "Primary Key", "Identitas kategori."],
            ["2", "nama_kategori", "VARCHAR(100)", "UNIQUE",
             "Nama kategori, wajib dan unik."],
            ["3", "deskripsi", "TEXT", "-", "Penjelasan singkat kategori."],
            ["4", "created_at", "TIMESTAMP", "-", "Waktu kategori dibuat."],
            ["5", "updated_at", "TIMESTAMP", "-", "Waktu data kategori terakhir diubah."],
        ],
        lebar=[1.2, 3.5, 5.4, 2.6, 5.2],
        judul="Struktur Tabel categories",
    )

    paragraf(doc, "**C. Tabel products**")
    paragraf(
        doc,
        "Tabel products menyimpan data produk beserta harga, stok, gambar, dan status "
        "ketersediaan. Tabel ini berhubungan dengan tabel categories melalui kolom "
        "id_category.",
    )
    tabel(
        doc,
        ["No.", "Nama Field", "Tipe Data", "Kunci", "Keterangan"],
        [
            ["1", "id_product", "INT AUTO_INCREMENT", "Primary Key", "Identitas produk."],
            ["2", "id_category", "INT", "Foreign Key", "Mengacu pada categories.id_category."],
            ["3", "nama_produk", "VARCHAR(150)", "-", "Nama produk yang dijual."],
            ["4", "deskripsi", "TEXT", "-", "Penjelasan produk."],
            ["5", "harga", "DECIMAL(12,2)", "-",
             "Harga satuan, wajib dan tidak boleh negatif."],
            ["6", "stok", "INT", "-",
             "Jumlah stok tersedia, tidak boleh negatif, bawaan 0."],
            ["7", "gambar", "VARCHAR(255)", "-",
             "URL gambar Cloudinary atau path gambar lama."],
            ["8", "is_available", "BOOLEAN", "-",
             "Status ketersediaan produk; 1 tersedia, 0 nonaktif."],
            ["9", "created_at", "TIMESTAMP", "-", "Waktu produk dibuat."],
            ["10", "updated_at", "TIMESTAMP", "-", "Waktu data produk terakhir diubah."],
        ],
        lebar=[1.2, 3.5, 5.4, 2.6, 5.2],
        judul="Struktur Tabel products",
    )

    paragraf(doc, "**D. Tabel orders**")
    paragraf(
        doc,
        "Tabel orders menyimpan data transaksi atau pesanan. Kolom id_user mencatat akun "
        "yang membuat transaksi, yaitu pelanggan yang melakukan checkout, kasir yang "
        "melayani transaksi, atau admin yang membuat transaksi.",
    )
    tabel(
        doc,
        ["No.", "Nama Field", "Tipe Data", "Kunci", "Keterangan"],
        [
            ["1", "id_order", "INT AUTO_INCREMENT", "Primary Key", "Identitas transaksi."],
            ["2", "id_user", "INT", "Foreign Key",
             "Mengacu pada users.id_user, yaitu pembuat transaksi."],
            ["3", "order_number", "VARCHAR(30)", "UNIQUE",
             "Nomor transaksi unik, format BRW- diikuti angka."],
            ["4", "customer_name", "VARCHAR(100)", "-",
             "Nama pemesan; diisi otomatis dari nama akun untuk peran user."],
            ["5", "total_harga", "DECIMAL(12,2)", "-",
             "Total transaksi hasil perhitungan backend."],
            ["6", "payment_method", "ENUM('cash','qris','transfer')", "-",
             "Metode pembayaran, bawaan cash."],
            ["7", "status", "ENUM('pending','paid','cancelled')", "-",
             "Status transaksi, bawaan pending."],
            ["8", "catatan", "TEXT", "-", "Catatan tambahan dari pemesan."],
            ["9", "created_at", "TIMESTAMP", "-", "Waktu transaksi dibuat."],
            ["10", "updated_at", "TIMESTAMP", "-", "Waktu data transaksi terakhir diubah."],
        ],
        lebar=[1.2, 3.5, 5.4, 2.6, 5.2],
        judul="Struktur Tabel orders",
    )

    paragraf(doc, "**E. Tabel order_details**")
    paragraf(
        doc,
        "Tabel order_details menyimpan rincian produk pada setiap transaksi. Harga satuan "
        "dan subtotal disimpan pada tabel ini agar nilai transaksi lama tetap tercatat "
        "walaupun harga produk berubah di kemudian hari.",
    )
    tabel(
        doc,
        ["No.", "Nama Field", "Tipe Data", "Kunci", "Keterangan"],
        [
            ["1", "id_detail", "INT AUTO_INCREMENT", "Primary Key", "Identitas rincian."],
            ["2", "id_order", "INT", "Foreign Key",
             "Mengacu pada orders.id_order."],
            ["3", "id_product", "INT", "Foreign Key",
             "Mengacu pada products.id_product."],
            ["4", "jumlah", "INT", "-", "Jumlah produk yang dibeli, harus lebih dari 0."],
            ["5", "harga_satuan", "DECIMAL(12,2)", "-",
             "Harga produk saat transaksi dibuat."],
            ["6", "subtotal", "DECIMAL(12,2)", "-", "Hasil kali harga satuan dengan jumlah."],
            ["7", "created_at", "TIMESTAMP", "-", "Waktu rincian dibuat."],
        ],
        lebar=[1.2, 3.5, 5.4, 2.6, 5.2],
        judul="Struktur Tabel order_details",
    )
    paragraf(
        doc,
        "Relasi data antar tabel: satu kategori dapat digunakan oleh banyak produk "
        "(one-to-many), satu pengguna dapat membuat banyak transaksi (one-to-many), satu "
        "transaksi memiliki satu atau lebih rincian produk (one-to-many), dan satu produk "
        "dapat muncul pada banyak rincian transaksi (one-to-many). Kombinasi kolom "
        "id_order dan id_product pada tabel order_details bersifat unik sehingga satu "
        "produk hanya tercatat satu kali pada satu transaksi.",
    )

    subbab(doc, "3.4.4 User Interface (UI)", level=3)
    paragraf(
        doc,
        "Antarmuka pengguna Aplikasi Brewly dirancang menggunakan Flutter dan digunakan "
        "sebagai media interaksi antara pengguna dengan sistem. Tampilan utama disusun "
        "sebagai halaman dengan navigasi bawah yang berbeda untuk setiap peran. Halaman "
        "yang tersedia pada aplikasi adalah sebagai berikut:",
    )
    tabel(
        doc,
        ["No.", "Halaman", "Peran", "Fungsi"],
        [
            ["1", "Halaman Masuk", "Semua",
             "Memilih peran, mengisi email dan kata sandi, serta menampilkan pesan "
             "kesalahan apabila login gagal."],
            ["2", "Halaman Daftar", "Publik",
             "Membuat akun user atau kasir, disertai keterangan bahwa akun kasir perlu "
             "disetujui admin."],
            ["3", "Dashboard Admin", "Admin",
             "Menampilkan ringkasan pendapatan, transaksi, produk, stok, akun kasir, stok "
             "menipis, dan transaksi terbaru."],
            ["4", "Kelola Produk", "Admin",
             "Menampilkan daftar produk, tombol tambah, ubah, dan hapus."],
            ["5", "Form Produk", "Admin",
             "Mengisi nama, kategori, harga, stok, deskripsi, status ketersediaan, dan "
             "gambar produk."],
            ["6", "Kelola Kategori", "Admin",
             "Menampilkan daftar kategori serta tindakan tambah, ubah, dan hapus."],
            ["7", "Semua Transaksi", "Admin",
             "Menampilkan seluruh transaksi dengan penyaringan status dan total transaksi "
             "lunas."],
            ["8", "Laporan Penjualan", "Admin",
             "Memilih periode dan menampilkan ringkasan, penjualan per hari, metode "
             "pembayaran, serta produk terlaris."],
            ["9", "Kelola Kasir", "Admin",
             "Menyetujui, menonaktifkan, dan menambah akun kasir."],
            ["10", "Dashboard Kasir", "Kasir",
             "Menampilkan ringkasan transaksi yang dilayani kasir dan transaksi terakhir."],
            ["11", "Transaksi Baru", "Kasir",
             "Memilih produk, mengatur jumlah, mengisi nama pelanggan dan catatan, serta "
             "memilih metode pembayaran."],
            ["12", "Daftar Produk", "Kasir",
             "Menampilkan daftar produk beserta harga dan stok secara baca saja."],
            ["13", "Beranda", "User",
             "Menampilkan ringkasan pesanan, kolom pencarian, tab kategori, dan daftar "
             "produk."],
            ["14", "Detail Produk", "User",
             "Menampilkan gambar, harga, stok, deskripsi, dan tombol tambah ke keranjang."],
            ["15", "Keranjang", "User",
             "Menampilkan item terpilih, mengubah jumlah, menghapus item, dan menampilkan "
             "total sementara."],
            ["16", "Checkout", "User",
             "Menampilkan ringkasan pesanan, nama pemesan, metode pembayaran, dan catatan."],
            ["17", "Riwayat", "Semua",
             "Menampilkan daftar transaksi sesuai hak akses pengguna."],
            ["18", "Detail Transaksi", "Semua",
             "Menampilkan rincian transaksi, tombol pemrosesan pembayaran untuk admin dan "
             "kasir, serta akses ke struk."],
            ["19", "Struk Pembayaran", "Semua",
             "Menampilkan struk transaksi yang dapat dicetak."],
            ["20", "Profil", "Semua",
             "Menampilkan data akun, menu sesuai peran, edit profil, ganti kata sandi, dan "
             "logout."],
            ["21", "Dialog Konfirmasi", "Semua",
             "Menampilkan konfirmasi sebelum menghapus data, membatalkan transaksi, atau "
             "keluar dari akun."],
        ],
        lebar=[1.2, 3.6, 1.9, 9.2],
        judul="Halaman Antarmuka Aplikasi",
        ukuran=10,
    )
    paragraf(
        doc,
        "Tampilan aplikasi menggunakan tema warna bernuansa kopi, dengan judul halaman "
        "menggunakan huruf DM Serif Display dan teks isi menggunakan huruf tanpa kait. "
        "Setiap halaman menyediakan keadaan memuat, keadaan kosong, dan keadaan kesalahan "
        "agar pengguna memperoleh informasi yang jelas ketika data belum tersedia atau "
        "koneksi ke server gagal. Dokumentasi tampilan halaman disertakan pada subbab "
        "5.2.2.",
    )

    subbab(doc, "3.4.5 Interaksi Modul", level=3)
    paragraf(
        doc,
        "Interaksi modul pada Aplikasi Brewly menggambarkan hubungan antara aplikasi "
        "Flutter, backend REST API, layanan penyimpanan gambar, dan basis data dalam "
        "proses pengelolaan data serta transaksi.",
    )
    paragraf(doc, "Proses interaksi antar modul adalah sebagai berikut:")
    daftar(doc, [
        "**Modul Aplikasi Flutter.** Pengguna melakukan aktivitas melalui halaman "
        "aplikasi, seperti melihat menu, mengisi form produk, atau menekan tombol "
        "pembayaran. Aplikasi menyimpan token dan data pengguna pada SharedPreferences "
        "serta menyimpan keranjang pada memori aplikasi.",
        "**Modul REST API.** Permintaan dari aplikasi Flutter diterima oleh backend "
        "Node.js dan Express.js. Middleware verifyToken memeriksa token JWT, kemudian "
        "membaca ulang data pengguna dari basis data untuk memastikan peran dan status "
        "akun masih berlaku. Middleware allowRoles membatasi endpoint sesuai peran.",
        "**Modul Controller.** Setelah permintaan lolos pemeriksaan akses, controller "
        "melakukan validasi input, memanggil query basis data, dan menyusun response. "
        "Proses transaksi menggunakan koneksi khusus dengan beginTransaction, commit, dan "
        "rollback.",
        "**Modul Penyimpanan Gambar.** Apabila permintaan memuat berkas gambar, "
        "middleware multer menahan berkas di memori, kemudian controller mengunggahnya ke "
        "Cloudinary pada folder brewly/products. Gambar lama dihapus setelah data produk "
        "berhasil diperbarui atau dihapus.",
        "**Modul Basis Data.** Backend mengakses basis data MySQL menggunakan pustaka "
        "mysql2 dengan connection pool. Seluruh query yang memuat nilai dari pengguna "
        "menggunakan parameter terikat (prepared statement).",
        "**Response ke Aplikasi Flutter.** Setelah proses selesai, backend mengirimkan "
        "hasil dalam format JSON beserta status code yang sesuai. Aplikasi mengolah "
        "response tersebut, menampilkan pesan keberhasilan atau kesalahan, lalu "
        "menyegarkan data yang ditampilkan.",
    ])

    subbab(doc, "3.4.6 Business Flow", level=3)
    paragraf(
        doc,
        "Business flow menggambarkan alur proses utama yang terjadi dalam Aplikasi Brewly, "
        "mulai dari pengguna melakukan aktivitas pada aplikasi hingga sistem memberikan "
        "hasil. Seluruh proses pengelolaan data dilakukan melalui aplikasi Flutter yang "
        "terhubung dengan backend REST API.",
    )
    paragraf(doc, "Alur bisnis utama Aplikasi Brewly adalah sebagai berikut:")
    paragraf(
        doc,
        "**1. Registrasi dan Login**\n"
        "Calon pengguna membuka halaman daftar → memilih jenis akun user atau kasir → "
        "mengisi nama, email, dan kata sandi → aplikasi mengirim data ke REST API → "
        "backend memvalidasi data dan memeriksa email → kata sandi di-hash → data akun "
        "disimpan → akun user langsung memperoleh token, sedangkan akun kasir menunggu "
        "persetujuan admin. Pada proses login, pengguna memilih peran → aplikasi mengirim "
        "email, kata sandi, dan peran → backend membandingkan kata sandi dan peran dengan "
        "data pada basis data → token JWT dikembalikan → aplikasi menyimpan token dan "
        "mengarahkan pengguna ke halaman sesuai peran.",
    )
    paragraf(
        doc,
        "**2. Pengelolaan Produk dan Kategori oleh Admin**\n"
        "Admin membuka menu kelola produk → memilih tambah atau ubah → mengisi data produk "
        "dan gambar → aplikasi mengirim permintaan multipart → backend memeriksa token dan "
        "peran admin → memvalidasi data → mengunggah gambar ke Cloudinary bila ada → "
        "menyimpan data produk → mengembalikan data terbaru → aplikasi menyegarkan daftar "
        "produk. Pada penghapusan, backend menolak penghapusan produk yang sudah tercatat "
        "pada detail transaksi dan menyarankan penonaktifan produk.",
    )
    paragraf(
        doc,
        "**3. Pemesanan oleh Pelanggan**\n"
        "Pelanggan membuka beranda → aplikasi meminta daftar kategori dan produk → "
        "pelanggan mencari atau menyaring produk → membuka detail produk → menambahkan "
        "produk ke keranjang → mengatur jumlah pada halaman keranjang → melanjutkan ke "
        "checkout → memilih metode pembayaran dan mengisi catatan → aplikasi mengirim "
        "daftar produk dan jumlah → backend menghitung harga, subtotal, dan total dari "
        "basis data → stok dikurangi dan transaksi disimpan dengan status pending → "
        "aplikasi mengosongkan keranjang dan menampilkan nomor pesanan.",
    )
    paragraf(
        doc,
        "**4. Transaksi Kasir**\n"
        "Kasir membuka menu transaksi baru → memilih produk dan jumlah → menekan tombol "
        "bayar → mengisi nama pelanggan, catatan, dan metode pembayaran → aplikasi "
        "mengirim permintaan pembuatan transaksi → backend memvalidasi stok dan menghitung "
        "total → transaksi tersimpan dengan status pending → kasir memilih bayar sekarang "
        "→ backend mengubah status menjadi paid → aplikasi menampilkan struk pembayaran.",
    )
    paragraf(
        doc,
        "**5. Pemrosesan dan Pembatalan Transaksi**\n"
        "Admin atau kasir membuka detail transaksi berstatus pending → memilih bayar atau "
        "batalkan → backend memeriksa kepemilikan transaksi dan status terakhir → apabila "
        "dibatalkan, stok seluruh produk pada transaksi dikembalikan → status transaksi "
        "diperbarui → aplikasi menampilkan hasil proses.",
    )
    paragraf(
        doc,
        "**6. Pemantauan dan Pelaporan**\n"
        "Admin membuka dashboard → backend menghitung statistik produk, stok, pengguna, "
        "transaksi, dan pendapatan → admin membuka laporan penjualan → memilih periode → "
        "backend menghitung ringkasan, penjualan per hari, penjualan per metode "
        "pembayaran, dan produk terlaris berdasarkan transaksi berstatus paid → aplikasi "
        "menampilkan hasil laporan.",
    )
    paragraf(
        doc,
        "Secara umum, business flow Aplikasi Brewly dapat digambarkan sebagai berikut:",
    )
    paragraf(
        doc,
        "Pengguna → Aplikasi Flutter → REST API → Pemeriksaan Token dan Peran → Validasi "
        "dan Proses → Basis Data MySQL → Response JSON → Aplikasi Flutter → Pengguna",
        rata="center",
    )

    subbab(doc, "3.4.7 Aturan Bisnis", level=3)
    paragraf(
        doc,
        "Aturan bisnis berikut menjelaskan ketentuan yang diterapkan sistem pada proses "
        "pengelolaan data dan transaksi. Setiap aturan dirujuk pada kode kebutuhan "
        "fungsional yang bersesuaian.",
    )
    tabel(
        doc,
        ["Kode", "Aturan Bisnis", "Rujukan"],
        [
            ["BR-01", "Registrasi publik hanya dapat dilakukan dengan peran user atau "
                      "kasir. Akun admin tidak dapat dibuat melalui registrasi publik, "
                      "melainkan melalui seeder khusus.", "FR-01, FR-02"],
            ["BR-02", "Akun user langsung aktif, sedangkan akun kasir dibuat tidak aktif "
                      "dan baru dapat digunakan setelah disetujui admin.", "FR-01, FR-15"],
            ["BR-03", "Login hanya berhasil apabila peran yang dipilih sesuai dengan peran "
                      "pada basis data. Peran pilihan pengguna tidak pernah dipakai untuk "
                      "menentukan hak akses.", "FR-03, FR-04"],
            ["BR-04", "Hak akses diperiksa di backend pada setiap permintaan. Peran dan "
                      "status akun dibaca ulang dari basis data, bukan hanya dari token, "
                      "sehingga penonaktifan akun langsung berlaku.", "FR-06, FR-08"],
            ["BR-05", "Admin tidak dapat mengubah data maupun status akun admin melalui "
                      "endpoint pengelolaan akun kasir.", "FR-16"],
            ["BR-06", "Nama kategori bersifat unik. Penghapusan kategori ditolak apabila "
                      "kategori masih digunakan oleh produk.", "FR-19, FR-20, FR-21"],
            ["BR-07", "Harga dan stok produk tidak boleh bernilai negatif. Kategori produk "
                      "wajib dipilih dan harus benar-benar tersedia.", "FR-28"],
            ["BR-08", "Gambar produk hanya menerima berkas JPG, JPEG, PNG, atau WEBP "
                      "dengan ukuran maksimal 2 MB.", "FR-27"],
            ["BR-09", "Produk yang sudah tercatat pada detail transaksi tidak dapat "
                      "dihapus. Produk tersebut dinonaktifkan dengan mengatur status "
                      "ketersediaan menjadi 0.", "FR-26, FR-29"],
            ["BR-10", "Harga satuan, subtotal, dan total transaksi dihitung dari data "
                      "produk pada basis data. Nilai harga dari aplikasi tidak diterima.",
             "FR-38"],
            ["BR-11", "Stok diperiksa dan dikurangi di dalam transaksi basis data dengan "
                      "penguncian baris. Apabila satu produk gagal, seluruh transaksi "
                      "dibatalkan.", "FR-30, FR-31, FR-39"],
            ["BR-12", "Transaksi baru selalu berstatus pending. Status hanya dapat diubah "
                      "menjadi paid atau cancelled, dan status paid maupun cancelled "
                      "bersifat final.", "FR-43, FR-44, FR-45"],
            ["BR-13", "Pembatalan transaksi mengembalikan stok seluruh produk pada "
                      "transaksi tersebut.", "FR-32, FR-44"],
            ["BR-14", "Kasir hanya dapat melihat dan memproses transaksi yang dibuat oleh "
                      "akun kasir tersebut. Admin dapat melihat seluruh transaksi.",
             "FR-40, FR-46"],
            ["BR-15", "Metode pembayaran yang diterima adalah cash, qris, dan transfer. "
                      "Status pembayaran dicatat pada sistem dan tidak melibatkan proses "
                      "penagihan melalui payment gateway.", "FR-37, FR-43"],
            ["BR-16", "Nama pemesan pada transaksi pelanggan diisi otomatis dari nama akun "
                      "apabila tidak diisi, dan panjangnya dibatasi 100 karakter.",
             "FR-36"],
            ["BR-17", "Laporan penjualan hanya menghitung transaksi berstatus paid pada "
                      "periode yang dipilih, dan tanggal mulai tidak boleh melebihi "
                      "tanggal akhir.", "FR-51"],
            ["BR-18", "Dashboard hanya dapat diakses oleh peran yang bersangkutan. "
                      "Permintaan dashboard peran lain ditolak.", "FR-48, FR-49, FR-50"],
        ],
        lebar=[1.6, 11.6, 2.7],
        judul="Aturan Bisnis Aplikasi Brewly",
        ukuran=10,
    )

    subbab(doc, "3.5 Kebutuhan Non-Fungsional")
    paragraf(
        doc,
        "Kebutuhan non-fungsional merupakan kebutuhan yang berkaitan dengan kualitas, "
        "kinerja, keamanan, dan penggunaan Aplikasi Brewly. Kebutuhan non-fungsional "
        "dikelompokkan menjadi kebutuhan produk, kebutuhan organisasi, dan kebutuhan "
        "eksternal.",
    )

    subbab(doc, "3.5.1 Kebutuhan Produk", level=3)
    tabel(
        doc,
        ["No.", "Aspek", "Kebutuhan"],
        [
            ["1", "Kinerja",
             "Backend menanggapi permintaan pembacaan daftar produk dan kategori dengan "
             "waktu respons yang wajar. Pada pengujian lokal, permintaan GET /api/products "
             "memerlukan waktu 4–25 ms dan GET /api/categories 3–7 ms untuk data contoh. "
             "Angka tersebut merupakan hasil pengukuran pada komputer pengembangan, bukan "
             "target yang dijamin pada lingkungan produksi."],
            ["2", "Keamanan",
             "Kata sandi disimpan sebagai hash bcrypt dengan 10 putaran. Token JWT "
             "berlaku satu hari dan ditandatangani menggunakan kunci rahasia pada berkas "
             "environment. Peran dan status akun dibaca ulang dari basis data pada setiap "
             "permintaan terproteksi. Seluruh query menggunakan parameter terikat untuk "
             "mencegah penyisipan SQL. Respons tidak pernah memuat hash kata sandi."],
            ["3", "Keamanan Berkas",
             "Unggahan gambar dibatasi pada tipe JPG, JPEG, PNG, dan WEBP dengan ukuran "
             "maksimal 2 MB. Berkas ditahan di memori sebelum diunggah, dan gambar yatim "
             "dihapus apabila penyimpanan data produk gagal."],
            ["4", "Reliabilitas",
             "Proses pembuatan transaksi dan perubahan status transaksi dijalankan dalam "
             "transaksi basis data. Apabila terjadi kegagalan, seluruh perubahan "
             "dibatalkan sehingga stok dan data transaksi tetap konsisten. Koneksi basis "
             "data menggunakan connection pool dengan batas sepuluh koneksi."],
            ["5", "Kemudahan Penggunaan",
             "Antarmuka aplikasi menggunakan navigasi bawah sesuai peran, pesan kesalahan "
             "berbahasa Indonesia, dialog konfirmasi sebelum tindakan yang menghapus atau "
             "mengubah status, serta keadaan memuat, kosong, dan kesalahan pada setiap "
             "halaman data."],
            ["6", "Konsistensi Tampilan",
             "Seluruh halaman menggunakan tema, warna, huruf, dan komponen kartu yang "
             "sama sehingga navigasi terasa konsisten antar peran."],
            ["7", "Pemeliharaan",
             "Kode backend dipisahkan berdasarkan routes, controllers, middleware, dan "
             "config. Kode aplikasi dipisahkan berdasarkan models, services, screens, "
             "widgets, dan utils. Pemisahan tersebut memudahkan penelusuran dan perubahan "
             "fitur."],
            ["8", "Kompatibilitas",
             "Aplikasi Flutter dapat dijalankan pada Flutter Web, Android, dan Windows. "
             "Alamat backend menyesuaikan platform, yaitu localhost untuk web dan desktop, "
             "10.0.2.2 untuk emulator Android, serta alamat IP komputer untuk perangkat "
             "Android fisik."],
            ["9", "Integrasi",
             "Aplikasi berkomunikasi dengan backend melalui REST API berformat JSON, "
             "dengan header Authorization berupa Bearer token pada endpoint terproteksi."],
            ["10", "Pengelolaan Data",
             "Data kategori, produk, pengguna, dan transaksi disimpan pada basis data "
             "MySQL dan tidak menggunakan data hardcode pada aplikasi."],
        ],
        lebar=[1.2, 3.4, 11.3],
        judul="Kebutuhan Non-Fungsional Produk",
        ukuran=10,
    )

    subbab(doc, "3.5.2 Kebutuhan Organisasi", level=3)
    tabel(
        doc,
        ["No.", "Aspek", "Kebutuhan"],
        [
            ["1", "Pembagian Tanggung Jawab",
             "Pengelolaan data master dan akun menjadi tanggung jawab admin, pelayanan "
             "transaksi menjadi tanggung jawab kasir, dan pemesanan dilakukan oleh "
             "pelanggan. Sistem membatasi akses sesuai pembagian tersebut."],
            ["2", "Persetujuan Akun Kasir",
             "Akun kasir yang mendaftar sendiri harus disetujui admin sebelum dapat "
             "digunakan, sehingga admin tetap mengendalikan siapa yang boleh melayani "
             "transaksi."],
            ["3", "Penonaktifan Akun",
             "Admin dapat menonaktifkan akun kasir. Token yang masih tersimpan pada "
             "perangkat kasir langsung tidak berlaku karena status akun diperiksa ulang "
             "pada setiap permintaan."],
            ["4", "Ketersediaan Dokumentasi",
             "Dokumentasi kontrak API, aturan akses per peran, dan panduan pengujian "
             "disimpan bersama source code agar dapat dirujuk oleh pengembang berikutnya."],
        ],
        lebar=[1.2, 3.4, 11.3],
        judul="Kebutuhan Non-Fungsional Organisasi",
        ukuran=10,
    )

    subbab(doc, "3.5.3 Kebutuhan Eksternal", level=3)
    tabel(
        doc,
        ["No.", "Aspek", "Kebutuhan"],
        [
            ["1", "Lingkungan Server",
             "Backend membutuhkan Node.js versi 18 atau lebih baru. Pengujian dilakukan "
             "menggunakan Node.js versi 24.13.0 dan npm versi 11.14.0."],
            ["2", "Basis Data",
             "Sistem membutuhkan MySQL versi 5.7 atau lebih baru agar mendukung tipe ENUM, "
             "kolom generated, serta constraint CHECK. Basis data bernama brewly_db."],
            ["3", "Koneksi SSL Basis Data",
             "Koneksi SSL hanya diaktifkan apabila penyedia basis data mewajibkannya. "
             "Verifikasi sertifikat tetap dijalankan dan tidak dimatikan."],
            ["4", "Layanan Gambar",
             "Penyimpanan gambar produk membutuhkan akun Cloudinary dengan tiga kredensial "
             "environment, yaitu nama cloud, API key, dan API secret."],
            ["5", "Hosting Backend",
             "Backend disiapkan untuk dijalankan sebagai serverless function melalui "
             "serverless-http, dengan berkas konfigurasi untuk Netlify dan alamat "
             "produksi pada Vercel."],
            ["6", "Perangkat Pengguna",
             "Aplikasi client membutuhkan peramban modern untuk Flutter Web, perangkat "
             "Android, atau komputer Windows. Aplikasi membutuhkan koneksi jaringan ke "
             "alamat backend."],
            ["7", "Regulasi Data Pengguna",
             "Sistem hanya menyimpan data yang diperlukan untuk operasional kedai, yaitu "
             "nama, email, peran, dan status akun. Kata sandi disimpan dalam bentuk hash "
             "dan tidak ditampilkan kembali kepada pengguna."],
        ],
        lebar=[1.2, 3.4, 11.3],
        judul="Kebutuhan Non-Fungsional Eksternal",
        ukuran=10,
    )
    paragraf(
        doc,
        "Kebutuhan non-fungsional tersebut mendukung agar Aplikasi Brewly dapat berjalan "
        "dengan baik, mudah digunakan, serta mampu melakukan pertukaran data antara "
        "aplikasi, backend, dan basis data secara aman dan terstruktur.",
    )

    subbab(doc, "3.6 Batasan Sistem")
    paragraf(
        doc,
        "Aplikasi Brewly memiliki beberapa batasan agar pengembangan sistem tetap sesuai "
        "dengan ruang lingkup dan kebutuhan yang telah ditentukan. Batasan sistem "
        "tersebut meliputi:",
    )
    daftar(doc, [
        "**Batas teknologi.** Sistem menggunakan Flutter dan Dart pada sisi client, "
        "Node.js dan Express.js pada sisi backend, MySQL sebagai basis data, serta REST "
        "API berformat JSON sebagai penghubung.",
        "**Batas platform.** Aplikasi client dijalankan sebagai Flutter Web, aplikasi "
        "Android, atau aplikasi Windows. Backend dijalankan sebagai proses Node.js pada "
        "komputer pengembangan atau sebagai serverless function pada hosting.",
        "**Batas autentikasi.** Autentikasi menggunakan JWT tanpa mekanisme refresh token. "
        "Token berlaku satu hari dan pengguna harus login kembali setelah token "
        "kedaluwarsa. Logout bersifat sisi client, yaitu menghapus token dari "
        "penyimpanan lokal aplikasi.",
        "**Batas pembayaran.** Metode pembayaran cash, QRIS, dan transfer hanya dicatat "
        "sebagai atribut transaksi. Sistem belum terhubung ke payment gateway sehingga "
        "tidak memverifikasi pembayaran secara otomatis dan tidak membuat kode QRIS.",
        "**Batas pengelolaan akun.** Registrasi publik hanya tersedia untuk peran user dan "
        "kasir. Akun admin dibuat melalui seeder. Sistem belum menyediakan verifikasi "
        "email, pemulihan kata sandi melalui email, dan pengelolaan akun pelanggan oleh "
        "admin.",
        "**Batas stok.** Stok hanya berupa satu angka pada tabel produk. Sistem belum "
        "mencatat riwayat perpindahan stok, satuan bahan baku, maupun resep produk, "
        "sehingga pengurangan stok tidak dihitung dari pemakaian bahan.",
        "**Batas keranjang.** Keranjang disimpan pada memori aplikasi, bukan pada basis "
        "data, sehingga isi keranjang hilang apabila aplikasi ditutup atau dimuat ulang.",
        "**Batas produk.** Produk tidak memiliki varian ukuran, tingkat gula, atau "
        "tambahan (add-on). Satu produk memiliki satu harga dan satu stok.",
        "**Batas transaksi.** Satu produk hanya dapat muncul satu kali pada satu transaksi "
        "karena adanya batasan unik kombinasi transaksi dan produk. Perubahan jumlah "
        "dilakukan sebelum transaksi disimpan.",
        "**Batas laporan.** Laporan penjualan hanya menghitung transaksi berstatus paid dan "
        "belum menyediakan ekspor berkas, pencetakan laporan, maupun perbandingan antar "
        "periode.",
        "**Batas pengujian.** Pengujian otomatis baru tersedia pada sisi aplikasi Flutter. "
        "Backend belum memiliki pengujian otomatis sehingga pengujian endpoint dilakukan "
        "secara manual menggunakan alat pengujian REST API.",
        "**Batas deployment.** Backend telah disiapkan untuk deployment, tetapi alamat "
        "produksi yang tercatat pada aplikasi belum melayani seluruh rute API. Kondisi ini "
        "dijelaskan pada subbab 4.2.4 dan 5.3.",
        "**Batas gambar.** Gambar produk bergantung pada kredensial Cloudinary. Apabila "
        "kredensial belum diisi, produk tetap dapat disimpan tanpa gambar, tetapi unggahan "
        "gambar akan ditolak.",
    ])
