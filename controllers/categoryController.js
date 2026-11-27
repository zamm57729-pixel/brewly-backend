const db = require("../config/database");

// GET /api/categories
const getAllCategories = async (req, res) => {
    try {
        const [rows] = await db.query(
            "SELECT * FROM categories ORDER BY id_category ASC"
        );

        return res.status(200).json({
            message: "Berhasil mengambil data kategori",
            data: rows
        });
    } catch (error) {
        console.error("Get categories error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// GET /api/categories/:id
const getCategoryById = async (req, res) => {
    try {
        const { id } = req.params;

        const [rows] = await db.query(
            "SELECT * FROM categories WHERE id_category = ?",
            [id]
        );

        if (rows.length === 0) {
            return res.status(404).json({ message: "Kategori tidak ditemukan" });
        }

        return res.status(200).json({
            message: "Berhasil mengambil detail kategori",
            data: rows[0]
        });
    } catch (error) {
        console.error("Get category error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// POST /api/categories
const createCategory = async (req, res) => {
    try {
        const { nama_kategori, deskripsi } = req.body;

        if (!nama_kategori || nama_kategori.trim() === "") {
            return res.status(400).json({
                message: "Nama kategori wajib diisi"
            });
        }

        const nama = nama_kategori.trim();

        // Nama kategori di database bersifat UNIQUE, jadi dicek dulu
        const [existing] = await db.query(
            "SELECT id_category FROM categories WHERE nama_kategori = ?",
            [nama]
        );

        if (existing.length > 0) {
            return res.status(409).json({
                message: "Nama kategori sudah ada"
            });
        }

        const [result] = await db.query(
            "INSERT INTO categories (nama_kategori, deskripsi) VALUES (?, ?)",
            [nama, deskripsi || null]
        );

        const [rows] = await db.query(
            "SELECT * FROM categories WHERE id_category = ?",
            [result.insertId]
        );

        return res.status(201).json({
            message: "Kategori berhasil ditambahkan",
            data: rows[0]
        });
    } catch (error) {
        console.error("Create category error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// PUT /api/categories/:id
const updateCategory = async (req, res) => {
    try {
        const { id } = req.params;
        const { nama_kategori, deskripsi } = req.body;

        if (!nama_kategori || nama_kategori.trim() === "") {
            return res.status(400).json({
                message: "Nama kategori wajib diisi"
            });
        }

        const [rows] = await db.query(
            "SELECT * FROM categories WHERE id_category = ?",
            [id]
        );

        if (rows.length === 0) {
            return res.status(404).json({ message: "Kategori tidak ditemukan" });
        }

        const nama = nama_kategori.trim();

        // Pastikan nama baru tidak dipakai kategori lain
        const [duplicate] = await db.query(
            "SELECT id_category FROM categories WHERE nama_kategori = ? AND id_category != ?",
            [nama, id]
        );

        if (duplicate.length > 0) {
            return res.status(409).json({
                message: "Nama kategori sudah dipakai kategori lain"
            });
        }

        await db.query(
            "UPDATE categories SET nama_kategori = ?, deskripsi = ? WHERE id_category = ?",
            [nama, deskripsi || null, id]
        );

        const [updated] = await db.query(
            "SELECT * FROM categories WHERE id_category = ?",
            [id]
        );

        return res.status(200).json({
            message: "Kategori berhasil diperbarui",
            data: updated[0]
        });
    } catch (error) {
        console.error("Update category error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// DELETE /api/categories/:id
const deleteCategory = async (req, res) => {
    try {
        const { id } = req.params;

        const [rows] = await db.query(
            "SELECT id_category FROM categories WHERE id_category = ?",
            [id]
        );

        if (rows.length === 0) {
            return res.status(404).json({ message: "Kategori tidak ditemukan" });
        }

        await db.query("DELETE FROM categories WHERE id_category = ?", [id]);

        return res.status(200).json({
            message: "Kategori berhasil dihapus"
        });
    } catch (error) {
        // Error 1451 = data masih dipakai di tabel lain (foreign key)
        if (error.errno === 1451) {
            return res.status(409).json({
                message: "Kategori tidak bisa dihapus karena masih dipakai oleh produk"
            });
        }

        console.error("Delete category error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

module.exports = {
    getAllCategories,
    getCategoryById,
    createCategory,
    updateCategory,
    deleteCategory
};
