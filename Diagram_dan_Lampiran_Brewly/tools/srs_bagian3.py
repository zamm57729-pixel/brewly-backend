"""BAB IV Development: desain sistem, seluruh diagram, repository, dan deployment."""

from pathlib import Path

from docx_helpers import daftar, gambar, judul_bab, paragraf, subbab, tabel

PNG = Path(__file__).resolve().parents[1] / "diagrams" / "png"


def bab_empat(doc):
    judul_bab(doc, "BAB IV\nDEVELOPMENT")

    subbab(doc, "4.1 Desain System")
    paragraf(
        doc,
        "Desain sistem digunakan untuk menggambarkan rancangan dan cara kerja Aplikasi "
        "Brewly sebelum sistem diimplementasikan. Perancangan ini memberikan gambaran "
        "mengenai aktivitas pengguna, interaksi antara pengguna dengan sistem, struktur "
        "kelas dan data, urutan pertukaran pesan antara aplikasi dan backend, hubungan "
        "antar tabel basis data, susunan komponen, serta rancangan penempatan sistem.",
    )
    paragraf(
        doc,
        "Seluruh diagram disusun berdasarkan source code aplikasi Flutter, source code "
        "backend, dan berkas struktur basis data brewly_db yang digunakan pada proyek. "
        "Nama entitas, atribut, endpoint, dan status yang muncul pada diagram menggunakan "
        "nama yang sama dengan implementasi, sehingga diagram dapat ditelusuri kembali ke "
        "source code. Berkas sumber diagram dalam format PlantUML disertakan agar diagram "
        "dapat diperbaiki dan dibuat ulang.",
    )
    paragraf(doc, "Desain sistem Aplikasi Brewly meliputi:")
    daftar(doc, [
        "Activity Diagram, untuk menggambarkan alur aktivitas pengguna dan proses yang "
        "dijalankan sistem.",
        "Use Case Diagram, untuk menggambarkan interaksi antara aktor dengan fitur yang "
        "tersedia.",
        "Class Diagram, untuk menggambarkan struktur kelas, atribut, metode, dan hubungan "
        "antar kelas pada aplikasi dan backend.",
        "Sequence Diagram, untuk menggambarkan urutan pertukaran pesan antara aplikasi, "
        "REST API, controller, dan basis data.",
        "Entity Relationship Diagram, untuk menggambarkan tabel, atribut, kunci, dan "
        "relasi pada basis data.",
        "Component Diagram, untuk menggambarkan komponen utama sistem dan "
        "ketergantungannya.",
        "Deployment Diagram, untuk menggambarkan penempatan komponen pada lingkungan "
        "pengguna, server, dan hosting.",
        "State Machine Diagram, untuk menggambarkan perubahan status transaksi.",
    ])

    # ------------------------------------------------------------------ activity
    subbab(doc, "4.1.1 Activity Diagram")
    paragraf(
        doc,
        "Activity Diagram menggambarkan alur aktivitas pengguna dalam menggunakan Aplikasi "
        "Brewly, termasuk kondisi alternatif yang benar-benar ditangani sistem, seperti "
        "login gagal, akun yang belum disetujui, stok tidak mencukupi, dan data yang tidak "
        "valid. Setiap diagram menggunakan initial node, activity, decision node, dan "
        "final node. Alur yang melibatkan lebih dari satu lapisan sistem menggunakan "
        "swimlane untuk memisahkan aktivitas pengguna, aplikasi Flutter, backend, dan "
        "basis data.",
    )
    paragraf(
        doc,
        "Terdapat sebelas alur aktivitas yang digambarkan, yaitu registrasi akun, login "
        "dan validasi peran, pengelolaan produk oleh admin, pengelolaan kategori oleh "
        "admin, transaksi kasir, penelusuran produk oleh pelanggan, pemilihan produk, "
        "pengelolaan keranjang, checkout, pembayaran, dan logout.",
    )

    gambar(doc, PNG / "02-activity-registrasi.png", "4.1",
           "Activity Diagram Registrasi Akun")
    paragraf(
        doc,
        "Activity Diagram registrasi menggambarkan perbedaan perlakuan antara akun user dan "
        "akun kasir. Akun user langsung aktif dan memperoleh token, sedangkan akun kasir "
        "disimpan dengan status tidak aktif dan tidak memperoleh token sehingga harus "
        "menunggu persetujuan admin. Percabangan juga menangani penolakan peran admin, "
        "email yang sudah terdaftar, dan isian form yang tidak valid.",
    )

    gambar(doc, PNG / "03-activity-login.png", "4.2",
           "Activity Diagram Login dan Validasi Role")
    paragraf(
        doc,
        "Activity Diagram login menggambarkan pemeriksaan berlapis pada backend, yaitu "
        "keberadaan email, kecocokan kata sandi, kesesuaian peran pilihan dengan peran pada "
        "basis data, dan status aktif akun. Pesan kesalahan untuk email tidak ditemukan dan "
        "kata sandi salah sengaja disamakan agar tidak membocorkan email mana yang "
        "terdaftar.",
    )

    gambar(doc, PNG / "04-activity-kelola-produk.png", "4.3",
           "Activity Diagram Admin Mengelola Produk")
    paragraf(
        doc,
        "Activity Diagram pengelolaan produk menggambarkan dua jalur, yaitu penambahan atau "
        "perubahan produk dan penghapusan produk. Jalur penambahan menangani validasi input, "
        "pemeriksaan kategori, dan unggah gambar ke Cloudinary. Jalur penghapusan menolak "
        "penghapusan produk yang sudah tercatat pada detail transaksi dan menyarankan "
        "penonaktifan produk.",
    )

    gambar(doc, PNG / "05-activity-kelola-kategori.png", "4.4",
           "Activity Diagram Admin Mengelola Kategori")
    paragraf(
        doc,
        "Activity Diagram pengelolaan kategori menggambarkan penambahan, perubahan, dan "
        "penghapusan kategori. Sistem menolak nama kategori yang sudah dipakai serta "
        "menolak penghapusan kategori yang masih digunakan oleh produk, sehingga data "
        "produk tidak kehilangan kategorinya.",
    )

    gambar(doc, PNG / "06-activity-kasir-transaksi.png", "4.5",
           "Activity Diagram Kasir Melakukan Transaksi")
    paragraf(
        doc,
        "Activity Diagram transaksi kasir menggambarkan alur mulai dari pemilihan produk, "
        "pengaturan jumlah, pengisian data pembayaran, hingga penyimpanan transaksi. "
        "Diagram ini memperlihatkan bahwa stok diperiksa dan dikurangi di dalam transaksi "
        "basis data, serta bahwa kasir dapat langsung memproses pembayaran atau menundanya "
        "sehingga transaksi tetap berstatus pending.",
    )

    gambar(doc, PNG / "07-activity-lihat-produk.png", "4.6",
           "Activity Diagram User Melihat Produk")
    paragraf(
        doc,
        "Activity Diagram penelusuran produk menggambarkan proses memuat kategori dan "
        "produk dari REST API, penyaringan produk berdasarkan kategori di sisi aplikasi, "
        "serta pencarian produk melalui parameter pencarian dengan jeda 400 milidetik "
        "untuk mengurangi jumlah permintaan.",
    )

    gambar(doc, PNG / "08-activity-pilih-produk.png", "4.7",
           "Activity Diagram User Memilih Produk")
    paragraf(
        doc,
        "Activity Diagram pemilihan produk menggambarkan pembukaan halaman detail produk "
        "dan penambahan produk ke keranjang. Jumlah produk pada keranjang dibatasi oleh "
        "stok yang ditampilkan, dan produk yang stoknya habis atau tidak tersedia tidak "
        "dapat ditambahkan.",
    )

    gambar(doc, PNG / "09-activity-keranjang.png", "4.8",
           "Activity Diagram User Mengelola Keranjang")
    paragraf(
        doc,
        "Activity Diagram keranjang menggambarkan pengelolaan item pada keranjang, yaitu "
        "menambah jumlah, mengurangi jumlah, dan menghapus item. Perhitungan total pada "
        "tahap ini bersifat sementara karena total final tetap dihitung ulang oleh backend "
        "ketika pesanan dibuat.",
    )

    gambar(doc, PNG / "10-activity-checkout.png", "4.9",
           "Activity Diagram User Melakukan Checkout")
    paragraf(
        doc,
        "Activity Diagram checkout menggambarkan pengiriman daftar produk dan jumlah ke "
        "backend tanpa menyertakan harga. Backend mengambil harga dari basis data, "
        "menghitung subtotal dan total, mengurangi stok, lalu menyimpan transaksi beserta "
        "rinciannya. Apabila stok tidak mencukupi, seluruh perubahan dibatalkan dan "
        "aplikasi menampilkan pesan kesalahan.",
    )

    gambar(doc, PNG / "11-activity-pembayaran.png", "4.10",
           "Activity Diagram Proses Pembayaran dan Pembatalan Transaksi")
    paragraf(
        doc,
        "Activity Diagram pembayaran menggambarkan pemeriksaan kepemilikan transaksi, "
        "pemeriksaan status terakhir, serta perubahan status menjadi paid atau cancelled. "
        "Pembatalan mengembalikan stok seluruh produk pada transaksi tersebut, sedangkan "
        "transaksi yang sudah berstatus paid atau cancelled tidak dapat diubah lagi.",
    )

    gambar(doc, PNG / "12-activity-logout.png", "4.11",
           "Activity Diagram Logout")
    paragraf(
        doc,
        "Activity Diagram logout menggambarkan penghapusan sesi pada sisi aplikasi. "
        "Permintaan logout ke backend bersifat opsional karena token JWT bersifat "
        "stateless, sehingga kegagalan permintaan tersebut tidak menghalangi penghapusan "
        "token dan data pengguna dari penyimpanan lokal.",
    )

    # ------------------------------------------------------------------ use case
    subbab(doc, "4.1.2 Use Case Diagram")
    paragraf(
        doc,
        "Use Case Diagram menggambarkan interaksi antara aktor dengan fitur yang tersedia "
        "pada Aplikasi Brewly. Sistem memiliki tiga aktor utama, yaitu Admin, Kasir, dan "
        "User atau Pelanggan. Ketiga aktor tersebut merupakan spesialisasi dari aktor "
        "umum Pengguna karena sama-sama dapat melakukan login, logout, pengelolaan profil, "
        "dan penggantian kata sandi.",
    )
    paragraf(
        doc,
        "Relasi include digunakan pada use case yang selalu membutuhkan pemeriksaan token "
        "dan peran, yaitu pengelolaan produk, pembuatan transaksi, pengelolaan akun kasir, "
        "dan laporan penjualan. Relasi extend digunakan pada pengaturan harga dan stok yang "
        "merupakan bagian tambahan dari pengelolaan produk, serta pembatalan transaksi yang "
        "merupakan alternatif dari pemrosesan pembayaran.",
    )

    tabel(
        doc,
        ["No.", "Use Case", "Aktor", "Keterangan"],
        [
            ["1", "Registrasi akun", "Pelanggan",
             "Membuat akun user atau kasir; akun kasir menunggu persetujuan admin."],
            ["2", "Login dan validasi role", "Semua",
             "Memeriksa email, kata sandi, peran, dan status aktif akun."],
            ["3", "Logout", "Semua", "Menghapus token dan data pengguna dari aplikasi."],
            ["4", "Kelola kategori", "Admin", "Menambah, mengubah, dan menghapus kategori."],
            ["5", "Kelola produk dan gambar", "Admin",
             "Menambah, mengubah, dan menghapus produk beserta gambarnya."],
            ["6", "Atur harga dan stok", "Admin",
             "Mengubah harga, stok, dan status ketersediaan produk."],
            ["7", "Lihat daftar dan detail produk", "Kasir, Pelanggan",
             "Menelusuri menu, mencari produk, dan melihat detail produk."],
            ["8", "Buat transaksi / checkout", "Admin, Kasir, Pelanggan",
             "Menyimpan pesanan berdasarkan produk yang dipilih."],
            ["9", "Pilih metode pembayaran", "Kasir, Pelanggan",
             "Memilih cash, QRIS, atau transfer."],
            ["10", "Proses pembayaran", "Admin, Kasir",
             "Mengubah status transaksi menjadi paid."],
            ["11", "Batalkan transaksi", "Admin, Kasir",
             "Mengubah status menjadi cancelled dan mengembalikan stok."],
            ["12", "Lihat riwayat dan detail transaksi", "Semua",
             "Menampilkan transaksi sesuai hak akses pengguna."],
            ["13", "Kelola akun kasir", "Admin",
             "Menyetujui, menonaktifkan, dan menambah akun kasir."],
            ["14", "Kelola profil", "Semua", "Mengubah nama dan email akun sendiri."],
            ["15", "Ganti password", "Semua",
             "Mengubah kata sandi dengan verifikasi kata sandi lama."],
            ["16", "Lihat dashboard admin", "Admin",
             "Ringkasan produk, stok, pengguna, transaksi, dan pendapatan."],
            ["17", "Lihat dashboard kasir", "Kasir",
             "Ringkasan transaksi yang dilayani kasir tersebut."],
            ["18", "Lihat dashboard pelanggan", "Pelanggan",
             "Ringkasan pesanan milik pelanggan tersebut."],
            ["19", "Lihat laporan penjualan", "Admin",
             "Laporan penjualan per periode berdasarkan transaksi paid."],
            ["20", "Verifikasi token JWT dan role", "Sistem",
             "Use case internal yang dijalankan pada setiap endpoint terproteksi."],
        ],
        lebar=[1.1, 5.3, 3.2, 6.3],
        judul="Daftar Use Case Aplikasi Brewly",
        ukuran=10,
    )

    gambar(doc, PNG / "01-use-case.png", "4.12",
           "Use Case Diagram Aplikasi Brewly")
    paragraf(
        doc,
        "Penjelasan: Admin berinteraksi dengan use case pengelolaan data master, akun "
        "kasir, transaksi, dashboard, dan laporan penjualan. Kasir berinteraksi dengan use "
        "case penelusuran produk, pembuatan transaksi, pemrosesan pembayaran, dan riwayat "
        "transaksi miliknya. Pelanggan berinteraksi dengan use case registrasi, "
        "penelusuran produk, keranjang melalui pembuatan transaksi, dan riwayat pesanan "
        "miliknya. Pemeriksaan token dan peran dijalankan sistem pada setiap use case yang "
        "ditandai include, sehingga pembatasan akses tidak bergantung pada tampilan "
        "aplikasi.",
    )

    # ------------------------------------------------------------------- class
    subbab(doc, "4.1.3 Class Diagram")
    paragraf(
        doc,
        "Class Diagram menggambarkan struktur data dan hubungan antarobjek pada Aplikasi "
        "Brewly. Diagram ini dibagi menjadi tiga kelompok, yaitu kelas model yang "
        "merepresentasikan entitas basis data, kelas controller pada backend, serta kelas "
        "layanan pada aplikasi Flutter.",
    )
    paragraf(
        doc,
        "Kelas User, Category, Product, Order, dan OrderDetail merupakan representasi "
        "tabel basis data sekaligus model pada aplikasi Flutter. Kelas AuthController, "
        "ProductController, CategoryController, OrderController, dan UserController "
        "merupakan pengelola data pada backend. Kelas AuthMiddleware memeriksa token dan "
        "peran. Kelas ApiService, Session, dan Cart merupakan kelas pendukung pada "
        "aplikasi Flutter.",
    )

    tabel(
        doc,
        ["No.", "Class", "Atribut Utama", "Method / Operasi"],
        [
            ["1", "User",
             "id_user, nama, email, password_hash, role, is_active",
             "isAdmin(), isKasir(), roleLabel()"],
            ["2", "Category", "id_category, nama_kategori, deskripsi", "fromJson()"],
            ["3", "Product",
             "id_product, id_category, nama_produk, deskripsi, harga, stok, gambar, "
             "is_available",
             "fromJson(), toJson()"],
            ["4", "Order",
             "id_order, id_user, order_number, customer_name, total_harga, payment_method, "
             "status, catatan, created_at",
             "lunas(), menunggu(), fromJson()"],
            ["5", "OrderDetail",
             "id_detail, id_order, id_product, jumlah, harga_satuan, subtotal",
             "fromJson()"],
            ["6", "AuthController",
             "-",
             "register(), login(), getProfile(), updateProfile(), changePassword(), "
             "logout()"],
            ["7", "ProductController", "-",
             "getAllProducts(), getProductById(), createProduct(), updateProduct(), "
             "deleteProduct()"],
            ["8", "CategoryController", "-",
             "getAllCategories(), getCategoryById(), createCategory(), updateCategory(), "
             "deleteCategory()"],
            ["9", "OrderController", "-",
             "createOrder(), getAllOrders(), getOrderById(), updateOrderStatus()"],
            ["10", "UserController", "-",
             "getAllUsers(), getUserById(), createUser(), updateUser(), updateUserStatus()"],
            ["11", "AuthMiddleware", "-", "verifyToken(), allowRoles()"],
            ["12", "ApiService", "-",
             "login(), getProducts(), saveProduct(), createOrder(), getOrders(), "
             "updateOrderStatus()"],
            ["13", "Session", "-", "simpan(), simpanUser(), token(), user(), hapus()"],
            ["14", "Cart", "items, jumlahItem",
             "tambah(), ubahJumlah(), hapus(), kosongkan(), total()"],
        ],
        lebar=[1.1, 3.4, 6.5, 5.0],
        judul="Class dan Anggota Class Diagram",
        ukuran=9.5,
    )

    paragraf(
        doc,
        "Relasi antar class: satu User dapat membuat banyak Order (1 banding 0..*), satu "
        "Category dapat memiliki banyak Product (1 banding 0..*), satu Order berisi satu "
        "atau lebih OrderDetail (1 banding 1..*), dan satu Product dapat muncul pada banyak "
        "OrderDetail (1 banding 0..*). Controller bergantung pada kelas model yang "
        "dikelolanya, sedangkan ApiService bergantung pada controller melalui pemanggilan "
        "endpoint REST API.",
    )

    gambar(doc, PNG / "20-class.png", "4.13",
           "Class Diagram Aplikasi Brewly")
    paragraf(
        doc,
        "Dengan Class Diagram tersebut, struktur data dan hubungan antarobjek pada aplikasi "
        "Flutter maupun backend dapat terlihat dengan jelas sehingga dapat menjadi acuan "
        "dalam implementasi basis data dan REST API.",
    )

    # ---------------------------------------------------------------- sequence
    subbab(doc, "4.1.4 Sequence Diagram")
    paragraf(
        doc,
        "Sequence Diagram menggambarkan urutan pertukaran pesan antara aktor, aplikasi "
        "Flutter, REST API pada Express.js, middleware autentikasi, controller, dan basis "
        "data MySQL. Diagram menggunakan lifeline, activation, message, return message, "
        "serta alt fragment untuk kondisi alternatif. Enam proses utama digambarkan, yaitu "
        "login, pengambilan daftar produk, penambahan produk, perubahan produk, checkout "
        "pelanggan, dan transaksi kasir.",
    )

    gambar(doc, PNG / "13-seq-login.png", "4.14", "Sequence Diagram Login Pengguna")
    paragraf(
        doc,
        "Sequence Diagram login memperlihatkan bahwa keputusan akhir berada pada backend. "
        "Aplikasi hanya mengirim email, kata sandi, dan peran pilihan, sedangkan backend "
        "membandingkan kata sandi menggunakan bcrypt dan membandingkan peran pilihan dengan "
        "peran pada basis data. Token baru dibuat setelah seluruh pemeriksaan terpenuhi.",
    )

    gambar(doc, PNG / "14-seq-daftar-produk.png", "4.15",
           "Sequence Diagram Mengambil Daftar Produk")
    paragraf(
        doc,
        "Sequence Diagram daftar produk memperlihatkan dua permintaan terpisah untuk "
        "kategori dan produk, kemudian penyaringan kategori dilakukan pada aplikasi. "
        "Pencarian produk dikirim sebagai parameter pencarian ke backend sehingga "
        "penyaringan nama produk dilakukan pada basis data.",
    )

    gambar(doc, PNG / "15-seq-tambah-produk.png", "4.16",
           "Sequence Diagram Admin Menambahkan Produk")
    paragraf(
        doc,
        "Sequence Diagram penambahan produk memperlihatkan urutan pemeriksaan token dan "
        "peran, validasi input, unggah gambar ke Cloudinary, penyimpanan produk, serta "
        "penghapusan gambar apabila penyimpanan gagal. Urutan tersebut mencegah terjadinya "
        "berkas gambar yang tidak memiliki data produk.",
    )

    gambar(doc, PNG / "16-seq-edit-produk.png", "4.17",
           "Sequence Diagram Admin Mengedit Produk")
    paragraf(
        doc,
        "Sequence Diagram perubahan produk memperlihatkan penggunaan gambar lama apabila "
        "admin tidak mengunggah gambar baru, penggantian gambar setelah data berhasil "
        "diperbarui, serta penghapusan gambar baru apabila pembaruan data gagal.",
    )

    gambar(doc, PNG / "17-seq-checkout.png", "4.18",
           "Sequence Diagram User Melakukan Checkout")
    paragraf(
        doc,
        "Sequence Diagram checkout memperlihatkan perulangan pemeriksaan stok untuk setiap "
        "item dengan penguncian baris, perhitungan total di backend, penyimpanan transaksi "
        "dan rinciannya, serta pembatalan seluruh perubahan apabila salah satu item tidak "
        "memenuhi syarat.",
    )

    gambar(doc, PNG / "18-seq-kasir-transaksi.png", "4.19",
           "Sequence Diagram Kasir Memproses Transaksi")
    paragraf(
        doc,
        "Sequence Diagram transaksi kasir memperlihatkan dua tahap, yaitu pembuatan "
        "transaksi berstatus pending dan pemrosesan pembayaran. Tahap kedua memeriksa "
        "kepemilikan transaksi serta status terakhir sebelum mengubah status menjadi paid, "
        "kemudian aplikasi mengambil detail transaksi untuk ditampilkan pada struk.",
    )

    # ---------------------------------------------------------------------- erd
    subbab(doc, "4.1.5 Entity Relationship Diagram (ERD)")
    paragraf(
        doc,
        "Entity Relationship Diagram menggambarkan struktur basis data brewly_db yang "
        "digunakan Aplikasi Brewly. Basis data terdiri dari lima tabel, yaitu users, "
        "categories, products, orders, dan order_details, dengan empat hubungan antar "
        "tabel. Seluruh tabel menggunakan mesin InnoDB sehingga kunci asing dan transaksi "
        "basis data dapat digunakan.",
    )
    paragraf(
        doc,
        "Kardinalitas relasi antar tabel adalah sebagai berikut:",
    )
    tabel(
        doc,
        ["No.", "Relasi", "Kardinalitas", "Kunci Penghubung", "Aturan Hapus"],
        [
            ["1", "categories ke products", "1 : N",
             "products.id_category → categories.id_category", "ON DELETE RESTRICT"],
            ["2", "users ke orders", "1 : N",
             "orders.id_user → users.id_user", "ON DELETE RESTRICT"],
            ["3", "orders ke order_details", "1 : N",
             "order_details.id_order → orders.id_order", "ON DELETE CASCADE"],
            ["4", "products ke order_details", "1 : N",
             "order_details.id_product → products.id_product", "ON DELETE RESTRICT"],
        ],
        lebar=[1.0, 3.9, 2.7, 5.5, 2.8],
        judul="Relasi dan Kardinalitas Tabel",
        ukuran=10,
    )

    gambar(doc, PNG / "19-erd.png", "4.20",
           "Entity Relationship Diagram Basis Data brewly_db")
    paragraf(
        doc,
        "Penjelasan: satu kategori dapat menaungi banyak produk, tetapi setiap produk "
        "hanya memiliki satu kategori. Satu pengguna dapat membuat banyak transaksi, "
        "sedangkan setiap transaksi dibuat oleh satu pengguna. Satu transaksi memuat satu "
        "atau lebih rincian produk, dan setiap rincian mengacu pada satu produk. Aturan "
        "hapus RESTRICT pada produk dan kategori mencegah terhapusnya data master yang "
        "masih dipakai, sedangkan aturan CASCADE pada rincian transaksi memastikan rincian "
        "ikut terhapus apabila transaksi dihapus.",
    )

    subbab(doc, "4.1.6 Struktur Database")
    paragraf(
        doc,
        "Struktur basis data Aplikasi Brewly dibentuk oleh lima tabel dengan fungsi yang "
        "saling melengkapi. Rincian kolom, tipe data, dan kunci setiap tabel telah "
        "dijelaskan pada kamus data subbab 3.4.3. Subbab ini menjelaskan peran tabel dan "
        "pertimbangan perancangannya.",
    )
    tabel(
        doc,
        ["No.", "Tabel", "Fungsi", "Catatan Perancangan"],
        [
            ["1", "users",
             "Menyimpan akun admin, kasir, dan pelanggan.",
             "Email bersifat unik. Kolom role menggunakan ENUM tiga nilai. Kolom "
             "is_active dipakai untuk menahan akun kasir sampai disetujui dan untuk "
             "menonaktifkan akun."],
            ["2", "categories",
             "Menyimpan kategori produk.",
             "Nama kategori bersifat unik agar pengelompokan menu tidak berulang."],
            ["3", "products",
             "Menyimpan produk beserta harga, stok, gambar, dan status ketersediaan.",
             "Harga dan stok memiliki constraint CHECK tidak negatif. Kolom gambar "
             "menyimpan URL Cloudinary. Indeks id_category mempercepat penyaringan."],
            ["4", "orders",
             "Menyimpan transaksi atau pesanan.",
             "Nomor transaksi bersifat unik. Status dan metode pembayaran menggunakan "
             "ENUM. Indeks pada id_user, created_at, dan status mempercepat riwayat dan "
             "laporan."],
            ["5", "order_details",
             "Menyimpan rincian produk pada setiap transaksi.",
             "Harga satuan dan subtotal disimpan agar nilai transaksi lama tidak berubah "
             "ketika harga produk diperbarui. Kombinasi id_order dan id_product bersifat "
             "unik."],
        ],
        lebar=[1.1, 3.0, 5.4, 6.8],
        judul="Ringkasan Tabel Basis Data",
        ukuran=10,
    )
    paragraf(
        doc,
        "Beberapa kolom ditambahkan setelah basis data awal dibuat, yaitu perluasan nilai "
        "role menjadi admin, kasir, dan user. Perubahan tersebut dilakukan menggunakan "
        "pernyataan ALTER TABLE pada berkas struktur basis data sehingga data yang sudah "
        "ada tetap dipertahankan. Kolom total_harga pada tabel orders dan kolom subtotal "
        "pada tabel order_details bersifat penyimpanan nilai hasil perhitungan, bukan "
        "kolom turunan otomatis, agar nilai transaksi tetap dapat diaudit walaupun harga "
        "produk berubah.",
    )

    # ---------------------------------------------------------------- component
    subbab(doc, "4.1.7 Component Diagram")
    paragraf(
        doc,
        "Component Diagram menggambarkan komponen utama Aplikasi Brewly beserta hubungan "
        "ketergantungannya. Komponen dikelompokkan menjadi tiga bagian, yaitu client, "
        "backend, dan layanan eksternal.",
    )
    gambar(doc, PNG / "21-component.png", "4.21",
           "Component Diagram Aplikasi Brewly")
    paragraf(
        doc,
        "Penjelasan: aplikasi Flutter terdiri dari komponen halaman per peran, ApiService "
        "sebagai penghubung HTTP, Session untuk penyimpanan token, dan Cart untuk "
        "keranjang. ApiService bergantung pada REST API backend. REST API meneruskan "
        "permintaan ke komponen autentikasi, pengelolaan produk, pengelolaan kategori, "
        "pengelolaan transaksi, pengelolaan akun, serta dashboard dan laporan. Komponen "
        "pengelolaan produk bergantung pada middleware unggah yang meneruskan gambar ke "
        "Cloudinary. Seluruh komponen backend bergantung pada basis data MySQL.",
    )

    # --------------------------------------------------------------- deployment
    subbab(doc, "4.1.8 Deployment Diagram")
    paragraf(
        doc,
        "Deployment Diagram menggambarkan penempatan komponen sistem pada lingkungan "
        "pengguna, server aplikasi, layanan gambar, dan basis data. Diagram ini "
        "membedakan lingkungan pengembangan lokal yang benar-benar digunakan untuk "
        "pengujian dengan lingkungan produksi yang telah disiapkan.",
    )
    gambar(doc, PNG / "22-deployment.png", "4.22",
           "Deployment Diagram Aplikasi Brewly")
    paragraf(
        doc,
        "Penjelasan: aplikasi client dijalankan pada peramban sebagai Flutter Web, pada "
        "perangkat Android, atau pada komputer Windows. Backend dijalankan sebagai proses "
        "Node.js pada komputer pengembangan untuk keperluan pengujian, dan telah disiapkan "
        "sebagai serverless function pada hosting. Basis data MySQL pada lingkungan "
        "pengembangan berada pada komputer yang sama dengan backend, sedangkan pada "
        "lingkungan produksi menggunakan penyedia basis data terkelola. Gambar produk "
        "disimpan pada Cloudinary dan diakses melalui URL publik.",
    )
    paragraf(
        doc,
        "Kondisi deployment per 3 Desember 2026 adalah sebagai berikut: alamat produksi "
        "backend menjawab permintaan pada alamat akar dengan status 200 dan pesan Brewly "
        "API is running, tetapi seluruh permintaan pada jalur /api mengembalikan status "
        "404. Hal ini menunjukkan bahwa berkas aplikasi Express telah berjalan, sedangkan "
        "penyaluran permintaan ke jalur API belum tersedia pada konfigurasi hosting yang "
        "dipakai. Lingkungan pengembangan lokal dengan basis data brewly_db berjalan "
        "normal. Dengan demikian, deployment produksi masih berstatus sebagian dan belum "
        "dapat dipakai sebagai lingkungan aplikasi secara utuh.",
    )

    # -------------------------------------------------------------- state machine
    subbab(doc, "4.1.9 State Machine Diagram")
    paragraf(
        doc,
        "State Machine Diagram menggambarkan perubahan status transaksi pada Aplikasi "
        "Brewly. Diagram ini ditambahkan karena status transaksi menentukan tindakan yang "
        "boleh dilakukan admin dan kasir, serta memengaruhi perhitungan laporan penjualan.",
    )
    gambar(doc, PNG / "23-state-order.png", "4.23",
           "State Machine Diagram Status Transaksi")
    paragraf(
        doc,
        "Penjelasan: transaksi selalu dibuat dengan status pending. Dari status tersebut "
        "transaksi dapat berpindah ke paid ketika pembayaran diproses, atau ke cancelled "
        "ketika dibatalkan. Kedua status tersebut bersifat final sehingga permintaan "
        "perubahan berikutnya ditolak dengan status 409. Pembatalan mengembalikan stok "
        "seluruh produk pada transaksi, sedangkan pemrosesan pembayaran tidak mengubah "
        "stok karena stok telah dikurangi saat transaksi dibuat.",
    )

    # ------------------------------------------------------------------ repository
    subbab(doc, "4.2 Struktur Repository dan Branching GitHub")
    paragraf(
        doc,
        "Pengembangan Aplikasi Brewly menggunakan GitHub sebagai media penyimpanan dan "
        "pengelolaan source code. Repository aplikasi Flutter dan repository backend "
        "dibuat terpisah karena kedua komponen dikembangkan dengan teknologi, "
        "ketergantungan, dan proses rilis yang berbeda.",
    )
    paragraf(
        doc,
        "Repository Flutter digunakan untuk menyimpan source code aplikasi, sedangkan "
        "repository backend digunakan untuk menyimpan source code REST API yang "
        "menghubungkan aplikasi dengan basis data. Kedua repository menggunakan branch "
        "utama main.",
    )

    subbab(doc, "4.2.1 Repository Aplikasi Flutter", level=3)
    paragraf(
        doc,
        "Repository aplikasi Flutter beralamat pada "
        "https://github.com/zamm57729-pixel/brewly-frontend dan berisi lima commit. "
        "Struktur folder utama aplikasi adalah sebagai berikut:",
    )
    tabel(
        doc,
        ["No.", "Folder / Berkas", "Isi"],
        [
            ["1", "lib/main.dart", "Titik masuk aplikasi, pemeriksaan sesi, dan pengarahan "
                                    "halaman awal."],
            ["2", "lib/config/api_config.dart",
             "Penentuan alamat backend sesuai platform dan pembentukan URL gambar."],
            ["3", "lib/models/", "Model User, Category, Product, Order, dan AuthResult."],
            ["4", "lib/services/api_service.dart", "Seluruh pemanggilan REST API."],
            ["5", "lib/services/session.dart",
             "Penyimpanan token dan data pengguna pada SharedPreferences."],
            ["6", "lib/services/cart.dart", "Keranjang belanja pada memori aplikasi."],
            ["7", "lib/screens/",
             "Dua puluh satu halaman aplikasi untuk peran admin, kasir, dan pelanggan."],
            ["8", "lib/widgets/", "Komponen tampilan yang dipakai berulang."],
            ["9", "lib/utils/", "Tema warna serta format rupiah, tanggal, dan status."],
            ["10", "test/widget_test.dart", "Pengujian halaman login, format rupiah, URL "
                                            "gambar, dan metadata unggahan gambar."],
            ["11", "pubspec.yaml", "Deklarasi ketergantungan dan aset aplikasi."],
        ],
        lebar=[1.1, 4.8, 10.4],
        judul="Struktur Repository Aplikasi Flutter",
        ukuran=10,
    )
    paragraf(
        doc,
        "Ketergantungan utama aplikasi adalah paket http untuk permintaan HTTP, "
        "shared_preferences untuk penyimpanan sesi, intl untuk pemformatan tanggal dan "
        "angka, image_picker untuk pemilihan gambar produk, serta cupertino_icons untuk "
        "ikon. Aplikasi juga memuat berkas huruf DM Serif Display sebagai huruf judul.",
    )

    subbab(doc, "4.2.2 Repository Backend", level=3)
    paragraf(
        doc,
        "Repository backend beralamat pada "
        "https://github.com/zamm57729-pixel/brewly-backend dan berisi empat commit. "
        "Struktur folder utama backend adalah sebagai berikut:",
    )
    tabel(
        doc,
        ["No.", "Folder / Berkas", "Isi"],
        [
            ["1", "server.js",
             "Inisialisasi Express, CORS, penyajian folder unggahan, pendaftaran seluruh "
             "rute, penanganan galat, dan penjalanan server."],
            ["2", "api/index.js",
             "Pembungkus aplikasi Express sebagai serverless function."],
            ["3", "config/database.js",
             "Connection pool mysql2 dengan pengaturan SSL opsional."],
            ["4", "config/cloudinary.js",
             "Konfigurasi Cloudinary, unggah gambar, dan penghapusan gambar."],
            ["5", "middleware/auth.js",
             "verifyToken dan allowRoles untuk pemeriksaan token serta peran."],
            ["6", "middleware/upload.js",
             "Middleware multer dengan batas tipe dan ukuran berkas."],
            ["7", "routes/",
             "Tujuh berkas rute, yaitu auth, category, product, order, user, dashboard, "
             "dan report."],
            ["8", "controllers/",
             "Tujuh controller yang memuat logika pengelolaan data dan transaksi."],
            ["9", "seed-admin.js", "Pembuatan akun admin awal."],
            ["10", "API_ROLE_ACCESS.md", "Dokumentasi kontrak API dan hak akses per peran."],
            ["11", "API_TESTING.md", "Panduan pengujian endpoint secara manual."],
            ["12", "netlify.toml dan netlify/function/",
             "Konfigurasi deployment sebagai serverless function."],
            ["13", "certs/", "Berkas sertifikat untuk koneksi SSL basis data."],
            ["14", "uploads/", "Folder gambar lama yang masih dipertahankan untuk "
                               "kompatibilitas."],
        ],
        lebar=[1.1, 4.8, 10.4],
        judul="Struktur Repository Backend",
        ukuran=10,
    )
    paragraf(
        doc,
        "Ketergantungan backend adalah express sebagai kerangka aplikasi, mysql2 sebagai "
        "penggerak basis data, jsonwebtoken untuk pembuatan dan pemeriksaan token, bcryptjs "
        "untuk hash kata sandi, multer untuk penanganan unggahan, cloudinary untuk "
        "penyimpanan gambar, cors untuk pengaturan akses lintas domain, dotenv untuk "
        "pembacaan berkas environment, dan serverless-http untuk pembungkusan aplikasi "
        "sebagai function.",
    )

    subbab(doc, "4.2.3 Proses Branching", level=3)
    paragraf(
        doc,
        "Proses branching digunakan untuk memisahkan pengembangan fitur dari branch utama. "
        "Pada kondisi repository saat dokumen ini disusun, kedua repository hanya memiliki "
        "branch main, baik pada repository lokal maupun pada repository remote. Branch "
        "fitur belum dibuat, sehingga riwayat perubahan tercatat langsung pada branch "
        "utama.",
    )
    tabel(
        doc,
        ["No.", "Repository", "Branch Tersedia", "Jumlah Commit", "Alur yang Direncanakan"],
        [
            ["1", "brewly-frontend", "main", "5",
             "main → feature/flutter → Pull Request → main"],
            ["2", "brewly-backend", "main", "4",
             "main → feature/backend → Pull Request → main"],
        ],
        lebar=[1.1, 3.7, 4.0, 2.6, 4.9],
        judul="Kondisi Branch dan Rencana Alur Branching",
        ukuran=10,
    )
    paragraf(
        doc,
        "Alur branching yang direncanakan adalah sebagai berikut:",
    )
    daftar(doc, [
        "Branch main menyimpan versi source code yang dianggap stabil.",
        "Branch fitur dibuat dari main dengan nama yang menjelaskan pekerjaan, misalnya "
        "feature/flutter untuk aplikasi dan feature/backend untuk REST API.",
        "Perubahan dikembangkan dan diuji pada branch fitur.",
        "Setelah pengujian selesai, branch fitur digabungkan ke main melalui Pull Request "
        "sehingga perubahan dapat ditinjau sebelum diterima.",
        "Apabila ditemukan kesalahan setelah penggabungan, perbaikan dilakukan melalui "
        "branch fitur baru agar branch main tetap dapat digunakan.",
    ])
    paragraf(
        doc,
        "Riwayat commit kedua repository menunjukkan tahapan pekerjaan yang dilakukan, "
        "yaitu commit awal pada 28 November 2026, penambahan build web dan perbaikan "
        "koneksi API pada 30 November 2026, serta perbaikan penanganan koneksi basis data "
        "tanpa SSL dan perbaikan lain pada 1 Desember 2026.",
    )

    subbab(doc, "4.2.4 Kondisi Deployment", level=3)
    paragraf(
        doc,
        "Backend telah disiapkan untuk dijalankan sebagai serverless function melalui "
        "berkas netlify.toml, folder netlify/function, dan berkas api/index.js yang "
        "membungkus aplikasi Express. Selain itu, alamat produksi pada aplikasi Flutter "
        "diarahkan ke alamat backend pada Vercel.",
    )
    tabel(
        doc,
        ["No.", "Lingkungan", "Alamat", "Kondisi Pengujian"],
        [
            ["1", "Pengembangan lokal", "http://localhost:5000",
             "Berjalan normal. Seluruh endpoint yang diuji memberi respons sesuai harapan, "
             "termasuk koneksi ke basis data brewly_db."],
            ["2", "Produksi Vercel", "https://brewly-backend.vercel.app",
             "Alamat akar menjawab 200 dengan pesan Brewly API is running, tetapi seluruh "
             "jalur /api mengembalikan 404."],
            ["3", "Android emulator", "http://10.0.2.2:5000",
             "Alamat bawaan pada aplikasi untuk emulator; memerlukan backend lokal yang "
             "berjalan."],
            ["4", "Perangkat Android fisik", "http://alamat-ip-komputer:5000",
             "Perlu pengaturan alamat IP komputer pada berkas api_config.dart dan jaringan "
             "yang sama."],
        ],
        lebar=[1.1, 3.3, 5.2, 6.7],
        judul="Kondisi Lingkungan Deployment",
        ukuran=10,
    )
    paragraf(
        doc,
        "Berdasarkan hasil pemeriksaan tersebut, deployment produksi belum dapat dinyatakan "
        "selesai. Penyebab yang paling mungkin adalah belum tersedianya konfigurasi "
        "penyaluran permintaan ke fungsi serverless pada hosting yang dipakai. Perbaikan "
        "yang diperlukan adalah menambahkan berkas konfigurasi fungsi beserta aturan "
        "penulisan ulang alamat, kemudian melakukan deployment ulang dan memeriksa kembali "
        "setiap endpoint.",
    )
