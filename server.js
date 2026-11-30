
const express = require("express");
const cors = require("cors");
const multer = require("multer");
require("dotenv").config();

const db = require("./config/database");

// Import routes
const authRoutes = require("./routes/authRoutes");
const categoryRoutes = require("./routes/categoryRoutes");
const productRoutes = require("./routes/productRoutes");
const orderRoutes = require("./routes/orderRoutes");
const userRoutes = require("./routes/userRoutes");
const dashboardRoutes = require("./routes/dashboardRoutes");
const reportRoutes = require("./routes/reportRoutes");

const app = express();

app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Folder upload gambar
app.use("/uploads", express.static("uploads"));

// Halaman utama API
app.get("/", (req, res) => {
    res.json({
        message: "Brewly API is running!",
        status: "success",
        roles: ["admin", "kasir", "user"]
    });
});

// Tes koneksi database
app.get("/api/test", async (req, res) => {
    try {
        const [rows] = await db.query(
            "SELECT DATABASE() AS database_name"
        );

        res.json({
            message: "Database connected successfully!",
            database: rows[0].database_name
        });
    } catch (error) {
        res.status(500).json({
            message: "Database connection failed",
            error: error.message
        });
    }
});

// API Routes
app.use("/api/auth", authRoutes);
app.use("/api/categories", categoryRoutes);
app.use("/api/products", productRoutes);
app.use("/api/orders", orderRoutes);
app.use("/api/users", userRoutes);
app.use("/api/dashboard", dashboardRoutes);
app.use("/api/reports", reportRoutes);

// Error handler
app.use((err, req, res, next) => {
    if (err instanceof multer.MulterError) {
        if (err.code === "LIMIT_FILE_SIZE") {
            return res.status(400).json({
                message: "Ukuran gambar maksimal 2 MB"
            });
        }

        return res.status(400).json({
            message: "Upload gambar gagal: " + err.message
        });
    }

    if (err.message && err.message.includes("Format gambar")) {
        return res.status(400).json({
            message: err.message
        });
    }

    console.error(err);

    return res.status(500).json({
        message: "Terjadi kesalahan pada server"
    });
});

// Jalankan server lokal saja
if (require.main === module) {
    const PORT = process.env.PORT || 5000;

    app.listen(PORT, () => {
        console.log(`Brewly API running at http://localhost:${PORT}`);
    });
}

module.exports = app;
