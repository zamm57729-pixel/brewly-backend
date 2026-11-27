const express = require("express");
const router = express.Router();

const {
    getAdminDashboard,
    getKasirDashboard,
    getUserDashboard
} = require("../controllers/dashboardController");
const { verifyToken, isAdmin, isKasir, isUser } = require("../middleware/auth");

// Setiap role hanya bisa mengakses dashboard miliknya
router.get("/admin", verifyToken, isAdmin, getAdminDashboard);
router.get("/kasir", verifyToken, isKasir, getKasirDashboard);
router.get("/user", verifyToken, isUser, getUserDashboard);

module.exports = router;
