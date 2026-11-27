const express = require("express");
const router = express.Router();

const {
    getAllUsers,
    getUserById,
    createUser,
    updateUser,
    updateUserStatus
} = require("../controllers/userController");
const { verifyToken, isAdmin } = require("../middleware/auth");

// Seluruh pengelolaan akun hanya untuk admin
router.use(verifyToken, isAdmin);

router.get("/", getAllUsers);
router.get("/:id", getUserById);
router.post("/", createUser);
router.put("/:id", updateUser);
router.patch("/:id/status", updateUserStatus);

module.exports = router;
