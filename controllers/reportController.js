const db = require("../config/database");

const keTanggal = (date) => {
    const tahun = date.getFullYear();
    const bulan = String(date.getMonth() + 1).padStart(2, "0");
    const hari = String(date.getDate()).padStart(2, "0");
    return `${tahun}-${bulan}-${hari}`;
};

const tanggalValid = (nilai) => /^\d{4}-\d{2}-\d{2}$/.test(nilai);

// GET /api/reports/sales (admin)
// Query: ?start_date=2026-11-01&end_date=2026-11-30
// Default: awal bulan berjalan sampai hari ini.
// Hanya transaksi berstatus "paid" yang dihitung sebagai penjualan.
const getSalesReport = async (req, res) => {
    try {
        const sekarang = new Date();

        const startDate = req.query.start_date
            ? String(req.query.start_date).trim()
            : keTanggal(new Date(sekarang.getFullYear(), sekarang.getMonth(), 1));

        const endDate = req.query.end_date
            ? String(req.query.end_date).trim()
            : keTanggal(sekarang);

        if (!tanggalValid(startDate) || !tanggalValid(endDate)) {
            return res.status(400).json({
                message: "Format tanggal harus YYYY-MM-DD"
            });
        }

        if (startDate > endDate) {
            return res.status(400).json({
                message: "start_date tidak boleh lebih besar dari end_date"
            });
        }

        const rentang = [`${startDate} 00:00:00`, `${endDate} 23:59:59`];

        const [[ringkasan]] = await db.query(
            `SELECT COUNT(*) AS total_transaksi,
                    COALESCE(SUM(total_harga), 0) AS total_pendapatan
             FROM orders
             WHERE status = 'paid' AND created_at BETWEEN ? AND ?`,
            rentang
        );

        const [[item]] = await db.query(
            `SELECT COALESCE(SUM(od.jumlah), 0) AS total_item
             FROM order_details od
             JOIN orders o ON od.id_order = o.id_order
             WHERE o.status = 'paid' AND o.created_at BETWEEN ? AND ?`,
            rentang
        );

        const [perHari] = await db.query(
            `SELECT DATE_FORMAT(created_at, '%Y-%m-%d') AS tanggal,
                    COUNT(*) AS jumlah_transaksi,
                    COALESCE(SUM(total_harga), 0) AS pendapatan
             FROM orders
             WHERE status = 'paid' AND created_at BETWEEN ? AND ?
             GROUP BY DATE_FORMAT(created_at, '%Y-%m-%d')
             ORDER BY tanggal ASC`,
            rentang
        );

        const [perMetode] = await db.query(
            `SELECT payment_method,
                    COUNT(*) AS jumlah_transaksi,
                    COALESCE(SUM(total_harga), 0) AS total
             FROM orders
             WHERE status = 'paid' AND created_at BETWEEN ? AND ?
             GROUP BY payment_method
             ORDER BY total DESC`,
            rentang
        );

        const [produkTerlaris] = await db.query(
            `SELECT p.id_product, p.nama_produk,
                    COALESCE(SUM(od.jumlah), 0) AS jumlah_terjual,
                    COALESCE(SUM(od.subtotal), 0) AS pendapatan
             FROM order_details od
             JOIN orders o ON od.id_order = o.id_order
             JOIN products p ON od.id_product = p.id_product
             WHERE o.status = 'paid' AND o.created_at BETWEEN ? AND ?
             GROUP BY p.id_product, p.nama_produk
             ORDER BY jumlah_terjual DESC
             LIMIT 10`,
            rentang
        );

        const totalTransaksi = Number(ringkasan.total_transaksi);
        const totalPendapatan = Number(ringkasan.total_pendapatan);

        return res.status(200).json({
            message: "Berhasil mengambil laporan penjualan",
            data: {
                periode: {
                    start_date: startDate,
                    end_date: endDate
                },
                ringkasan: {
                    total_transaksi: totalTransaksi,
                    total_pendapatan: totalPendapatan,
                    total_item: Number(item.total_item),
                    rata_rata_transaksi: totalTransaksi > 0
                        ? Number((totalPendapatan / totalTransaksi).toFixed(2))
                        : 0
                },
                per_hari: perHari.map((row) => ({
                    tanggal: row.tanggal,
                    jumlah_transaksi: Number(row.jumlah_transaksi),
                    pendapatan: Number(row.pendapatan)
                })),
                per_metode_pembayaran: perMetode.map((row) => ({
                    payment_method: row.payment_method,
                    jumlah_transaksi: Number(row.jumlah_transaksi),
                    total: Number(row.total)
                })),
                produk_terlaris: produkTerlaris.map((row) => ({
                    id_product: row.id_product,
                    nama_produk: row.nama_produk,
                    jumlah_terjual: Number(row.jumlah_terjual),
                    pendapatan: Number(row.pendapatan)
                }))
            }
        });
    } catch (error) {
        console.error("Sales report error:", error.message);
        return res.status(500).json({ message: "Terjadi kesalahan pada server" });
    }
};

module.exports = { getSalesReport };
