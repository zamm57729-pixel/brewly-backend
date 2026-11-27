const multer = require("multer");

// Gambar tidak lagi disimpan ke folder lokal.
// File ditahan di memory sebentar, lalu controller mengunggahnya ke Cloudinary.
const storage = multer.memoryStorage();

const fileFilter = (req, file, cb) => {
    const allowed = ["image/jpeg", "image/jpg", "image/png", "image/webp"];

    if (allowed.includes(file.mimetype)) {
        cb(null, true);
    } else {
        cb(new Error("Format gambar harus JPG, JPEG, PNG, atau WEBP"));
    }
};

const upload = multer({
    storage,
    fileFilter,
    limits: { fileSize: 2 * 1024 * 1024 } // maksimal 2 MB
});

module.exports = upload;
