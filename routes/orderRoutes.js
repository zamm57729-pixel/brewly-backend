const express = require("express");
const router = express.Router();

const {
    createOrder,
    getAllOrders,
    getOrderById,
    updateOrderStatus
} = require("../controllers/orderController");
const { verifyToken, allowRoles } = require("../middleware/auth");

// Semua endpoint transaksi wajib login
router.use(verifyToken);

// Membuat transaksi boleh untuk admin, kasir, dan user
router.post("/", allowRoles("admin", "kasir", "user"), createOrder);

// Riwayat & detail: admin melihat semua, kasir/user difilter di controller
router.get("/", allowRoles("admin", "kasir", "user"), getAllOrders);
router.get("/:id", allowRoles("admin", "kasir", "user"), getOrderById);

// Proses pembayaran / pembatalan hanya admin & kasir
router.patch("/:id/status", allowRoles("admin", "kasir"), updateOrderStatus);

module.exports = router;
