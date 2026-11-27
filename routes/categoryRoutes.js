const express = require("express");
const router = express.Router();

const {
    getAllCategories,
    getCategoryById,
    createCategory,
    updateCategory,
    deleteCategory
} = require("../controllers/categoryController");
const { verifyToken, isAdmin } = require("../middleware/auth");

// Melihat kategori boleh tanpa login (dipakai aplikasi Flutter)
router.get("/", getAllCategories);
router.get("/:id", getCategoryById);

// Mengubah data kategori hanya untuk admin
router.post("/", verifyToken, isAdmin, createCategory);
router.put("/:id", verifyToken, isAdmin, updateCategory);
router.delete("/:id", verifyToken, isAdmin, deleteCategory);

module.exports = router;
