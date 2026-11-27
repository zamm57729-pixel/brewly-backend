# Brewly API – Panduan Testing Thunder Client

Base URL: `http://localhost:5000`

> **Setelah revisi role:** acuan kontrak terbaru ada di [`API_ROLE_ACCESS.md`](./API_ROLE_ACCESS.md).
> Login sekarang wajib mengirim `role` (`admin`/`kasir`/`user`), register publik hanya
> boleh `user`/`kasir`, dan endpoint dashboard/laporan/pengelolaan akun sudah ditambahkan.

Jalankan server dulu:

```bash
npm run dev
```

## Cara pakai di Thunder Client

1. Klik **New Request**.
2. Pilih **Method** (GET / POST / PUT / DELETE).
3. Isi **URL**, contoh: `http://localhost:5000/api/categories`.
4. Untuk request yang butuh login, buka tab **Headers**, tambahkan:
   - `Authorization` : `Bearer <token>`
   - (Token didapat dari response Login/Register)
5. Untuk request yang mengirim data, buka tab **Body** lalu pilih **JSON**.
6. Untuk upload gambar, pilih Body → **Multipart Form**, lalu tambahkan field `gambar` dengan tipe **File**.

Kode status yang dipakai:

| Kode | Arti |
|------|------|
| 200 | Berhasil |
| 201 | Berhasil membuat data baru |
| 400 | Input tidak valid |
| 401 | Belum login / token salah |
| 403 | Login tapi tidak punya hak akses (bukan admin / bukan pemilik data) |
| 404 | Data tidak ditemukan |
| 409 | Data bentrok (email/nama sudah ada, data masih dipakai) |
| 500 | Kesalahan server |

---

## Cara membuat akun admin

Register publik **tidak bisa** membuat admin. Gunakan seeder yang sudah tersedia:

```bash
npm run seed:admin
```

Akun default: `admin@brewly.com` / `admin123`. Untuk akun admin lain, ubah role lewat MySQL:

```sql
UPDATE users SET role = 'admin' WHERE email = 'emailkamu@gmail.com';
```

Lalu login ulang dengan memilih role `admin`.

---

# A. Autentikasi

## 1. Register

- **Method**: POST
- **URL**: `http://localhost:5000/api/auth/register`
- **Headers**: `Content-Type: application/json`
- **Body (JSON)**:

```json
{
  "nama": "Budi Santoso",
  "email": "budi@gmail.com",
  "password": "rahasia123",
  "role": "user"
}
```

> `role` hanya boleh `user` atau `kasir`. Kasir dibuat dengan `is_active = 0` dan
> harus disetujui admin sebelum bisa login (response tidak berisi token).

**Berhasil (201)** – role user

```json
{
  "message": "Register berhasil",
  "data": {
    "user": {
      "id_user": 1,
      "nama": "Budi Santoso",
      "email": "budi@gmail.com",
      "role": "user"
    },
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...."
  }
}
```

**Gagal (400)** – data kurang / password pendek / role admin

```json
{ "message": "Nama, email, dan password wajib diisi" }
```

**Gagal (409)** – email sudah dipakai

```json
{ "message": "Email sudah terdaftar" }
```

## 2. Login

- **Method**: POST
- **URL**: `http://localhost:5000/api/auth/login`
- **Headers**: `Content-Type: application/json`
- **Body (JSON)**:

```json
{
  "email": "budi@gmail.com",
  "password": "rahasia123",
  "role": "user"
}
```

> `role` wajib diisi sesuai jenis akun yang dipilih. Jika tidak sesuai dengan role di
> database, backend mengembalikan `403`.

**Berhasil (200)**

```json
{
  "message": "Login berhasil",
  "data": {
    "user": {
      "id_user": 1,
      "nama": "Budi Santoso",
      "email": "budi@gmail.com",
      "role": "user"
    },
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...."
  }
}
```

**Gagal (403)** – role tidak sesuai / kasir belum disetujui admin

```json
{ "message": "Role yang dipilih tidak sesuai. Akun ini terdaftar sebagai kasir." }
```

**Gagal (401)** – email atau password salah

```json
{ "message": "Email atau password salah" }
```

> Simpan nilai `token` untuk request berikutnya.

## 3. Get Profile (butuh token)

- **Method**: GET
- **URL**: `http://localhost:5000/api/auth/profile`
- **Headers**: `Authorization: Bearer <token>`
- **Body**: tidak ada

**Berhasil (200)**

```json
{
  "message": "Berhasil mengambil profile",
  "data": {
    "id_user": 1,
    "nama": "Budi Santoso",
    "email": "budi@gmail.com",
    "role": "kasir",
    "is_active": 1,
    "created_at": "2026-11-12T01:48:25.000Z"
  }
}
```

**Gagal (401)** – token tidak dikirim

```json
{ "message": "Token tidak ditemukan. Silakan login terlebih dahulu." }
```

**Gagal (401)** – token salah / kedaluwarsa

```json
{ "message": "Token tidak valid atau sudah kedaluwarsa. Silakan login ulang." }
```

## 4. Logout

- **Method**: POST
- **URL**: `http://localhost:5000/api/auth/logout`
- **Headers**: `Content-Type: application/json`
- **Body**: tidak ada

**Berhasil (200)**

```json
{ "message": "Logout berhasil. Silakan hapus token di aplikasi." }
```

> JWT tidak disimpan di server, jadi logout cukup menghapus token di Flutter
> (`SharedPreferences.remove("token")`).

---

# B. Kategori

## 1. Ambil semua kategori (tanpa login)

- **Method**: GET
- **URL**: `http://localhost:5000/api/categories`

**Berhasil (200)**

```json
{
  "message": "Berhasil mengambil data kategori",
  "data": [
    {
      "id_category": 1,
      "nama_kategori": "Coffee",
      "deskripsi": "Aneka minuman berbahan dasar kopi",
      "created_at": "2026-11-12T01:17:14.000Z",
      "updated_at": "2026-11-12T01:17:14.000Z"
    }
  ]
}
```

## 2. Ambil kategori berdasarkan ID

- **Method**: GET
- **URL**: `http://localhost:5000/api/categories/1`

**Berhasil (200)**

```json
{
  "message": "Berhasil mengambil detail kategori",
  "data": {
    "id_category": 1,
    "nama_kategori": "Coffee",
    "deskripsi": "Aneka minuman berbahan dasar kopi",
    "created_at": "2026-11-12T01:17:14.000Z",
    "updated_at": "2026-11-12T01:17:14.000Z"
  }
}
```

**Gagal (404)**

```json
{ "message": "Kategori tidak ditemukan" }
```

## 3. Tambah kategori (admin)

- **Method**: POST
- **URL**: `http://localhost:5000/api/categories`
- **Headers**: `Authorization: Bearer <token admin>`, `Content-Type: application/json`
- **Body (JSON)**:

```json
{
  "nama_kategori": "Tea",
  "deskripsi": "Minuman berbahan dasar teh"
}
```

**Berhasil (201)**

```json
{
  "message": "Kategori berhasil ditambahkan",
  "data": {
    "id_category": 4,
    "nama_kategori": "Tea",
    "deskripsi": "Minuman berbahan dasar teh",
    "created_at": "2026-11-12T01:50:26.000Z",
    "updated_at": "2026-11-12T01:50:26.000Z"
  }
}
```

**Gagal (400)** – nama kosong

```json
{ "message": "Nama kategori wajib diisi" }
```

**Gagal (401)** – tanpa token

```json
{ "message": "Token tidak ditemukan. Silakan login terlebih dahulu." }
```

**Gagal (403)** – login tapi role kasir

```json
{ "message": "Akses ditolak. Endpoint ini hanya untuk admin." }
```

**Gagal (409)** – nama sudah ada (nama_kategori bersifat UNIQUE)

```json
{ "message": "Nama kategori sudah ada" }
```

## 4. Ubah kategori (admin)

- **Method**: PUT
- **URL**: `http://localhost:5000/api/categories/4`
- **Headers**: `Authorization: Bearer <token admin>`, `Content-Type: application/json`
- **Body (JSON)**:

```json
{
  "nama_kategori": "Tea & Herbal",
  "deskripsi": "Minuman teh dan herbal"
}
```

**Berhasil (200)**

```json
{
  "message": "Kategori berhasil diperbarui",
  "data": {
    "id_category": 4,
    "nama_kategori": "Tea & Herbal",
    "deskripsi": "Minuman teh dan herbal",
    "created_at": "2026-11-12T01:50:26.000Z",
    "updated_at": "2026-11-12T01:50:39.000Z"
  }
}
```

**Gagal (404)**: `{ "message": "Kategori tidak ditemukan" }`

**Gagal (409)**: `{ "message": "Nama kategori sudah dipakai kategori lain" }`

## 5. Hapus kategori (admin)

- **Method**: DELETE
- **URL**: `http://localhost:5000/api/categories/4`
- **Headers**: `Authorization: Bearer <token admin>`
- **Body**: tidak ada

**Berhasil (200)**

```json
{ "message": "Kategori berhasil dihapus" }
```

**Gagal (409)** – masih dipakai produk (foreign key)

```json
{ "message": "Kategori tidak bisa dihapus karena masih dipakai oleh produk" }
```

---

# C. Produk

## 1. Ambil semua produk (tanpa login)

- **Method**: GET
- **URL**: `http://localhost:5000/api/products`

**Berhasil (200)**

```json
{
  "message": "Berhasil mengambil data produk",
  "data": [
    {
      "id_product": 1,
      "id_category": 1,
      "nama_produk": "Americano",
      "deskripsi": "Espresso dengan air",
      "harga": "15000.00",
      "stok": 30,
      "gambar": null,
      "is_available": 1,
      "created_at": "2026-11-12T01:17:19.000Z",
      "updated_at": "2026-11-12T01:17:19.000Z",
      "nama_kategori": "Coffee",
      "gambar_url": null
    }
  ]
}
```

> `gambar_url` adalah URL lengkap gambar yang siap dipakai Flutter
> (`Image.network(product["gambar_url"])`).

## 2. Cari produk berdasarkan nama

- **Method**: GET
- **URL**: `http://localhost:5000/api/products?search=latte`

**Berhasil (200)** – hanya produk yang namanya mengandung "latte"

```json
{
  "message": "Berhasil mengambil data produk",
  "data": [
    {
      "id_product": 2,
      "nama_produk": "Caramel Latte",
      "harga": "22000.00",
      "nama_kategori": "Coffee",
      "gambar_url": null
    }
  ]
}
```

Jika tidak ada yang cocok: `{ "message": "Berhasil mengambil data produk", "data": [] }`

## 3. Ambil produk berdasarkan ID

- **Method**: GET
- **URL**: `http://localhost:5000/api/products/3`

**Berhasil (200)**

```json
{
  "message": "Berhasil mengambil detail produk",
  "data": {
    "id_product": 3,
    "id_category": 1,
    "nama_produk": "Cappuccino",
    "deskripsi": "Espresso dengan susu dan foam",
    "harga": "20000.00",
    "stok": 20,
    "gambar": null,
    "is_available": 1,
    "nama_kategori": "Coffee",
    "gambar_url": null
  }
}
```

**Gagal (404)**: `{ "message": "Produk tidak ditemukan" }`

## 4. Tambah produk + upload gambar (admin)

- **Method**: POST
- **URL**: `http://localhost:5000/api/products`
- **Headers**: `Authorization: Bearer <token admin>`
- **Body**: **Multipart Form**

| Field | Tipe | Wajib | Contoh |
|-------|------|-------|--------|
| id_category | Text | Ya | 1 |
| nama_produk | Text | Ya | Kopi Susu Gula Aren |
| deskripsi | Text | Tidak | Kopi susu khas Brewly |
| harga | Text | Ya | 24000 |
| stok | Text | Tidak | 12 |
| is_available | Text | Tidak | 1 |
| gambar | **File** | Tidak | kopi.jpg |

**Berhasil (201)**

```json
{
  "message": "Produk berhasil ditambahkan",
  "data": {
    "id_product": 7,
    "id_category": 1,
    "nama_produk": "Kopi Susu Gula Aren",
    "deskripsi": "Kopi susu khas Brewly",
    "harga": "24000.00",
    "stok": 12,
    "gambar": "/uploads/produk-1794448262173.png",
    "is_available": 1,
    "nama_kategori": "Coffee",
    "gambar_url": "http://localhost:5000/uploads/produk-1794448262173.png"
  }
}
```

**Gagal (400)** – harga bukan angka

```json
{ "message": "Harga wajib berupa angka dan tidak boleh negatif" }
```

**Gagal (400)** – kategori tidak ada

```json
{ "message": "Kategori yang dipilih tidak ditemukan" }
```

**Gagal (400)** – file bukan gambar

```json
{ "message": "Format gambar harus JPG, JPEG, PNG, atau WEBP" }
```

**Gagal (400)** – file lebih dari 2 MB

```json
{ "message": "Ukuran gambar maksimal 2 MB" }
```

**Gagal (403)**: `{ "message": "Akses ditolak. Endpoint ini hanya untuk admin." }`

## 5. Ubah produk (admin)

- **Method**: PUT
- **URL**: `http://localhost:5000/api/products/7`
- **Headers**: `Authorization: Bearer <token admin>`
- **Body**: **Multipart Form** (field sama seperti POST)

> PUT mengganti seluruh data. Kirim semua field lagi (termasuk `deskripsi`).
> Jika tidak mengirim field `stok`, stok lama tetap dipakai.
> Jika mengirim file `gambar` baru, file gambar lama otomatis dihapus.

**Berhasil (200)**

```json
{
  "message": "Produk berhasil diperbarui",
  "data": {
    "id_product": 7,
    "nama_produk": "Kopi Susu Gula Aren",
    "harga": "25000.00",
    "stok": 10,
    "gambar": "/uploads/produk-1794448273589.png",
    "gambar_url": "http://localhost:5000/uploads/produk-1794448273589.png"
  }
}
```

**Gagal (404)**: `{ "message": "Produk tidak ditemukan" }`

## 6. Hapus produk (admin)

- **Method**: DELETE
- **URL**: `http://localhost:5000/api/products/7`
- **Headers**: `Authorization: Bearer <token admin>`

**Berhasil (200)**

```json
{ "message": "Produk berhasil dihapus" }
```

**Gagal (409)** – produk sudah dipakai di transaksi

```json
{
  "message": "Produk tidak bisa dihapus karena sudah ada di riwayat transaksi. Gunakan is_available = 0 untuk menonaktifkan produk."
}
```

---

# D. Transaksi

## 1. Buat transaksi (admin, kasir, atau user)

- **Method**: POST
- **URL**: `http://localhost:5000/api/orders`
- **Headers**: `Authorization: Bearer <token>`, `Content-Type: application/json`
- **Body (JSON)**:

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

> Harga **tidak dikirim** dari Flutter. Backend mengambil `harga` dari tabel
> `products`, menghitung `subtotal` (harga × jumlah) dan `total_harga`
> (jumlah semua subtotal) supaya tidak bisa dimanipulasi dari aplikasi.

**Berhasil (201)**

```json
{
  "message": "Transaksi berhasil dibuat",
  "data": {
    "id_order": 1,
    "order_number": "BRW-1794448365216",
    "customer_name": "Siti",
    "total_harga": "48000.00",
    "payment_method": "qris",
    "status": "pending",
    "catatan": "tanpa gula",
    "items": [
      {
        "id_product": 1,
        "nama_produk": "Americano",
        "jumlah": 2,
        "harga_satuan": 15000,
        "subtotal": 30000
      },
      {
        "id_product": 5,
        "nama_produk": "Chocolate",
        "jumlah": 1,
        "harga_satuan": 18000,
        "subtotal": 18000
      }
    ]
  }
}
```

**Gagal (400)** – items kosong / bukan array

```json
{ "message": "Items tidak boleh kosong. Kirim minimal satu produk." }
```

**Gagal (400)** – produk tidak ada

```json
{ "message": "Produk dengan id 999 tidak ditemukan" }
```

**Gagal (400)** – stok kurang

```json
{ "message": "Stok Butter Croissant tidak cukup. Sisa stok: 15" }
```

**Gagal (400)** – payment_method salah

```json
{ "message": "Payment method harus cash, qris, atau transfer" }
```

**Gagal (401)** – belum login

```json
{ "message": "Token tidak ditemukan. Silakan login terlebih dahulu." }
```

> Jika ada satu item yang gagal, seluruh transaksi dibatalkan (rollback)
> sehingga tidak ada order setengah jadi dan stok tidak berkurang.

## 2. Riwayat transaksi (butuh login)

- **Method**: GET
- **URL**: `http://localhost:5000/api/orders`
- **Headers**: `Authorization: Bearer <token>`

- Login sebagai **kasir** → hanya transaksi yang dilayaninya sendiri.
- Login sebagai **user** → hanya transaksi miliknya sendiri.
- Login sebagai **admin** → semua transaksi dari semua user.

> Proses pembayaran: `PATCH /api/orders/:id/status` body `{ "status": "paid" }`
> (admin/kasir). Pembatalan `{ "status": "cancelled" }` mengembalikan stok.
> Endpoint dashboard: `/api/dashboard/admin|kasir|user`, laporan: `/api/reports/sales`.

**Berhasil (200)**

```json
{
  "message": "Berhasil mengambil riwayat transaksi",
  "data": [
    {
      "id_order": 1,
      "id_user": 2,
      "order_number": "BRW-1794448365216",
      "customer_name": "Siti",
      "total_harga": "48000.00",
      "payment_method": "qris",
      "status": "pending",
      "catatan": "tanpa gula",
      "created_at": "2026-11-12T01:52:45.000Z",
      "nama_user": "Siti Kasir",
      "items": [
        {
          "id_detail": 1,
          "id_order": 1,
          "id_product": 1,
          "jumlah": 2,
          "harga_satuan": "15000.00",
          "subtotal": "30000.00",
          "nama_produk": "Americano"
        }
      ]
    }
  ]
}
```

Jika belum ada transaksi: `{ "message": "Berhasil mengambil riwayat transaksi", "data": [] }`

## 3. Detail transaksi berdasarkan ID (butuh login)

- **Method**: GET
- **URL**: `http://localhost:5000/api/orders/1`
- **Headers**: `Authorization: Bearer <token>`

**Berhasil (200)** – pemilik transaksi atau admin

```json
{
  "message": "Berhasil mengambil detail transaksi",
  "data": {
    "id_order": 1,
    "id_user": 2,
    "order_number": "BRW-1794448365216",
    "total_harga": "48000.00",
    "payment_method": "qris",
    "status": "pending",
    "nama_user": "Siti Kasir",
    "items": [
      {
        "id_detail": 1,
        "id_product": 1,
        "jumlah": 2,
        "harga_satuan": "15000.00",
        "subtotal": "30000.00",
        "nama_produk": "Americano",
        "gambar": null,
        "gambar_url": null
      }
    ]
  }
}
```

**Gagal (403)** – transaksi milik user lain dan bukan admin

```json
{ "message": "Akses ditolak. Ini bukan transaksi milik Anda." }
```

**Gagal (404)**

```json
{ "message": "Transaksi tidak ditemukan" }
```

---

# Urutan testing yang disarankan

1. Register → salin token.
2. Login → salin token.
3. Get Profile (pakai token).
4. Ubah role akun jadi `admin` lewat SQL, login ulang, salin token baru.
5. GET categories → POST category → PUT → DELETE.
6. GET products → GET products?search= → POST product (upload gambar) → PUT → DELETE.
7. POST order → cek stok produk berkurang → GET orders → GET orders/:id.
8. Uji akses: login akun kasir lain → GET /api/orders/1 harus 403.
