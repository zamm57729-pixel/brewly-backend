const db = require("../config/database");

const angka = (nilai) => (nilai === null || nilai === undefined ? 0 : Number(nilai));

// GET /api/dashboard/admin (admin)
// Statistik penjualan, produk/stok, transaksi, pendapatan, kasir menunggu persetujuan.
const getAdminDashboard = async (req, res) => {
    try {
        const [[produk]] = await db.query(
            "SELECT COUNT(*) AS total_produk, COALESCE(SUM(stok), 0) AS total_stok FROM products"
        );

        const [[kategori]] = await db.query(
            "SELECT COUNT(*) AS total_kategori FROM categories"
        );

        const [[pengguna]] = await db.query(
            `SELECT COUNT(*) AS total_user,
                    COALESCE(SUM(role = 'kasir'), 0) AS total_kasir,
                    COALESCE(SUM(role = 'user'), 0) AS total_pelanggan,
                    COALESCE(SUM(role = 'kasir' AND is_active = 0), 0) AS kasir_menunggu
             FROM users`
        );

        const [[transaksi]] = await db.query(
            `SELECT COUNT(*) AS total_transaksi,
                    COALESCE(SUM(CASE WHEN status = 'paid' THEN total_harga ELSE 0 END), 0) AS total_pendapatan,
                    COALESCE(SUM(status = 'pending'), 0) AS transaksi_pending
             FROM orders`
        );

        const [[hariIni]] = await db.query(
            `SELECT COUNT(*) AS total_transaksi,
                    COALESCE(SUM(total_harga), 0) AS pendapatan
             FROM orders
             WHERE status = 'paid' AND DATE(created_at) = CURDATE()`
        );

        const [stokMenipis] = await db.query(
            `SELECT id_product, nama_produk, stok, is_available
             FROM products
             WHERE stok <= 5
             ORDER BY stok ASC, id_product ASC
             LIMIT 5`
        );

        const [transaksiTerbaru] = await db.query(
            `SELECT o.id_order, o.order_number, o.customer_name, o.total_harga,
                    o.payment_method, o.status, o.created_at,
                    u.nama AS nama_user, u.role AS role_pembuat
             FROM orders o
             JOIN users u ON o.id_user = u.id_user
             ORDER BY o.created_at DESC
             LIMIT 5`
        );

        return res.status(200).json({
            message: "Berhasil mengambil dashboard admin",
            data: {
                statistik: {
                    total_produk: angka(produk.total_produk),
                    total_stok: angka(produk.total_stok),
                    total_kategori: angka(kategori.total_kategori),
                    total_user: angka(pengguna.total_user),
                    total_kasir: angka(pengguna.total_kasir),
                    total_pelanggan: angka(pengguna.total_pelanggan),
                    kasir_menunggu: angka(pengguna.kasir_menunggu),
                    total_transaksi: angka(transaksi.total_transaksi),
                    transaksi_pending: angka(transaksi.transaksi_pending),
                    total_pendapatan: angka(transaksi.total_pendapatan),
                    transaksi_hari_ini: angka(hariIni.total_transaksi),
                    pendapatan_hari_ini: angka(hariIni.pendapatan)
                },
                stok_menipis: stokMenipis,
                transaksi_terbaru: transaksiTerbaru
            }
        });
    } catch (error) {
        console.error("Admin dashboard error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// GET /api/dashboard/kasir (kasir)
// Ringkasan transaksi yang dilayani kasir yang sedang login.
const getKasirDashboard = async (req, res) => {
    try {
        const idKasir = req.user.id_user;

        const [[transaksi]] = await db.query(
            `SELECT COUNT(*) AS total_transaksi,
                    COALESCE(SUM(CASE WHEN status = 'paid' THEN total_harga ELSE 0 END), 0) AS total_pendapatan,
                    COALESCE(SUM(status = 'pending'), 0) AS transaksi_pending
             FROM orders
             WHERE id_user = ?`,
            [idKasir]
        );

        const [[hariIni]] = await db.query(
            `SELECT COUNT(*) AS total_transaksi,
                    COALESCE(SUM(total_harga), 0) AS pendapatan
             FROM orders
             WHERE id_user = ? AND status = 'paid' AND DATE(created_at) = CURDATE()`,
            [idKasir]
        );

        const [[produk]] = await db.query(
            `SELECT COUNT(*) AS total_produk,
                    COALESCE(SUM(stok), 0) AS total_stok,
                    COALESCE(SUM(is_available = 1 AND stok > 0), 0) AS produk_tersedia
             FROM products`
        );

        const [transaksiTerbaru] = await db.query(
            `SELECT id_order, order_number, customer_name, total_harga,
                    payment_method, status, created_at
             FROM orders
             WHERE id_user = ?
             ORDER BY created_at DESC
             LIMIT 5`,
            [idKasir]
        );

        return res.status(200).json({
            message: "Berhasil mengambil dashboard kasir",
            data: {
                statistik: {
                    total_transaksi: angka(transaksi.total_transaksi),
                    transaksi_pending: angka(transaksi.transaksi_pending),
                    total_pendapatan: angka(transaksi.total_pendapatan),
                    transaksi_hari_ini: angka(hariIni.total_transaksi),
                    pendapatan_hari_ini: angka(hariIni.pendapatan),
                    total_produk: angka(produk.total_produk),
                    total_stok: angka(produk.total_stok),
                    produk_tersedia: angka(produk.produk_tersedia)
                },
                transaksi_terbaru: transaksiTerbaru
            }
        });
    } catch (error) {
        console.error("Kasir dashboard error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// GET /api/dashboard/user (user)
// Ringkasan pesanan milik pelanggan yang sedang login.
const getUserDashboard = async (req, res) => {
    try {
        const idUser = req.user.id_user;

        const [[pesanan]] = await db.query(
            `SELECT COUNT(*) AS total_pesanan,
                    COALESCE(SUM(status = 'pending'), 0) AS pesanan_pending,
                    COALESCE(SUM(status = 'paid'), 0) AS pesanan_dibayar,
                    COALESCE(SUM(status = 'cancelled'), 0) AS pesanan_dibatalkan,
                    COALESCE(SUM(CASE WHEN status = 'paid' THEN total_harga ELSE 0 END), 0) AS total_belanja
             FROM orders
             WHERE id_user = ?`,
            [idUser]
        );

        const [pesananTerbaru] = await db.query(
            `SELECT id_order, order_number, customer_name, total_harga,
                    payment_method, status, created_at
             FROM orders
             WHERE id_user = ?
             ORDER BY created_at DESC
             LIMIT 5`,
            [idUser]
        );

        const [[produk]] = await db.query(
            `SELECT COUNT(*) AS total_produk,
                    COALESCE(SUM(is_available = 1 AND stok > 0), 0) AS produk_tersedia
             FROM products`
        );

        const [[kategori]] = await db.query(
            "SELECT COUNT(*) AS total_kategori FROM categories"
        );

        return res.status(200).json({
            message: "Berhasil mengambil dashboard user",
            data: {
                statistik: {
                    total_pesanan: angka(pesanan.total_pesanan),
                    pesanan_pending: angka(pesanan.pesanan_pending),
                    pesanan_dibayar: angka(pesanan.pesanan_dibayar),
                    pesanan_dibatalkan: angka(pesanan.pesanan_dibatalkan),
                    total_belanja: angka(pesanan.total_belanja),
                    total_produk: angka(produk.total_produk),
                    produk_tersedia: angka(produk.produk_tersedia),
                    total_kategori: angka(kategori.total_kategori)
                },
                pesanan_terbaru: pesananTerbaru
            }
        });
    } catch (error) {
        console.error("User dashboard error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

module.exports = {
    getAdminDashboard,
    getKasirDashboard,
    getUserDashboard
};
