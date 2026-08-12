# Panduan Pengelolaan & Handover Portal "Jelajah Sumberagung"

Dokumen ini disusun untuk memudahkan pengelola (Perangkat Desa / Tim KKN berikutnya) dalam mengoperasikan dan memelihara portal mandiri **Jelajah Sumberagung**.

---

## 🔑 1. Kredensial Login Admin (CMS)
- **URL Admin Panel**: `http://127.0.0.1:8000/admin/`
- **Username**: `admin`
- **Password**: `admin123`

*(Catatan: Segera ubah password superuser melalui admin panel demi keamanan di lingkungan produksi).*

---

## 🚀 2. Cara Menjalankan Server Lokal (Development)
1. Buka terminal / command prompt di folder proyek: `c:\laravel10\Web Jelajah Sumberagung`
2. Jalankan perintah:
   ```bash
   python manage.py runserver
   ```
3. Akses website melalui browser di: `http://127.0.0.1:8000/`

---

## 📝 3. Panduan Pengelolaan Konten (CMS Django Admin)

### A. Menambah / Mengedit UMKM Mitra KKN
1. Login ke admin panel (`/admin/`).
2. Pilih menu **Daftar UMKM Mitra** → Klik **+ Tambah**.
3. Isi **Nama UMKM**, **Pemilik**, **Kategori**, **Deskripsi**, **No WhatsApp** (format: `628xxxx`), dan **Foto Produk**.
4. Centang **Tampilkan di beranda** jika ingin menampilkan di halaman utama.
5. Klik **Simpan**.

### B. Menambah / Mengedit Artikel & Cerita Desa
1. Pilih menu **Daftar Artikel & Cerita** → Klik **+ Tambah**.
2. Isi **Judul**, **Kategori**, **Ringkasan**, **Konten Lengkap**, dan **Gambar Header**.
3. Centang **Is Published** agar artikel tampil publik.
4. Klik **Simpan**.

### C. Mengunggah Foto Galeri Desa
1. Pilih menu **Daftar Galeri Foto** → Klik **+ Tambah**.
2. Isi **Judul Foto**, **Kategori** (Pertanian/UMKM/Budaya/Masyrakat/Pemberdayaan), dan **File Gambar**.
3. Klik **Simpan**.

### D. Mengunggah Materi Edukasi (Modul PDF & Poster)
1. Pilih menu **Daftar Materi Edukasi** → Klik **+ Tambah**.
2. Isi **Judul Materi**, **Jenis File** (PDF/Modul/Poster), **File Upload** (PDF/Image), dan **Ukuran File** (misal: `PDF • 2.4 MB`).
3. Klik **Simpan**.

---

## 💾 4. Prosedur Backup & Restore Data
Karena menggunakan **SQLite3**, seluruh database berada dalam satu file `db.sqlite3`.

- **Cara Backup Data**:
  Cukup salin / copy file `db.sqlite3` dan simpan ke media penyimpanan aman (Google Drive / Flashdisk).
- **Cara Restore Data**:
  Timpa kembali file `db.sqlite3` lama dengan file cadangan `db.sqlite3` hasil backup.

---

## ⚖️ 5. Catatan Privasi & Status Hukum Website
- Portal ini **bukan kanal resmi Pemerintah Desa Sumberagung**.
- Jangan mempublikasikan data pribadi sensitif (NIK, Nomor KK, Rekam Medis Individu).
- Seluruh data kesehatan bersifat parsial dari hasil skrining pendampingan program KKN Undip.
