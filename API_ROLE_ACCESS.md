# Brewly API – Acuan Frontend per Role

Dokumen ini adalah acuan kontrak API setelah revisi role **admin / kasir / user**.
Backend: `http://localhost:5000`. Semua response berupa JSON.

> Perubahan database tidak dilakukan. Kolom `users.role` sudah `enum('admin','kasir','user')`
> dan `orders.status` sudah `enum('pending','paid','cancelled')`.

---

## 1. Aturan Role

| Role | Bisa akses | Tidak bisa akses |
|------|------------|------------------|
| **admin** | Dashboard admin, CRUD produk & kategori, semua transaksi, ubah status transaksi, laporan penjualan, kelola akun kasir | – (tidak dibatasi) |
| **kasir** | Dashboard kasir, lihat produk, buat transaksi, proses pembayaran/pembatalan transaksi **miliknya**, riwayat transaksi miliknya, detail transaksi miliknya | CRUD produk/kategori, akun pengguna, dashboard admin, laporan, transaksi pengguna lain |
| **user** | Dashboard user, lihat produk/kategori/detail, checkout, riwayat & detail pesanan **miliknya**, profil, ganti password | CRUD produk/kategori, akun pengguna, dashboard admin/kasir, laporan, transaksi pengguna lain, ubah status pembayaran |

Catatan penting:
- Hak akses **selalu diperiksa backend**, bukan hanya tombol yang disembunyikan di Flutter.
- `verifyToken` membaca ulang user dari database. Role dan status aktif diambil dari DB, bukan dari token/request.
- Jika admin menonaktifkan akun, token lama langsung ditolak (403).

---

## 2. Autentikasi

### 2.1 Register

`POST /api/auth/register` (tanpa token)

```json
{
  "nama": "Budi Santoso",
  "email": "budi@example.com",
  "password": "rahasia123",
  "role": "user"
}
```

- `role` **wajib** salah satu: `user` atau `kasir`. Nilai `admin` ditolak 400.
- `user` → akun langsung aktif, response berisi token.
- `kasir` → akun dibuat dengan `is_active = 0`, **harus disetujui admin**, response tanpa token.

Response user (201):

```json
{
  "message": "Register berhasil",
  "data": {
    "user": { "id_user": 5, "nama": "Budi", "email": "budi@example.com", "role": "user", "is_active": 1 },
    "token": "eyJhbGciOi..."
  }
}
```

Response kasir (201):

```json
{
  "message": "Pendaftaran kasir berhasil. Akun menunggu persetujuan admin sebelum bisa digunakan.",
  "data": {
    "user": { "id_user": 6, "nama": "Budi", "email": "budi@example.com", "role": "kasir", "is_active": 0 },
    "status": "menunggu_persetujuan",
    "token": null
  }
}
```

Error: `400` input/role tidak valid, `409` email sudah terdaftar.

### 2.2 Login

`POST /api/auth/login` (tanpa token)

```json
{
  "email": "budi@example.com",
  "password": "rahasia123",
  "role": "user"
}
```

- `role` **wajib**: `admin`, `kasir`, atau `user`.
- Backend membandingkan dengan role asli di database. Jika beda → `403`:

```json
{ "message": "Role yang dipilih tidak sesuai. Akun ini terdaftar sebagai kasir." }
```

- Kasir yang belum disetujui → `403`:

```json
{ "message": "Akun kasir Anda masih menunggu persetujuan admin." }
```

- Sukses (200) mengembalikan `data.user` dan `data.token`. Simpan token di `SharedPreferences`.

> **Breaking change:** request login lama tanpa `role` sekarang mendapat `400`.
> Flutter wajib mengirim `role` sesuai pilihan di halaman login.

### 2.3 Profil & logout

| Method | Endpoint | Role | Body |
|--------|----------|------|------|
| GET | `/api/auth/profile` | semua login | – |
| PUT | `/api/auth/profile` | semua login | `{ "nama": "...", "email": "..." }` |
| PUT | `/api/auth/password` | semua login | `{ "password_lama": "...", "password_baru": "..." }` |
| POST | `/api/auth/logout` | publik | – |

Logout bersifat client-side: hapus token + data user dari `SharedPreferences`.
Setelah ganti password, arahkan user login ulang.

---

## 3. Matriks Endpoint

| Method | Endpoint | Akses | Keterangan |
|--------|----------|-------|------------|
| POST | `/api/auth/register` | publik | role `user`/`kasir` saja |
| POST | `/api/auth/login` | publik | wajib `role` |
| POST | `/api/auth/logout` | publik | hapus token di client |
| GET | `/api/auth/profile` | admin/kasir/user | profil sendiri |
| PUT | `/api/auth/profile` | admin/kasir/user | update nama/email |
| PUT | `/api/auth/password` | admin/kasir/user | ganti password |
| GET | `/api/categories` | publik | daftar kategori |
| GET | `/api/categories/:id` | publik | detail kategori |
| POST | `/api/categories` | **admin** | tambah kategori |
| PUT | `/api/categories/:id` | **admin** | edit kategori |
| DELETE | `/api/categories/:id` | **admin** | hapus kategori |
| GET | `/api/products` | publik | `?search=` dan/atau `?id_category=` |
| GET | `/api/products/:id` | publik | detail produk |
| POST | `/api/products` | **admin** | multipart, field gambar opsional |
| PUT | `/api/products/:id` | **admin** | multipart |
| DELETE | `/api/products/:id` | **admin** | hapus produk |
| POST | `/api/orders` | admin/kasir/user | buat transaksi/pesanan |
| GET | `/api/orders` | admin/kasir/user | admin: semua; kasir/user: milik sendiri. `?status=` opsional |
| GET | `/api/orders/:id` | admin/kasir/user | admin: semua; lainnya: milik sendiri |
| PATCH | `/api/orders/:id/status` | **admin/kasir** | proses bayar / batalkan |
| GET | `/api/dashboard/admin` | **admin** | statistik admin |
| GET | `/api/dashboard/kasir` | **kasir** | statistik kasir |
| GET | `/api/dashboard/user` | **user** | statistik pelanggan |
| GET | `/api/reports/sales` | **admin** | laporan penjualan |
| GET | `/api/users` | **admin** | daftar akun, `?role=kasir&is_active=0&search=` |
| GET | `/api/users/:id` | **admin** | detail akun |
| POST | `/api/users` | **admin** | buat akun kasir |
| PUT | `/api/users/:id` | **admin** | edit akun kasir (bukan admin) |
| PATCH | `/api/users/:id/status` | **admin** | aktifkan/nonaktifkan akun kasir |

Semua endpoint bertanda login memakai header:

```
Authorization: Bearer <token>
```

Perbedaan response akses:

- `401` – token tidak ada / tidak valid.
- `403` – login, tetapi role tidak berhak atau akun nonaktif.

---

## 4. Produk

`GET /api/products` dan `GET /api/products?id_category=2&search=latte`

Field penting: `id_product`, `id_category`, `nama_produk`, `deskripsi`, `harga`,
`stok`, `is_available`, `gambar_url`, `nama_kategori`.

- Harga di response berupa string desimal, contoh `"15000.00"`.
- `is_available = 0` atau `stok = 0` → tombol tambah ke keranjang/transaksi harus dinonaktifkan di Flutter.
- Munculkan produk tetap boleh; backend tetap menolak transaksi jika stok habis/tidak tersedia.

CRUD produk (admin, `multipart/form-data`):

| Field | Wajib | Tipe |
|-------|-------|------|
| id_category | ya | text |
| nama_produk | ya | text |
| deskripsi | tidak | text |
| harga | ya | text angka ≥ 0 |
| stok | tidak (default 0 saat create) | text angka ≥ 0 |
| is_available | tidak (default 1) | `1`/`0` |
| gambar | tidak | file JPG/PNG/WEBP maks 2 MB |

---

## 5. Transaksi / Pesanan

### 5.1 Buat transaksi

`POST /api/orders` (admin/kasir/user)

```json
{
  "customer_name": "Siti",
  "payment_method": "qris",
  "catatan": "tanpa gula",
  "items": [
    { "id_product": 1, "jumlah": 2 },
    { "id_product": 5, "jumlah": 1 }
  ]
}
```

Aturan backend:
- Harga, subtotal, dan total **tidak diterima dari Flutter**; dihitung dari tabel `products`.
- Stok dicek dengan `FOR UPDATE` di dalam transaksi database, lalu dikurangi.
- `payment_method` wajib `cash`, `qris`, atau `transfer` (default `cash`).
- Status awal selalu `pending`.
- Untuk role `user`, `customer_name` otomatis diisi nama akun jika kosong.
- `id_user` transaksi diambil dari token (tidak bisa diatur dari Flutter).

Response (201):

```json
{
  "message": "Transaksi berhasil dibuat",
  "data": {
    "id_order": 10,
    "order_number": "BRW-1794448365216001",
    "id_user": 3,
    "customer_name": "Siti",
    "total_harga": "48000.00",
    "payment_method": "qris",
    "status": "pending",
    "catatan": "tanpa gula",
    "items": [
      { "id_product": 1, "nama_produk": "Americano", "jumlah": 2, "harga_satuan": 15000, "subtotal": 30000 }
    ]
  }
}
```

Error stok: `400 { "message": "Stok Americano tidak cukup. Sisa stok: 1" }`.
Semua item dibatalkan (rollback) jika salah satu gagal.

### 5.2 Riwayat & detail

`GET /api/orders?status=pending` → `data` berupa array transaksi + `items`.
`GET /api/orders/:id` → `data` transaksi + `items` (ada `gambar_url` untuk struk).

Isolasi data:
- Admin melihat semua.
- Kasir hanya transaksi yang `id_user`-nya kasir tersebut.
- User hanya transaksi miliknya.
- Membuka transaksi orang lain → `403`.

### 5.3 Proses pembayaran / pembatalan

`PATCH /api/orders/:id/status` (admin/kasir)

```json
{ "status": "paid", "payment_method": "cash" }
```

atau

```json
{ "status": "cancelled" }
```

- Hanya transaksi berstatus `pending` yang bisa diubah. `paid`/`cancelled` final → `409`.
- Kasir hanya boleh memproses transaksi miliknya; transaksi user lain → `403`.
- `cancelled` mengembalikan stok semua produk pada transaksi tersebut.
- Response berisi `id_order`, `order_number`, `status`, `payment_method`, `total_harga`.

Alur kasir: buat transaksi → tampilkan total → pilih metode → `PATCH .../status {status:"paid"}` → buka detail → cetak struk.
Alur user: checkout → status `pending` → admin memproses status pesanan.

---

## 6. Dashboard

### `GET /api/dashboard/admin`

```json
{
  "data": {
    "statistik": {
      "total_produk": 6, "total_stok": 120, "total_kategori": 4,
      "total_user": 4, "total_kasir": 2, "total_pelanggan": 1,
      "kasir_menunggu": 1,
      "total_transaksi": 10, "transaksi_pending": 2, "total_pendapatan": 250000,
      "transaksi_hari_ini": 3, "pendapatan_hari_ini": 75000
    },
    "stok_menipis": [{ "id_product": 2, "nama_produk": "Latte", "stok": 3, "is_available": 1 }],
    "transaksi_terbaru": [{ "id_order": 10, "order_number": "BRW-...", "status": "paid", "total_harga": "48000.00", "nama_user": "Kasir A", "role_pembuat": "kasir" }]
  }
}
```

- `total_pendapatan` hanya menghitung transaksi `paid`.
- `kasir_menunggu` = calon kasir dengan `is_active = 0` (badge persetujuan).

### `GET /api/dashboard/kasir`

`statistik`: `total_transaksi`, `transaksi_pending`, `total_pendapatan`,
`transaksi_hari_ini`, `pendapatan_hari_ini`, `total_produk`, `total_stok`,
`produk_tersedia`; plus `transaksi_terbaru` milik kasir tersebut.

### `GET /api/dashboard/user`

`statistik`: `total_pesanan`, `pesanan_pending`, `pesanan_dibayar`,
`pesanan_dibatalkan`, `total_belanja`, `total_produk`, `produk_tersedia`,
`total_kategori`; plus `pesanan_terbaru` milik user tersebut.

Semua angka statistik baru berupa **number** (bukan string).

---

## 7. Laporan Penjualan (admin)

`GET /api/reports/sales?start_date=2026-11-01&end_date=2026-11-30`

- Tanpa query: awal bulan berjalan s/d hari ini.
- Format tanggal `YYYY-MM-DD`; hanya transaksi `paid` yang dihitung.
- `start_date > end_date` → `400`.

Response:

```json
{
  "data": {
    "periode": { "start_date": "2026-11-01", "end_date": "2026-11-30" },
    "ringkasan": { "total_transaksi": 10, "total_pendapatan": 250000, "total_item": 24, "rata_rata_transaksi": 25000 },
    "per_hari": [{ "tanggal": "2026-11-26", "jumlah_transaksi": 3, "pendapatan": 75000 }],
    "per_metode_pembayaran": [{ "payment_method": "qris", "jumlah_transaksi": 4, "total": 100000 }],
    "produk_terlaris": [{ "id_product": 1, "nama_produk": "Americano", "jumlah_terjual": 8, "pendapatan": 120000 }]
  }
}
```

---

## 8. Pengelolaan Akun Kasir (admin)

| Method | Endpoint | Body | Fungsi |
|--------|----------|------|--------|
| GET | `/api/users?role=kasir&is_active=0` | – | daftar kasir menunggu persetujuan |
| GET | `/api/users/:id` | – | detail akun |
| POST | `/api/users` | `{ nama, email, password, role: "kasir" }` | buat kasir aktif |
| PUT | `/api/users/:id` | `{ nama, email, password? }` | edit data kasir |
| PATCH | `/api/users/:id/status` | `{ is_active: 0 }` atau `{ is_active: 1 }` | nonaktifkan / setujui & aktifkan |

- Endpoint ini tidak bisa dipakai untuk mengubah akun admin (`403`).
- Menonaktifkan kasir membuat token kasir tersebut langsung tidak berlaku.
- Response tidak pernah memuat `password_hash`.

---

## 9. Alur Frontend yang Disarankan

### Setelah login
Ambil `role` dari response login (bukan dari pilihan dropdown), simpan `token`,
`id_user`, `nama`, `email`, `role` di `SharedPreferences`, lalu arahkan:

- `admin` → Dashboard Admin
- `kasir` → Dashboard Kasir
- `user` → Beranda User

### Register
- Pilihan role hanya **User** dan **Kasir**.
- Jika Kasir: tampilkan info "menunggu persetujuan admin", jangan simpan token,
  arahkan ke halaman login.
- Jangan pernah mengirim `role: "admin"` dari aplikasi.

### Navigasi per role
**Admin:** Dashboard · Produk · Kategori · Transaksi · Laporan · Kelola Kasir · Profil/Logout

**Kasir:** Dashboard · Buat Transaksi · Daftar Produk · Riwayat Transaksi · Profil/Logout

**User:** Beranda · Kategori · Detail Produk · Keranjang · Checkout · Riwayat Pesanan · Profil/Logout

### Logout
Panggil `POST /api/auth/logout` (opsional), lalu hapus semua data session di
`SharedPreferences`, lalu kembali ke halaman login.

---

## 10. Menjalankan & Menguji

```bash
npm install
npm run seed:admin     # membuat/menyiapkan admin@brewly.com / admin123
npm run dev            # http://localhost:5000
```

Urutan uji manual:

1. Register `user` → langsung dapat token → login role `user`.
2. Register `kasir` → login gagal "menunggu persetujuan".
3. Login admin → `GET /api/users?role=kasir&is_active=0` → `PATCH /api/users/:id/status {is_active:1}`.
4. Login kasir → buat transaksi → `PATCH /api/orders/:id/status {status:"paid"}`.
5. Login kasir/user → coba `POST /api/products` → harus `403`.
6. Login user A → checkout → login user B → `GET /api/orders` tidak memuat pesanan A,
   dan `GET /api/orders/:id` milik A → `403`.
7. Cek stok produk berkurang setelah checkout; batalkan transaksi pending → stok kembali.
8. Buka dashboard masing-masing role; dashboard role lain harus `403`.
9. Admin buka `/api/reports/sales`; kasir/user harus `403`.
10. Nonaktifkan kasir → token kasir lama langsung `403`; aktifkan lagi → login ulang.
