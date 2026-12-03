| Metode | Endpoint | Status | Pesan response | Hasil | Keterangan |
|---|---|---|---|---|---|
| GET | `/api/test` | 200 | Database connected successfully! | Sesuai | Koneksi database aktif |
| GET | `/api/categories` | 200 | Berhasil mengambil data kategori | Sesuai | Daftar kategori tanpa login |
| GET | `/api/products` | 200 | Berhasil mengambil data produk | Sesuai | Daftar produk tanpa login |
| GET | `/api/products?id_category=1` | 200 | Berhasil mengambil data produk | Sesuai | Filter produk per kategori |
| GET | `/api/products?search=latte` | 200 | Berhasil mengambil data produk | Sesuai | Pencarian produk |
| GET | `/api/products?id_category=abc` | 400 | Filter id_category tidak valid | Sesuai | Filter kategori tidak valid |
| GET | `/api/products/99999` | 404 | Produk tidak ditemukan | Sesuai | Produk tidak ditemukan |
| GET | `/api/categories/99999` | 404 | Kategori tidak ditemukan | Sesuai | Kategori tidak ditemukan |
| GET | `/api/orders` | 401 | Token tidak ditemukan. Silakan login terlebih dahulu. | Sesuai | Riwayat transaksi tanpa token |
| GET | `/api/dashboard/admin` | 401 | Token tidak ditemukan. Silakan login terlebih dahulu. | Sesuai | Dashboard admin tanpa token |
| GET | `/api/reports/sales` | 401 | Token tidak ditemukan. Silakan login terlebih dahulu. | Sesuai | Laporan tanpa token |
| GET | `/api/users` | 401 | Token tidak ditemukan. Silakan login terlebih dahulu. | Sesuai | Kelola akun tanpa token |
| POST | `/api/products` | 401 | Token tidak ditemukan. Silakan login terlebih dahulu. | Sesuai | Tambah produk tanpa token |
| POST | `/api/categories` | 401 | Token tidak ditemukan. Silakan login terlebih dahulu. | Sesuai | Tambah kategori tanpa token |
| GET | `/api/orders` | 401 | Token tidak valid atau sudah kedaluwarsa. Silakan login ulang. | Sesuai | Token tidak valid |
| POST | `/api/auth/login` | 400 | Email dan password wajib diisi | Sesuai | Login tanpa isian |
| POST | `/api/auth/login` | 401 | Email atau password salah | Sesuai | Email tidak terdaftar |
| POST | `/api/auth/login` | 401 | Email atau password salah | Sesuai | Password salah |
| POST | `/api/auth/register` | 400 | Role tidak valid. Register publik hanya untuk role user atau kasir. | Sesuai | Register role admin ditolak |
| POST | `/api/auth/register` | 400 | Password minimal 6 karakter | Sesuai | Password kurang dari 6 karakter |
| POST | `/api/auth/register` | 400 | Format email tidak valid | Sesuai | Format email tidak valid |
| POST | `/api/auth/register` | 409 | Email sudah terdaftar | Sesuai | Email sudah terdaftar |
| GET | `/api/auth/profile` | 200 | Berhasil mengambil profile | Sesuai | Profil admin |
| GET | `/api/orders` | 200 | Berhasil mengambil riwayat transaksi | Sesuai | Admin melihat seluruh transaksi |
| GET | `/api/orders?status=pending` | 200 | Berhasil mengambil riwayat transaksi | Sesuai | Filter status pending |
| GET | `/api/orders?status=salah` | 400 | Filter status harus pending, paid, atau cancelled | Sesuai | Filter status tidak valid |
| GET | `/api/orders/999999` | 404 | Transaksi tidak ditemukan | Sesuai | Transaksi tidak ditemukan |
| GET | `/api/dashboard/admin` | 200 | Berhasil mengambil dashboard admin | Sesuai | Dashboard admin |
| GET | `/api/dashboard/kasir` | 403 | Akses ditolak. Endpoint ini hanya untuk kasir. | Sesuai | Dashboard kasir ditolak untuk admin |
| GET | `/api/dashboard/user` | 403 | Akses ditolak. Endpoint ini hanya untuk user. | Sesuai | Dashboard user ditolak untuk admin |
| GET | `/api/reports/sales` | 200 | Berhasil mengambil laporan penjualan | Sesuai | Laporan penjualan bulan berjalan |
| GET | `/api/reports/sales?start_date=2026-12-05&end_date=2026-12-01` | 400 | start_date tidak boleh lebih besar dari end_date | Sesuai | Tanggal mulai melebihi tanggal akhir |
| GET | `/api/reports/sales?start_date=01-12-2026` | 400 | Format tanggal harus YYYY-MM-DD | Sesuai | Format tanggal salah |
| GET | `/api/users?role=kasir` | 200 | Berhasil mengambil data user | Sesuai | Daftar akun kasir |
| GET | `/api/users?role=salah` | 400 | Filter role tidak valid | Sesuai | Filter role tidak valid |
| POST | `/api/products` | 400 | Nama produk wajib diisi | Sesuai | Validasi nama produk kosong |
| POST | `/api/categories` | 400 | Nama kategori wajib diisi | Sesuai | Validasi nama kategori kosong |
| POST | `/api/orders` | 400 | Items tidak boleh kosong. Kirim minimal satu produk. | Sesuai | Validasi items kosong |
| POST | `/api/orders` | 400 | Payment method harus cash, qris, atau transfer | Sesuai | Metode pembayaran tidak valid |
| PATCH | `/api/orders/999999/status` | 404 | Transaksi tidak ditemukan | Sesuai | Transaksi tidak ditemukan |
| PATCH | `/api/orders/999999/status` | 400 | Status hanya boleh diubah menjadi paid atau cancelled | Sesuai | Status tidak valid |

Jumlah kasus: 41. Sesuai harapan: 41. Tidak sesuai: 0.
