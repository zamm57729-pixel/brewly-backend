const bcrypt = require("bcryptjs");
const db = require("../config/database");

const emailValid = (email) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);

// Kolom yang boleh dikirim ke Flutter (password_hash tidak pernah dikirim)
const KOLOM_USER = "id_user, nama, email, role, is_active, created_at, updated_at";

// GET /api/users (admin)
// Query opsional: ?role=kasir&is_active=0&search=budi
// Dipakai admin untuk melihat daftar kasir, termasuk yang menunggu persetujuan.
const getAllUsers = async (req, res) => {
    try {
        const where = [];
        const params = [];

        if (req.query.role) {
            const role = String(req.query.role).toLowerCase();

            if (!["admin", "kasir", "user"].includes(role)) {
                return res.status(400).json({ message: "Filter role tidak valid" });
            }

            where.push("role = ?");
            params.push(role);
        }

        if (req.query.is_active !== undefined && req.query.is_active !== "") {
            const aktif = String(req.query.is_active);

            if (!["0", "1"].includes(aktif)) {
                return res.status(400).json({ message: "Filter is_active harus 0 atau 1" });
            }

            where.push("is_active = ?");
            params.push(Number(aktif));
        }

        if (req.query.search) {
            where.push("(nama LIKE ? OR email LIKE ?)");
            const keyword = `%${String(req.query.search).trim()}%`;
            params.push(keyword, keyword);
        }

        let query = `SELECT ${KOLOM_USER} FROM users`;

        if (where.length > 0) {
            query += " WHERE " + where.join(" AND ");
        }

        query += " ORDER BY created_at DESC, id_user DESC";

        const [rows] = await db.query(query, params);

        return res.status(200).json({
            message: "Berhasil mengambil data user",
            data: rows
        });
    } catch (error) {
        console.error("Get users error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// GET /api/users/:id (admin)
const getUserById = async (req, res) => {
    try {
        const [rows] = await db.query(
            `SELECT ${KOLOM_USER} FROM users WHERE id_user = ?`,
            [req.params.id]
        );

        if (rows.length === 0) {
            return res.status(404).json({ message: "User tidak ditemukan" });
        }

        return res.status(200).json({
            message: "Berhasil mengambil detail user",
            data: rows[0]
        });
    } catch (error) {
        console.error("Get user error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// POST /api/users (admin)
// Body: { nama, email, password, role } -> role hanya "kasir"
// Akun yang dibuat admin langsung aktif.
const createUser = async (req, res) => {
    try {
        const { nama, email, password } = req.body;
        const role = String(req.body.role || "kasir").trim().toLowerCase();

        if (role !== "kasir") {
            return res.status(400).json({
                message: "Admin hanya boleh membuat akun kasir dari endpoint ini. Akun admin dibuat lewat seeder."
            });
        }

        if (!nama || !email || !password) {
            return res.status(400).json({
                message: "Nama, email, dan password wajib diisi"
            });
        }

        const namaBersih = String(nama).trim();
        const emailBersih = String(email).trim().toLowerCase();

        if (namaBersih.length < 2 || namaBersih.length > 100) {
            return res.status(400).json({ message: "Nama harus 2 sampai 100 karakter" });
        }

        if (!emailValid(emailBersih)) {
            return res.status(400).json({ message: "Format email tidak valid" });
        }

        if (String(password).length < 6) {
            return res.status(400).json({ message: "Password minimal 6 karakter" });
        }

        const [existing] = await db.query(
            "SELECT id_user FROM users WHERE email = ?",
            [emailBersih]
        );

        if (existing.length > 0) {
            return res.status(409).json({ message: "Email sudah terdaftar" });
        }

        const password_hash = await bcrypt.hash(String(password), 10);

        const [result] = await db.query(
            "INSERT INTO users (nama, email, password_hash, role, is_active) VALUES (?, ?, ?, 'kasir', 1)",
            [namaBersih, emailBersih, password_hash]
        );

        const [rows] = await db.query(
            `SELECT ${KOLOM_USER} FROM users WHERE id_user = ?`,
            [result.insertId]
        );

        return res.status(201).json({
            message: "Akun kasir berhasil dibuat",
            data: rows[0]
        });
    } catch (error) {
        console.error("Create user error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// PUT /api/users/:id (admin)
// Body: { nama, email, password (opsional) }
// Dipakai admin untuk mengedit data kasir. Akun admin tidak bisa diubah dari sini.
const updateUser = async (req, res) => {
    try {
        const { id } = req.params;
        const { nama, email, password } = req.body;

        const [rows] = await db.query("SELECT * FROM users WHERE id_user = ?", [id]);

        if (rows.length === 0) {
            return res.status(404).json({ message: "User tidak ditemukan" });
        }

        const user = rows[0];

        if (user.role === "admin") {
            return res.status(403).json({
                message: "Akun admin tidak boleh diubah dari halaman pengelolaan kasir."
            });
        }

        if (!nama || !email) {
            return res.status(400).json({ message: "Nama dan email wajib diisi" });
        }

        const namaBersih = String(nama).trim();
        const emailBersih = String(email).trim().toLowerCase();

        if (namaBersih.length < 2 || namaBersih.length > 100) {
            return res.status(400).json({ message: "Nama harus 2 sampai 100 karakter" });
        }

        if (!emailValid(emailBersih)) {
            return res.status(400).json({ message: "Format email tidak valid" });
        }

        const [duplicate] = await db.query(
            "SELECT id_user FROM users WHERE email = ? AND id_user != ?",
            [emailBersih, id]
        );

        if (duplicate.length > 0) {
            return res.status(409).json({ message: "Email sudah dipakai akun lain" });
        }

        if (password !== undefined && password !== "") {
            if (String(password).length < 6) {
                return res.status(400).json({ message: "Password minimal 6 karakter" });
            }

            const password_hash = await bcrypt.hash(String(password), 10);

            await db.query(
                "UPDATE users SET nama = ?, email = ?, password_hash = ? WHERE id_user = ?",
                [namaBersih, emailBersih, password_hash, id]
            );
        } else {
            await db.query(
                "UPDATE users SET nama = ?, email = ? WHERE id_user = ?",
                [namaBersih, emailBersih, id]
            );
        }

        const [updated] = await db.query(
            `SELECT ${KOLOM_USER} FROM users WHERE id_user = ?`,
            [id]
        );

        return res.status(200).json({
            message: "Data user berhasil diperbarui",
            data: updated[0]
        });
    } catch (error) {
        console.error("Update user error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// PATCH /api/users/:id/status (admin)
// Body: { is_active: 0 | 1 }
// Dipakai untuk menyetujui kasir baru (is_active = 1) atau menonaktifkannya.
const updateUserStatus = async (req, res) => {
    try {
        const { id } = req.params;
        const { is_active } = req.body;

        if (is_active === undefined || !["0", "1", 0, 1, true, false].includes(is_active)) {
            return res.status(400).json({
                message: "is_active wajib dikirim dengan nilai 0 atau 1"
            });
        }

        const aktif = is_active === true || is_active === 1 || is_active === "1" ? 1 : 0;

        const [rows] = await db.query(
            "SELECT id_user, role FROM users WHERE id_user = ?",
            [id]
        );

        if (rows.length === 0) {
            return res.status(404).json({ message: "User tidak ditemukan" });
        }

        if (rows[0].role === "admin") {
            return res.status(403).json({
                message: "Status akun admin tidak boleh diubah dari halaman pengelolaan kasir."
            });
        }

        await db.query(
            "UPDATE users SET is_active = ? WHERE id_user = ?",
            [aktif, id]
        );

        const [updated] = await db.query(
            `SELECT ${KOLOM_USER} FROM users WHERE id_user = ?`,
            [id]
        );

        return res.status(200).json({
            message: aktif
                ? "Akun berhasil diaktifkan"
                : "Akun berhasil dinonaktifkan",
            data: updated[0]
        });
    } catch (error) {
        console.error("Update user status error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

module.exports = {
    getAllUsers,
    getUserById,
    createUser,
    updateUser,
    updateUserStatus
};
