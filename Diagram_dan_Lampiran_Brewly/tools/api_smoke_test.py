"""Uji asap REST API Brewly terhadap backend lokal (http://localhost:5000).

Hanya memakai permintaan yang TIDAK mengubah data: pembacaan publik, penolakan
autentikasi, validasi input, dan pencarian data yang tidak ada. Hasilnya ditulis
sebagai tabel Markdown supaya bisa langsung dikutip di dokumen SRS.

Jalankan backend lebih dulu:  npm start
Lalu:                        python docs/srs/tools/api_smoke_test.py
"""

import json
import pathlib
import urllib.error
import urllib.request

BASE = "http://localhost:5000"
KELUARAN = pathlib.Path(__file__).resolve().parents[1] / "lampiran" / "hasil-uji-api.md"

# (metode, path, body, token, harapan_status, keterangan)
KASUS = [
    ("GET", "/api/test", None, None, 200, "Koneksi database aktif"),
    ("GET", "/api/categories", None, None, 200, "Daftar kategori tanpa login"),
    ("GET", "/api/products", None, None, 200, "Daftar produk tanpa login"),
    ("GET", "/api/products?id_category=1", None, None, 200, "Filter produk per kategori"),
    ("GET", "/api/products?search=latte", None, None, 200, "Pencarian produk"),
    ("GET", "/api/products?id_category=abc", None, None, 400, "Filter kategori tidak valid"),
    ("GET", "/api/products/99999", None, None, 404, "Produk tidak ditemukan"),
    ("GET", "/api/categories/99999", None, None, 404, "Kategori tidak ditemukan"),
    ("GET", "/api/orders", None, None, 401, "Riwayat transaksi tanpa token"),
    ("GET", "/api/dashboard/admin", None, None, 401, "Dashboard admin tanpa token"),
    ("GET", "/api/reports/sales", None, None, 401, "Laporan tanpa token"),
    ("GET", "/api/users", None, None, 401, "Kelola akun tanpa token"),
    ("POST", "/api/products", {}, None, 401, "Tambah produk tanpa token"),
    ("POST", "/api/categories", {}, None, 401, "Tambah kategori tanpa token"),
    ("GET", "/api/orders", None, "token-palsu", 401, "Token tidak valid"),
    ("POST", "/api/auth/login", {"email": "", "password": "", "role": ""}, None, 400,
     "Login tanpa isian"),
    ("POST", "/api/auth/login",
     {"email": "tidak-ada@contoh.com", "password": "salah123", "role": "user"}, None, 401,
     "Email tidak terdaftar"),
    ("POST", "/api/auth/login",
     {"email": "admin@brewly.com", "password": "salah-password", "role": "admin"}, None, 401,
     "Password salah"),
    ("POST", "/api/auth/register",
     {"nama": "Uji", "email": "uji@contoh.com", "password": "123456", "role": "admin"}, None, 400,
     "Register role admin ditolak"),
    ("POST", "/api/auth/register",
     {"nama": "Uji", "email": "uji@contoh.com", "password": "123", "role": "user"}, None, 400,
     "Password kurang dari 6 karakter"),
    ("POST", "/api/auth/register",
     {"nama": "Uji", "email": "bukan-email", "password": "123456", "role": "user"}, None, 400,
     "Format email tidak valid"),
    ("POST", "/api/auth/register",
     {"nama": "Uji", "email": "admin@brewly.com", "password": "123456", "role": "user"}, None, 409,
     "Email sudah terdaftar"),
]

# Kasus dengan token admin. Seluruhnya bersifat baca atau ditolak pada tahap
# validasi, sehingga tidak ada data yang dibuat, diubah, atau dihapus.
KASUS_ADMIN = [
    ("GET", "/api/auth/profile", None, 200, "Profil admin"),
    ("GET", "/api/orders", None, 200, "Admin melihat seluruh transaksi"),
    ("GET", "/api/orders?status=pending", None, 200, "Filter status pending"),
    ("GET", "/api/orders?status=salah", None, 400, "Filter status tidak valid"),
    ("GET", "/api/orders/999999", None, 404, "Transaksi tidak ditemukan"),
    ("GET", "/api/dashboard/admin", None, 200, "Dashboard admin"),
    ("GET", "/api/dashboard/kasir", None, 403, "Dashboard kasir ditolak untuk admin"),
    ("GET", "/api/dashboard/user", None, 403, "Dashboard user ditolak untuk admin"),
    ("GET", "/api/reports/sales", None, 200, "Laporan penjualan bulan berjalan"),
    ("GET", "/api/reports/sales?start_date=2026-12-05&end_date=2026-12-01", None, 400,
     "Tanggal mulai melebihi tanggal akhir"),
    ("GET", "/api/reports/sales?start_date=01-12-2026", None, 400, "Format tanggal salah"),
    ("GET", "/api/users?role=kasir", None, 200, "Daftar akun kasir"),
    ("GET", "/api/users?role=salah", None, 400, "Filter role tidak valid"),
    ("POST", "/api/products", {}, 400, "Validasi nama produk kosong"),
    ("POST", "/api/categories", {}, 400, "Validasi nama kategori kosong"),
    ("POST", "/api/orders", {"items": []}, 400, "Validasi items kosong"),
    ("POST", "/api/orders", {"items": [{"id_product": 1, "jumlah": 1}],
                             "payment_method": "bitcoin"}, 400,
     "Metode pembayaran tidak valid"),
    ("PATCH", "/api/orders/999999/status", {"status": "paid"}, 404,
     "Transaksi tidak ditemukan"),
    ("PATCH", "/api/orders/999999/status", {"status": "dibatalkan"}, 400,
     "Status tidak valid"),
]


def panggil(metode, path, body, token):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    permintaan = urllib.request.Request(BASE + path, data=data, method=metode)
    permintaan.add_header("Content-Type", "application/json")
    permintaan.add_header("Accept", "application/json")
    if token:
        permintaan.add_header("Authorization", "Bearer " + token)

    try:
        with urllib.request.urlopen(permintaan, timeout=20) as respons:
            return respons.status, json.loads(respons.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as galat:
        isi = galat.read().decode("utf-8", errors="replace")
        try:
            return galat.code, json.loads(isi or "{}")
        except json.JSONDecodeError:
            return galat.code, {"message": isi[:120]}
    except Exception as galat:
        return 0, {"message": f"{type(galat).__name__}: {galat}"}


def ambil_token_admin():
    kode, isi = panggil(
        "POST",
        "/api/auth/login",
        {"email": "admin@brewly.com", "password": "admin123", "role": "admin"},
        None,
    )
    if kode != 200:
        print(f"Peringatan: login admin gagal ({kode}), kasus token admin dilewati.")
        return None
    return isi.get("data", {}).get("token")


def main():
    baris = []
    lulus = 0

    token_admin = ambil_token_admin()
    kasus = list(KASUS) + [
        (metode, path, body, token_admin, harap, ket)
        for metode, path, body, harap, ket in KASUS_ADMIN
    ]

    for metode, path, body, token, harap, ket in kasus:
        kode, isi = panggil(metode, path, body, token)
        pesan = str(isi.get("message", ""))[:70].replace("|", "/")
        status = "Sesuai" if kode == harap else f"Tidak sesuai (harap {harap})"
        if kode == harap:
            lulus += 1
        baris.append(f"| {metode} | `{path}` | {kode} | {pesan} | {status} | {ket} |")
        print(f"{kode} {metode} {path}")

    KELUARAN.parent.mkdir(parents=True, exist_ok=True)
    KELUARAN.write_text(
        "| Metode | Endpoint | Status | Pesan response | Hasil | Keterangan |\n"
        "|---|---|---|---|---|---|\n"
        + "\n".join(baris)
        + f"\n\nJumlah kasus: {len(kasus)}. Sesuai harapan: {lulus}. "
          f"Tidak sesuai: {len(kasus) - lulus}.\n",
        encoding="utf-8",
    )
    print(f"\n{lulus}/{len(kasus)} sesuai harapan -> {KELUARAN}")
    return 0 if lulus == len(kasus) else 1


if __name__ == "__main__":
    raise SystemExit(main())
