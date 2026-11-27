const { v2: cloudinary } = require("cloudinary");

// Kredensial diambil dari environment variable (.env).
// API Secret hanya dipakai di backend dan tidak pernah dikirim ke Flutter.
cloudinary.config({
    cloud_name: process.env.CLOUDINARY_CLOUD_NAME,
    api_key: process.env.CLOUDINARY_API_KEY,
    api_secret: process.env.CLOUDINARY_API_SECRET,
    secure: true
});

// Semua gambar produk disimpan di folder ini pada akun Cloudinary.
// Dipakai juga untuk memastikan gambar yang dihapus memang milik aplikasi ini.
const FOLDER_GAMBAR = "brewly/products";

// Cek apakah kredensial Cloudinary sudah lengkap
const cloudinarySiap = () => {
    return Boolean(
        process.env.CLOUDINARY_CLOUD_NAME &&
        process.env.CLOUDINARY_API_KEY &&
        process.env.CLOUDINARY_API_SECRET
    );
};

// Mengunggah buffer gambar (dari multer memoryStorage) ke Cloudinary
const unggahGambar = (buffer) => {
    return new Promise((resolve, reject) => {
        const uploadStream = cloudinary.uploader.upload_stream(
            {
                folder: FOLDER_GAMBAR,
                resource_type: "image",
                overwrite: false
            },
            (error, result) => {
                if (error) {
                    return reject(error);
                }
                return resolve(result);
            }
        );

        uploadStream.end(buffer);
    });
};

// Mengambil public_id dari secure_url Cloudinary secara aman.
// Mengembalikan null jika URL tidak jelas berasal dari akun & folder kita.
const ambilPublicId = (gambar) => {
    if (!gambar || !/^https?:\/\//i.test(gambar)) return null;

    let url;
    try {
        url = new URL(gambar);
    } catch (error) {
        return null;
    }

    if (url.hostname !== "res.cloudinary.com") return null;

    // Contoh path: /<cloud_name>/image/upload/v123/brewly/products/produk-123.jpg
    const bagian = url.pathname.split("/").filter(Boolean);

    if (bagian[0] !== process.env.CLOUDINARY_CLOUD_NAME) return null;
    if (bagian[1] !== "image" || bagian[2] !== "upload") return null;

    let sisa = bagian.slice(3);

    // Buang segmen versi (v1234567890)
    if (/^v\d+$/.test(sisa[0] || "")) {
        sisa = sisa.slice(1);
    }

    const publicId = decodeURIComponent(sisa.join("/")).replace(/\.(jpe?g|png|webp|gif|bmp|svg)$/i, "");

    // Hanya hapus gambar yang ada di folder produk Brewly
    if (!publicId.startsWith(`${FOLDER_GAMBAR}/`)) return null;

    return publicId;
};

// Menghapus gambar dari Cloudinary.
// Tidak pernah melempar error supaya tidak menggagalkan request utama.
const hapusGambarCloudinary = async (gambar) => {
    const publicId = ambilPublicId(gambar);

    if (!publicId) return false;

    try {
        const hasil = await cloudinary.uploader.destroy(publicId, {
            resource_type: "image",
            invalidate: true
        });
        return hasil.result === "ok" || hasil.result === "not found";
    } catch (error) {
        console.error("Gagal menghapus gambar Cloudinary:", error.message);
        return false;
    }
};

module.exports = {
    cloudinary,
    FOLDER_GAMBAR,
    cloudinarySiap,
    unggahGambar,
    hapusGambarCloudinary
};
