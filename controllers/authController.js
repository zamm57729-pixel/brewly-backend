const bcrypt = require("bcryptjs");
const jwt = require("jsonwebtoken");
const db = require("../config/database");

// Role yang boleh dipilih di halaman register.
// Admin TIDAK boleh dibuat lewat register publik.
const ROLE_REGISTER = ["user", "kasir"];
const ROLE_LOGIN = ["admin", "kasir", "user"];

// Membuat token JWT dari data user.
// Token ini dikirim ke Flutter dan dipakai di header Authorization.
// role di dalam token selalu diambil dari database (bukan dari request Flutter).
const generateToken = (user) => {
    return jwt.sign(
        {
            id_user: user.id_user,
            email: user.email,
            role: user.role
        },
        process.env.JWT_SECRET,
        { expiresIn: "1d" }
    );
};

const emailValid = (email) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);

// POST /api/auth/register
// Body: { nama, email, password, role }  -> role hanya "user" atau "kasir"
const register = async (req, res) => {
    try {
        const { nama, email, password } = req.body;
        const roleDiminta = String(req.body.role || "user").trim().toLowerCase();

        // 1. Validasi input
        if (!nama || !email || !password) {
            return res.status(400).json({
                message: "Nama, email, dan password wajib diisi"
            });
        }

        if (!ROLE_REGISTER.includes(roleDiminta)) {
            return res.status(400).json({
                message: "Role tidak valid. Register publik hanya untuk role user atau kasir."
            });
        }

        const namaBersih = String(nama).trim();

        if (namaBersih.length < 2 || namaBersih.length > 100) {
            return res.status(400).json({
                message: "Nama harus 2 sampai 100 karakter"
            });
        }

        if (!emailValid(String(email).trim())) {
            return res.status(400).json({
                message: "Format email tidak valid"
            });
        }

        if (String(password).length < 6) {
            return res.status(400).json({
                message: "Password minimal 6 karakter"
            });
        }

        const emailBersih = String(email).trim().toLowerCase();

        // 2. Cek apakah email sudah dipakai
        const [existing] = await db.query(
            "SELECT id_user FROM users WHERE email = ?",
            [emailBersih]
        );

        if (existing.length > 0) {
            return res.status(409).json({
                message: "Email sudah terdaftar"
            });
        }

        // 3. Hash password sebelum disimpan (tidak pernah simpan plaintext)
        const password_hash = await bcrypt.hash(String(password), 10);

        // User langsung aktif. Kasir harus disetujui admin dulu (is_active = 0).
        const isActive = roleDiminta === "user" ? 1 : 0;

        const [result] = await db.query(
            "INSERT INTO users (nama, email, password_hash, role, is_active) VALUES (?, ?, ?, ?, ?)",
            [namaBersih, emailBersih, password_hash, roleDiminta, isActive]
        );

        const user = {
            id_user: result.insertId,
            nama: namaBersih,
            email: emailBersih,
            role: roleDiminta,
            is_active: isActive
        };

        // Kasir belum boleh login, jadi token tidak diberikan.
        if (roleDiminta === "kasir") {
            return res.status(201).json({
                message: "Pendaftaran kasir berhasil. Akun menunggu persetujuan admin sebelum bisa digunakan.",
                data: {
                    user,
                    status: "menunggu_persetujuan",
                    token: null
                }
            });
        }

        return res.status(201).json({
            message: "Register berhasil",
            data: {
                user,
                token: generateToken(user)
            }
        });
    } catch (error) {
        console.error("Register error:", error.message);
        return res.status(500).json({
            message: "Terjadi kesalahan pada server"
        });
    }
};

// POST /api/auth/login
// Body: { email, password, role } -> role yang dipilih di halaman login
const login = async (req, res) => {
    try {
        const { email, password } = req.body;
        const roleDipilih = String(req.body.role || "").trim().toLowerCase();

        if (!email || !password) {
            return res.status(400).json({
                message: "Email dan password wajib diisi"
            });
        }

        if (!ROLE_LOGIN.includes(roleDipilih)) {
            return res.status(400).json({
                message: "Role wajib dipilih: admin, kasir, atau user"
            });
        }

        const [rows] = await db.query(
            "SELECT * FROM users WHERE email = ?",
            [String(email).trim().toLowerCase()]
        );

        // Pesan sengaja disamakan supaya tidak membocorkan email mana yang terdaftar
        if (rows.length === 0) {
            return res.status(401).json({
                message: "Email atau password salah"
            });
        }

        const user = rows[0];

        const passwordCocok = await bcrypt.compare(String(password), user.password_hash);

        if (!passwordCocok) {
            return res.status(401).json({
                message: "Email atau password salah"
            });
        }

        // Role asli dari database dibandingkan dengan role yang dipilih di Flutter.
        // Pilihan role dari Flutter tidak pernah dipakai untuk menentukan hak akses.
        if (user.role !== roleDipilih) {
            return res.status(403).json({
                message: `Role yang dipilih tidak sesuai. Akun ini terdaftar sebagai ${user.role}.`
            });
        }

        if (!user.is_active) {
            const pesan = user.role === "kasir"
                ? "Akun kasir Anda masih menunggu persetujuan admin."
                : "Akun tidak aktif. Hubungi admin.";

            return res.status(403).json({ message: pesan });
        }

        const dataUser = {
            id_user: user.id_user,
            nama: user.nama,
            email: user.email,
            role: user.role
        };

        return res.status(200).json({
            message: "Login berhasil",
            data: {
                user: dataUser,
                token: generateToken(dataUser)
            }
        });
    } catch (error) {
        console.error("Login error:", error.message);
        return res.status(500).json({
            message: "Terjadi kesalahan pada server"
        });
    }
};

// GET /api/auth/profile (butuh token)
const getProfile = async (req, res) => {
    try {
        // id_user diambil dari token, bukan dari request body
        const [rows] = await db.query(
            "SELECT id_user, nama, email, role, is_active, created_at FROM users WHERE id_user = ?",
            [req.user.id_user]
        );

        if (rows.length === 0) {
            return res.status(404).json({
                message: "User tidak ditemukan"
            });
        }

        return res.status(200).json({
            message: "Berhasil mengambil profile",
            data: rows[0]
        });
    } catch (error) {
        console.error("Get profile error:", error.message);
        return res.status(500).json({
            message: "Terjadi kesalahan pada server"
        });
    }
};

// PUT /api/auth/profile (butuh token)
// Body: { nama, email }
const updateProfile = async (req, res) => {
    try {
        const { nama, email } = req.body;

        if (!nama || !email) {
            return res.status(400).json({
                message: "Nama dan email wajib diisi"
            });
        }

        const namaBersih = String(nama).trim();
        const emailBersih = String(email).trim().toLowerCase();

        if (namaBersih.length < 2 || namaBersih.length > 100) {
            return res.status(400).json({
                message: "Nama harus 2 sampai 100 karakter"
            });
        }

        if (!emailValid(emailBersih)) {
            return res.status(400).json({
                message: "Format email tidak valid"
            });
        }

        const [duplicate] = await db.query(
            "SELECT id_user FROM users WHERE email = ? AND id_user != ?",
            [emailBersih, req.user.id_user]
        );

        if (duplicate.length > 0) {
            return res.status(409).json({
                message: "Email sudah dipakai akun lain"
            });
        }

        await db.query(
            "UPDATE users SET nama = ?, email = ? WHERE id_user = ?",
            [namaBersih, emailBersih, req.user.id_user]
        );

        return res.status(200).json({
            message: "Profile berhasil diperbarui",
            data: {
                id_user: req.user.id_user,
                nama: namaBersih,
                email: emailBersih,
                role: req.user.role
            }
        });
    } catch (error) {
        console.error("Update profile error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// PUT /api/auth/password (butuh token)
// Body: { password_lama, password_baru }
const changePassword = async (req, res) => {
    try {
        const { password_lama, password_baru } = req.body;

        if (!password_lama || !password_baru) {
            return res.status(400).json({
                message: "Password lama dan password baru wajib diisi"
            });
        }

        if (String(password_baru).length < 6) {
            return res.status(400).json({
                message: "Password baru minimal 6 karakter"
            });
        }

        const [rows] = await db.query(
            "SELECT password_hash FROM users WHERE id_user = ?",
            [req.user.id_user]
        );

        if (rows.length === 0) {
            return res.status(404).json({ message: "User tidak ditemukan" });
        }

        const cocok = await bcrypt.compare(String(password_lama), rows[0].password_hash);

        if (!cocok) {
            return res.status(401).json({
                message: "Password lama salah"
            });
        }

        const password_hash = await bcrypt.hash(String(password_baru), 10);

        await db.query(
            "UPDATE users SET password_hash = ? WHERE id_user = ?",
            [password_hash, req.user.id_user]
        );

        return res.status(200).json({
            message: "Password berhasil diubah. Silakan login ulang."
        });
    } catch (error) {
        console.error("Change password error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// POST /api/auth/logout
// JWT bersifat stateless, jadi logout dilakukan di sisi Flutter dengan menghapus token
const logout = async (req, res) => {
    return res.status(200).json({
        message: "Logout berhasil. Silakan hapus token di aplikasi."
    });
};

module.exports = {
    register,
    login,
    getProfile,
    updateProfile,
    changePassword,
    logout
};
