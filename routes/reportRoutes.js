const express = require("express");
const router = express.Router();

const { getSalesReport } = require("../controllers/reportController");
const { verifyToken, isAdmin } = require("../middleware/auth");

// Laporan penjualan hanya untuk admin
router.get("/sales", verifyToken, isAdmin, getSalesReport);

module.exports = router;
