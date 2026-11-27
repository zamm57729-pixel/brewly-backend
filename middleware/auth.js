const jwt = require("jsonwebtoken");
const db = require("../config/database");

// Daftar role yang valid di sistem Brewly
const ROLES = ["admin", "kasir", "user"];

// Middleware untuk memeriksa token JWT dari header Authorization
// Format header: Authorization: Bearer <token>
//
// Role TIDAK dipercaya dari token saja. Setelah token valid, data user
// diambil ulang dari database supaya:
// - perubahan role langsung berlaku,
// - akun yang dinonaktifkan admin langsung kehilangan akses,
// - token lama tidak bisa dipakai setelah akun tidak aktif.
const verifyToken = async (req, res, next) => {
    const authHeader = req.headers.authorization;

    if (!authHeader || !authHeader.startsWith("Bearer ")) {
        return res.status(401).json({
            message: "Token tidak ditemukan. Silakan login terlebih dahulu."
        });
    }

    const token = authHeader.split(" ")[1];

    let decoded;
    try {
        decoded = jwt.verify(token, process.env.JWT_SECRET);
    } catch (error) {
        return res.status(401).json({
            message: "Token tidak valid atau sudah kedaluwarsa. Silakan login ulang."
        });
    }

    try {
        const [rows] = await db.query(
            "SELECT id_user, nama, email, role, is_active FROM users WHERE id_user = ?",
            [decoded.id_user]
        );

        if (rows.length === 0) {
            return res.status(401).json({
                message: "Akun tidak ditemukan. Silakan login ulang."
            });
        }

        const user = rows[0];

        if (!ROLES.includes(user.role)) {
            return res.status(403).json({
                message: "Role akun tidak valid. Hubungi admin."
            });
        }

        if (!user.is_active) {
            return res.status(403).json({
                message: "Akun tidak aktif. Hubungi admin."
            });
        }

        // Hasil dari database disimpan di req.user agar dipakai controller
        req.user = user;
        return next();
    } catch (error) {
        console.error("Verify token error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// Membuat middleware pembatas role.
// Contoh: allowRoles("admin", "kasir")
const allowRoles = (...roles) => {
    return (req, res, next) => {
        if (!req.user) {
            return res.status(401).json({
                message: "Token tidak ditemukan. Silakan login terlebih dahulu."
            });
        }

        if (!roles.includes(req.user.role)) {
            const pesan = roles.length === 1
                ? `Akses ditolak. Endpoint ini hanya untuk ${roles[0]}.`
                : `Akses ditolak. Endpoint ini hanya untuk ${roles.join(", ")}.`;

            return res.status(403).json({ message: pesan });
        }

        return next();
    };
};

const isAdmin = allowRoles("admin");
const isKasir = allowRoles("kasir");
const isUser = allowRoles("user");
const isAdminOrKasir = allowRoles("admin", "kasir");

module.exports = {
    ROLES,
    verifyToken,
    allowRoles,
    isAdmin,
    isKasir,
    isUser,
    isAdminOrKasir
};
