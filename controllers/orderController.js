const db = require("../config/database");

const METODE_BAYAR = ["cash", "qris", "transfer"];
const STATUS_ORDER = ["pending", "paid", "cancelled"];

// Format uang agar mudah dibaca di response (contoh: 44000 -> "44000.00")
const formatAngka = (nilai) => Number(nilai).toFixed(2);

// Membuat nomor order unik
const buatNomorOrder = () => {
    const acak = Math.floor(Math.random() * 1000).toString().padStart(3, "0");
    return `BRW-${Date.now()}${acak}`;
};

// POST /api/orders
// Role yang boleh: admin, kasir, user (semua yang login)
// Body: { customer_name, payment_method, catatan, items: [{ id_product, jumlah }] }
//
// Harga dan total SELALU dihitung dari tabel products, bukan dari Flutter.
const createOrder = async (req, res) => {
    const connection = await db.getConnection();

    try {
        const { customer_name, payment_method, catatan, items } = req.body;

        // 1. Validasi input
        if (!Array.isArray(items) || items.length === 0) {
            connection.release();
            return res.status(400).json({
                message: "Items tidak boleh kosong. Kirim minimal satu produk."
            });
        }

        const metodeBayar = String(payment_method || "cash").trim().toLowerCase();

        if (!METODE_BAYAR.includes(metodeBayar)) {
            connection.release();
            return res.status(400).json({
                message: "Payment method harus cash, qris, atau transfer"
            });
        }

        for (const item of items) {
            if (!item || !item.id_product || !item.jumlah) {
                connection.release();
                return res.status(400).json({
                    message: "Setiap item wajib memiliki id_product dan jumlah"
                });
            }

            if (!Number.isInteger(Number(item.id_product)) || Number(item.id_product) <= 0) {
                connection.release();
                return res.status(400).json({
                    message: "id_product setiap item harus berupa angka bulat lebih dari 0"
                });
            }

            if (!Number.isInteger(Number(item.jumlah)) || Number(item.jumlah) <= 0) {
                connection.release();
                return res.status(400).json({
                    message: "Jumlah setiap item harus berupa angka bulat lebih dari 0"
                });
            }
        }

        // Nama pelanggan: untuk user yang checkout, default memakai nama akun.
        let namaPelanggan = customer_name ? String(customer_name).trim() : null;

        if (!namaPelanggan && req.user.role === "user") {
            namaPelanggan = req.user.nama;
        }

        if (namaPelanggan && namaPelanggan.length > 100) {
            connection.release();
            return res.status(400).json({
                message: "Nama pelanggan maksimal 100 karakter"
            });
        }

        // 2. Mulai database transaction
        // Semua query di bawah harus sukses. Jika ada satu yang gagal, semua dibatalkan (rollback)
        await connection.beginTransaction();

        let totalHarga = 0;
        const detailTransaksi = [];

        // 3. Cek stok & hitung subtotal dari harga di database (bukan dari Flutter)
        for (const item of items) {
            const jumlah = Number(item.jumlah);

            // FOR UPDATE mengunci baris produk sampai transaction selesai
            const [produkRows] = await connection.query(
                "SELECT id_product, nama_produk, harga, stok, is_available FROM products WHERE id_product = ? FOR UPDATE",
                [item.id_product]
            );

            if (produkRows.length === 0) {
                await connection.rollback();
                return res.status(400).json({
                    message: `Produk dengan id ${item.id_product} tidak ditemukan`
                });
            }

            const produk = produkRows[0];

            if (!produk.is_available) {
                await connection.rollback();
                return res.status(400).json({
                    message: `Produk ${produk.nama_produk} sedang tidak tersedia`
                });
            }

            if (produk.stok < jumlah) {
                await connection.rollback();
                return res.status(400).json({
                    message: `Stok ${produk.nama_produk} tidak cukup. Sisa stok: ${produk.stok}`
                });
            }

            const hargaSatuan = Number(produk.harga);
            const subtotal = hargaSatuan * jumlah;

            totalHarga += subtotal;

            detailTransaksi.push({
                id_product: produk.id_product,
                nama_produk: produk.nama_produk,
                jumlah,
                harga_satuan: hargaSatuan,
                subtotal
            });

            // Kurangi stok langsung di dalam transaction
            await connection.query(
                "UPDATE products SET stok = stok - ? WHERE id_product = ?",
                [jumlah, produk.id_product]
            );
        }

        // 4. Simpan ke tabel orders
        // id_user = pemilik/pembuat transaksi:
        // - user  -> transaksi milik pelanggan tersebut
        // - kasir -> transaksi yang dilayani kasir tersebut
        // - admin -> transaksi yang dibuat admin
        const orderNumber = buatNomorOrder();

        const [orderResult] = await connection.query(
            `INSERT INTO orders
             (id_user, order_number, customer_name, total_harga, payment_method, catatan)
             VALUES (?, ?, ?, ?, ?, ?)`,
            [
                req.user.id_user,
                orderNumber,
                namaPelanggan,
                totalHarga,
                metodeBayar,
                catatan ? String(catatan) : null
            ]
        );

        const id_order = orderResult.insertId;

        // 5. Simpan detail transaksi ke tabel order_details
        for (const detail of detailTransaksi) {
            await connection.query(
                `INSERT INTO order_details
                 (id_order, id_product, jumlah, harga_satuan, subtotal)
                 VALUES (?, ?, ?, ?, ?)`,
                [
                    id_order,
                    detail.id_product,
                    detail.jumlah,
                    detail.harga_satuan,
                    detail.subtotal
                ]
            );
        }

        // 6. Simpan permanen jika semua langkah berhasil
        await connection.commit();

        return res.status(201).json({
            message: "Transaksi berhasil dibuat",
            data: {
                id_order,
                order_number: orderNumber,
                id_user: req.user.id_user,
                customer_name: namaPelanggan,
                total_harga: formatAngka(totalHarga),
                payment_method: metodeBayar,
                status: "pending",
                catatan: catatan || null,
                items: detailTransaksi
            }
        });
    } catch (error) {
        // Batalkan semua perubahan jika ada error
        await connection.rollback();
        console.error("Create order error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    } finally {
        // Selalu kembalikan koneksi ke pool
        connection.release();
    }
};

// GET /api/orders
// - admin -> semua transaksi
// - kasir -> hanya transaksi yang dilayaninya (id_user = kasir)
// - user  -> hanya transaksi miliknya sendiri (id_user = user)
// Query opsional: ?status=pending|paid|cancelled
const getAllOrders = async (req, res) => {
    try {
        const where = [];
        const params = [];

        if (req.user.role !== "admin") {
            where.push("o.id_user = ?");
            params.push(req.user.id_user);
        }

        if (req.query.status) {
            const status = String(req.query.status).toLowerCase();

            if (!STATUS_ORDER.includes(status)) {
                return res.status(400).json({
                    message: "Filter status harus pending, paid, atau cancelled"
                });
            }

            where.push("o.status = ?");
            params.push(status);
        }

        let query = `
            SELECT o.*, u.nama AS nama_user, u.role AS role_pembuat
            FROM orders o
            JOIN users u ON o.id_user = u.id_user
        `;

        if (where.length > 0) {
            query += " WHERE " + where.join(" AND ");
        }

        query += " ORDER BY o.created_at DESC";

        const [orders] = await db.query(query, params);

        // Jika belum ada transaksi, langsung kembalikan array kosong
        if (orders.length === 0) {
            return res.status(200).json({
                message: "Berhasil mengambil riwayat transaksi",
                data: []
            });
        }

        // Ambil semua detail transaksi sekaligus
        const idOrders = orders.map((order) => order.id_order);
        const [details] = await db.query(
            `SELECT od.*, p.nama_produk
             FROM order_details od
             JOIN products p ON od.id_product = p.id_product
             WHERE od.id_order IN (?)`,
            [idOrders]
        );

        // Gabungkan detail ke transaksi yang sesuai
        const data = orders.map((order) => ({
            ...order,
            items: details.filter((detail) => detail.id_order === order.id_order)
        }));

        return res.status(200).json({
            message: "Berhasil mengambil riwayat transaksi",
            data
        });
    } catch (error) {
        console.error("Get orders error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// GET /api/orders/:id
// - admin -> semua transaksi
// - kasir -> hanya transaksi yang dilayaninya
// - user  -> hanya transaksi miliknya
// Response lengkap dipakai Flutter untuk menampilkan / mencetak struk.
const getOrderById = async (req, res) => {
    try {
        const { id } = req.params;

        const [orders] = await db.query(
            `SELECT o.*, u.nama AS nama_user, u.role AS role_pembuat
             FROM orders o
             JOIN users u ON o.id_user = u.id_user
             WHERE o.id_order = ?`,
            [id]
        );

        if (orders.length === 0) {
            return res.status(404).json({ message: "Transaksi tidak ditemukan" });
        }

        const order = orders[0];

        // Admin boleh melihat semua, role lain hanya transaksi miliknya sendiri
        const bolehLihat = req.user.role === "admin" || order.id_user === req.user.id_user;

        if (!bolehLihat) {
            return res.status(403).json({
                message: "Akses ditolak. Ini bukan transaksi milik Anda."
            });
        }

        const [details] = await db.query(
            `SELECT od.*, p.nama_produk, p.gambar
             FROM order_details od
             JOIN products p ON od.id_product = p.id_product
             WHERE od.id_order = ?`,
            [id]
        );

        const items = details.map((detail) => ({
            ...detail,
            gambar_url: detail.gambar
                ? `${req.protocol}://${req.get("host")}${detail.gambar}`
                : null
        }));

        return res.status(200).json({
            message: "Berhasil mengambil detail transaksi",
            data: {
                ...order,
                items
            }
        });
    } catch (error) {
        console.error("Get order error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

// PATCH /api/orders/:id/status (admin, kasir)
// Body: { status: "paid" | "cancelled", payment_method?: "cash" | "qris" | "transfer" }
//
// - Kasir hanya boleh memproses transaksi miliknya sendiri.
// - Status hanya bisa diubah dari "pending" (paid/cancelled bersifat final).
// - Jika transaksi dibatalkan, stok produk dikembalikan.
const updateOrderStatus = async (req, res) => {
    const connection = await db.getConnection();

    try {
        const { id } = req.params;
        const { status, payment_method } = req.body;

        const statusBaru = String(status || "").trim().toLowerCase();

        if (!["paid", "cancelled"].includes(statusBaru)) {
            connection.release();
            return res.status(400).json({
                message: "Status hanya boleh diubah menjadi paid atau cancelled"
            });
        }

        let metodeBaru = null;

        if (payment_method !== undefined) {
            metodeBaru = String(payment_method).trim().toLowerCase();

            if (!METODE_BAYAR.includes(metodeBaru)) {
                connection.release();
                return res.status(400).json({
                    message: "Payment method harus cash, qris, atau transfer"
                });
            }
        }

        await connection.beginTransaction();

        const [rows] = await connection.query(
            "SELECT * FROM orders WHERE id_order = ? FOR UPDATE",
            [id]
        );

        if (rows.length === 0) {
            await connection.rollback();
            return res.status(404).json({ message: "Transaksi tidak ditemukan" });
        }

        const order = rows[0];

        if (req.user.role !== "admin" && order.id_user !== req.user.id_user) {
            await connection.rollback();
            return res.status(403).json({
                message: "Akses ditolak. Ini bukan transaksi yang Anda layani."
            });
        }

        if (order.status !== "pending") {
            await connection.rollback();
            return res.status(409).json({
                message: `Transaksi sudah berstatus ${order.status} dan tidak bisa diubah lagi`
            });
        }

        // Batalkan -> kembalikan stok semua produk pada transaksi ini
        if (statusBaru === "cancelled") {
            await connection.query(
                `UPDATE products p
                 JOIN order_details od ON p.id_product = od.id_product
                 SET p.stok = p.stok + od.jumlah
                 WHERE od.id_order = ?`,
                [id]
            );
        }

        const metodeFinal = metodeBaru || order.payment_method;

        await connection.query(
            "UPDATE orders SET status = ?, payment_method = ? WHERE id_order = ?",
            [statusBaru, metodeFinal, id]
        );

        await connection.commit();

        return res.status(200).json({
            message: statusBaru === "paid"
                ? "Pembayaran berhasil diproses"
                : "Transaksi berhasil dibatalkan dan stok dikembalikan",
            data: {
                id_order: order.id_order,
                order_number: order.order_number,
                status: statusBaru,
                payment_method: metodeFinal,
                total_harga: order.total_harga
            }
        });
    } catch (error) {
        await connection.rollback();
        console.error("Update order status error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    } finally {
        connection.release();
    }
};

module.exports = {
    createOrder,
    getAllOrders,
    getOrderById,
    updateOrderStatus
};
