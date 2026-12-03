const fs = require("fs");
const path = require("path");
const db = require("../config/database");
const {
    cloudinarySiap,
    unggahGambar,
    hapusGambarCloudinary
} = require("../config/cloudinary");

// Mengubah nilai kolom gambar menjadi URL lengkap yang bisa dipakai Flutter
const buatUrlGambar = (req, gambar) => {
    if (!gambar) return null;

    // Gambar baru disimpan sebagai secure_url Cloudinary (sudah URL lengkap)
    if (/^https?:\/\//i.test(gambar)) return gambar;

    // Gambar lama masih berupa path lokal /uploads/...
    return `${req.protocol}://${req.get("host")}${gambar}`;
};

// Menghapus file gambar lama yang masih tersimpan di folder uploads
const hapusFileGambarLokal = (gambar) => {
    if (!gambar) return;

    const filePath = path.join(__dirname, "..", gambar);

    if (fs.existsSync(filePath)) {
        fs.unlinkSync(filePath);
    }
};

// Menghapus gambar lama, baik yang ada di Cloudinary maupun di folder lokal
const hapusGambarLama = async (gambar) => {
    if (!gambar) return;

    if (/^https?:\/\//i.test(gambar)) {
        await hapusGambarCloudinary(gambar);
        return;
    }

    hapusFileGambarLokal(gambar);
};

// Menambahkan gambar_url ke setiap data produk
const tambahUrlGambar = (req, product) => {
    return {
        ...product,
        gambar_url: buatUrlGambar(req, product.gambar)
    };
};

const PESAN_CLOUDINARY_BELUM_SIAP =
    "Konfigurasi Cloudinary belum lengkap. Isi CLOUDINARY_CLOUD_NAME, CLOUDINARY_API_KEY, dan CLOUDINARY_API_SECRET di file .env.";

// GET /api/products
// GET /api/products?search=latte        -> mencari produk berdasarkan nama
// GET /api/products?id_category=1       -> filter produk berdasarkan kategori
// GET /api/products?id_category=1&search=latte
const getAllProducts = async (req, res) => {
    try {
        const search = req.query.search ? String(req.query.search).trim() : "";
        const idCategory = req.query.id_category ? Number(req.query.id_category) : null;

        if (idCategory !== null && (!Number.isInteger(idCategory) || idCategory <= 0)) {
            return res.status(400).json({ message: "Filter id_category tidak valid" });
        }

        let query = `
            SELECT p.*, c.nama_kategori
            FROM products p
            JOIN categories c ON p.id_category = c.id_category
        `;
        const kondisi = [];
        const params = [];

        if (search !== "") {
            kondisi.push("p.nama_produk LIKE ?");
            params.push(`%${search}%`);
        }

        if (idCategory !== null) {
            kondisi.push("p.id_category = ?");
            params.push(idCategory);
        }

        if (kondisi.length > 0) {
            query += " WHERE " + kondisi.join(" AND ");
        }

        query += " ORDER BY p.id_product ASC";

        const [rows] = await db.query(query, params);

        return res.status(200).json({
            message: "Berhasil mengambil data produk",
            data: rows.map((row) => tambahUrlGambar(req, row))
        });
    } catch (error) {
        console.error("Get products error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// GET /api/products/:id
const getProductById = async (req, res) => {
    try {
        const { id } = req.params;

        const [rows] = await db.query(
            `SELECT p.*, c.nama_kategori
             FROM products p
             JOIN categories c ON p.id_category = c.id_category
             WHERE p.id_product = ?`,
            [id]
        );

        if (rows.length === 0) {
            return res.status(404).json({ message: "Produk tidak ditemukan" });
        }

        return res.status(200).json({
            message: "Berhasil mengambil detail produk",
            data: tambahUrlGambar(req, rows[0])
        });
    } catch (error) {
        console.error("Get product error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// POST /api/products (multipart/form-data, gambar opsional)
const createProduct = async (req, res) => {
    try {
        const { id_category, nama_produk, deskripsi, harga, stok, is_available } = req.body;

        // 1. Validasi input wajib (dilakukan sebelum upload ke Cloudinary)
        if (!nama_produk || nama_produk.trim() === "") {
            return res.status(400).json({ message: "Nama produk wajib diisi" });
        }

        if (!id_category) {
            return res.status(400).json({ message: "Kategori produk wajib dipilih" });
        }

        const hargaAngka = Number(harga);
        if (harga === undefined || harga === "" || isNaN(hargaAngka) || hargaAngka < 0) {
            return res.status(400).json({ message: "Harga wajib berupa angka dan tidak boleh negatif" });
        }

        const stokAngka = stok === undefined || stok === "" ? 0 : Number(stok);
        if (isNaN(stokAngka) || stokAngka < 0) {
            return res.status(400).json({ message: "Stok wajib berupa angka dan tidak boleh negatif" });
        }

        // 2. Pastikan kategori yang dipilih benar-benar ada
        const [kategori] = await db.query(
            "SELECT id_category FROM categories WHERE id_category = ?",
            [id_category]
        );

        if (kategori.length === 0) {
            return res.status(400).json({ message: "Kategori yang dipilih tidak ditemukan" });
        }

        // 3. Unggah gambar ke Cloudinary (jika ada)
        let gambar = null;

        if (req.file) {
            if (!cloudinarySiap()) {
                console.error("Create product: kredensial Cloudinary belum lengkap");
                return res.status(500).json({ message: PESAN_CLOUDINARY_BELUM_SIAP });
            }

            try {
                const hasil = await unggahGambar(req.file.buffer);
                gambar = hasil.secure_url;
            } catch (error) {
                console.error("Upload Cloudinary error:", error.http_code || "-", error.name, error.message);
                return res.status(500).json({
                    message: "Gagal mengunggah gambar ke Cloudinary: " + (error.message || "penyebab tidak diketahui")
                });
            }
        }

        // 4. Simpan produk
        const tersedia = is_available === undefined || is_available === "" ? 1 : Number(is_available);

        let result;
        try {
            [result] = await db.query(
                `INSERT INTO products
                 (id_category, nama_produk, deskripsi, harga, stok, gambar, is_available)
                 VALUES (?, ?, ?, ?, ?, ?, ?)`,
                [
                    id_category,
                    nama_produk.trim(),
                    deskripsi || null,
                    hargaAngka,
                    stokAngka,
                    gambar,
                    tersedia ? 1 : 0
                ]
            );
        } catch (error) {
            // Simpan produk gagal -> jangan tinggalkan gambar yatim di Cloudinary
            if (gambar) await hapusGambarCloudinary(gambar);
            throw error;
        }

        const [rows] = await db.query(
            "SELECT * FROM products WHERE id_product = ?",
            [result.insertId]
        );

        return res.status(201).json({
            message: "Produk berhasil ditambahkan",
            data: tambahUrlGambar(req, rows[0])
        });
    } catch (error) {
        console.error("Create product error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// PUT /api/products/:id (multipart/form-data, gambar opsional)
const updateProduct = async (req, res) => {
    try {
        const { id } = req.params;
        const { id_category, nama_produk, deskripsi, harga, stok, is_available } = req.body;

        const [rows] = await db.query(
            "SELECT * FROM products WHERE id_product = ?",
            [id]
        );

        if (rows.length === 0) {
            return res.status(404).json({ message: "Produk tidak ditemukan" });
        }

        const produkLama = rows[0];

        // 1. Validasi input
        if (!nama_produk || nama_produk.trim() === "") {
            return res.status(400).json({ message: "Nama produk wajib diisi" });
        }

        if (!id_category) {
            return res.status(400).json({ message: "Kategori produk wajib dipilih" });
        }

        const hargaAngka = Number(harga);
        if (harga === undefined || harga === "" || isNaN(hargaAngka) || hargaAngka < 0) {
            return res.status(400).json({ message: "Harga wajib berupa angka dan tidak boleh negatif" });
        }

        const stokAngka = stok === undefined || stok === "" ? produkLama.stok : Number(stok);
        if (isNaN(stokAngka) || stokAngka < 0) {
            return res.status(400).json({ message: "Stok wajib berupa angka dan tidak boleh negatif" });
        }

        const [kategori] = await db.query(
            "SELECT id_category FROM categories WHERE id_category = ?",
            [id_category]
        );

        if (kategori.length === 0) {
            return res.status(400).json({ message: "Kategori yang dipilih tidak ditemukan" });
        }

        // 2. Jika upload gambar baru, unggah dulu ke Cloudinary.
        // Jika tidak upload, gambar lama tetap dipakai (tidak error walau gambar lama bukan Cloudinary).
        let gambar = produkLama.gambar;
        let gambarBaru = null;

        if (req.file) {
            if (!cloudinarySiap()) {
                console.error("Update product: kredensial Cloudinary belum lengkap");
                return res.status(500).json({ message: PESAN_CLOUDINARY_BELUM_SIAP });
            }

            try {
                const hasil = await unggahGambar(req.file.buffer);
                gambarBaru = hasil.secure_url;
                gambar = gambarBaru;
            } catch (error) {
                console.error("Upload Cloudinary error:", error.http_code || "-", error.name, error.message);
                return res.status(500).json({
                    message: "Gagal mengunggah gambar ke Cloudinary: " + (error.message || "penyebab tidak diketahui")
                });
            }
        }

        const tersedia = is_available === undefined || is_available === ""
            ? produkLama.is_available
            : (Number(is_available) ? 1 : 0);

        try {
            await db.query(
                `UPDATE products
                 SET id_category = ?, nama_produk = ?, deskripsi = ?, harga = ?,
                     stok = ?, gambar = ?, is_available = ?
                 WHERE id_product = ?`,
                [
                    id_category,
                    nama_produk.trim(),
                    deskripsi || null,
                    hargaAngka,
                    stokAngka,
                    gambar,
                    tersedia,
                    id
                ]
            );
        } catch (error) {
            // Update gagal -> hapus gambar baru supaya tidak jadi file yatim
            if (gambarBaru) await hapusGambarCloudinary(gambarBaru);
            throw error;
        }

        // 3. Update berhasil -> hapus gambar lama (Cloudinary / folder lokal)
        if (gambarBaru) {
            await hapusGambarLama(produkLama.gambar);
        }

        const [updated] = await db.query(
            "SELECT * FROM products WHERE id_product = ?",
            [id]
        );

        return res.status(200).json({
            message: "Produk berhasil diperbarui",
            data: tambahUrlGambar(req, updated[0])
        });
    } catch (error) {
        console.error("Update product error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// DELETE /api/products/:id
const deleteProduct = async (req, res) => {
    try {
        const { id } = req.params;

        const [rows] = await db.query(
            "SELECT gambar FROM products WHERE id_product = ?",
            [id]
        );

        if (rows.length === 0) {
            return res.status(404).json({ message: "Produk tidak ditemukan" });
        }

        await db.query("DELETE FROM products WHERE id_product = ?", [id]);

        // Hapus gambar setelah produk benar-benar terhapus
        await hapusGambarLama(rows[0].gambar);

        return res.status(200).json({
            message: "Produk berhasil dihapus"
        });
    } catch (error) {
        // Error 1451 = produk sudah dipakai di detail transaksi
        if (error.errno === 1451) {
            return res.status(409).json({
                message: "Produk tidak bisa dihapus karena sudah ada di riwayat transaksi. Gunakan is_available = 0 untuk menonaktifkan produk."
            });
        }

        console.error("Delete product error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

module.exports = {
    getAllProducts,
    getProductById,
    createProduct,
    updateProduct,
    deleteProduct
};
