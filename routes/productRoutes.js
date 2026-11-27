const express = require("express");
const router = express.Router();

const {
    getAllProducts,
    getProductById,
    createProduct,
    updateProduct,
    deleteProduct
} = require("../controllers/productController");
const { verifyToken, isAdmin } = require("../middleware/auth");
const upload = require("../middleware/upload");

// Melihat produk boleh tanpa login (dipakai aplikasi Flutter)
router.get("/", getAllProducts);
router.get("/:id", getProductById);

// Menambah, mengubah, dan menghapus produk hanya untuk admin
// upload.single("gambar") = nama field file di form-data harus "gambar"
router.post("/", verifyToken, isAdmin, upload.single("gambar"), createProduct);
router.put("/:id", verifyToken, isAdmin, upload.single("gambar"), updateProduct);
router.delete("/:id", verifyToken, isAdmin, deleteProduct);

module.exports = router;
