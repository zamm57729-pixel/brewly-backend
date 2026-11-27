// Membuat / menyiapkan akun admin untuk login.
// Jalankan: npm run seed:admin
// Aman dijalankan berulang: kalau email sudah ada, password & role-nya disamakan.
const bcrypt = require("bcryptjs");
const db = require("./config/database");

const ADMIN = {
    nama: "Admin Brewly",
    email: "admin@brewly.com",
    password: "admin123"
};

(async () => {
    try {
        const password_hash = await bcrypt.hash(ADMIN.password, 10);

        const [existing] = await db.query(
            "SELECT id_user FROM users WHERE email = ?",
            [ADMIN.email]
        );

        if (existing.length > 0) {
            await db.query(
                "UPDATE users SET nama = ?, password_hash = ?, role = 'admin', is_active = 1 WHERE id_user = ?",
                [ADMIN.nama, password_hash, existing[0].id_user]
            );
            console.log(`Akun admin diperbarui (id_user: ${existing[0].id_user})`);
        } else {
            const [result] = await db.query(
                "INSERT INTO users (nama, email, password_hash, role, is_active) VALUES (?, ?, ?, 'admin', 1)",
                [ADMIN.nama, ADMIN.email, password_hash]
            );
            console.log(`Akun admin dibuat (id_user: ${result.insertId})`);
        }

        const [users] = await db.query(
            "SELECT id_user, nama, email, role, is_active FROM users ORDER BY id_user"
        );
        console.log("\nDaftar user di database:");
        console.table(users);

        console.log("\nLogin admin:");
        console.log(`  email    : ${ADMIN.email}`);
        console.log(`  password : ${ADMIN.password}`);
    } catch (error) {
        console.error("Gagal membuat akun admin:", error.code || error.message);
        console.error("Pastikan MySQL sudah berjalan dan database sudah dibuat.");
        process.exitCode = 1;
    } finally {
        await db.end();
    }
})();
