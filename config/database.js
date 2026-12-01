const mysql = require("mysql2/promise");
const fs = require("fs");
const path = require("path");
const tls = require("tls");

require("dotenv").config();

// SSL hanya dipakai kalau host database memang mewajibkannya (mis. Aiven).
// MySQL lokal tidak memakai SSL; memaksakan SSL di sana membuat koneksi
// gagal di tahap handshake, sehingga semua query ikut error.
const dbSslAktif = /^(1|true|yes|on)$/i.test(String(process.env.DB_SSL || "").trim());

// CA dipakai untuk memverifikasi sertifikat server.
// Kalau file CA milik host tidak ada, verifikasi tetap dijalankan memakai CA
// bawaan Node. Jangan mematikan rejectUnauthorized: itu membuka celah
// man-in-the-middle pada koneksi database.
const buatOpsiSsl = () => {
    if (!dbSslAktif) return false;

    const lokasiCa = process.env.DB_SSL_CA_PATH
        ? path.resolve(process.env.DB_SSL_CA_PATH)
        : path.join(__dirname, "../certs/ca.pem");

    if (fs.existsSync(lokasiCa)) {
        return {
            ca: fs.readFileSync(lokasiCa),
            rejectUnauthorized: true
        };
    }

    console.warn(
        `File CA tidak ditemukan di ${lokasiCa}. Memakai CA bawaan Node untuk verifikasi SSL.`
    );

    return {
        ca: tls.rootCertificates,
        rejectUnauthorized: true
    };
};

const db = mysql.createPool({
    host: process.env.DB_HOST,
    port: Number(process.env.DB_PORT || 3306),
    user: process.env.DB_USER,
    password: process.env.DB_PASSWORD,
    database: process.env.DB_NAME,

    ssl: buatOpsiSsl(),

    waitForConnections: true,
    connectionLimit: 10,
    queueLimit: 0
});

module.exports = db;
