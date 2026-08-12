# DOKUMEN HANDOVER & PANDUAN PENGELOLAAN
## PORTAL DIGITAL "JELAJAH SUMBERAGUNG"
**Kecamatan Weleri, Kabupaten Kendal, Jawa Tengah**

---

### 📌 1. OVERVIEW PRODUK
Website **Jelajah Sumberagung** (`http://127.0.0.1:8000/`) adalah portal informasi independen dan media pemberdayaan masyarakat yang dikembangkan untuk memperkenalkan potensi lokal, katalog UMKM mitra pendampingan KKN Undip, insight kesehatan posyandu lansia, galeri visual pedesaan, artikel kabar berita, serta pusat materi edukasi digital Desa Sumberagung.

> **Disclaimer Resmi**: Website ini berfungsi sebagai portal informasi mandiri masyarakat & hasil pendampingan program KKN, dan **BUKAN** merupakan situs web pemerintahan resmi (`.go.id`).

---

### 🔑 2. AKSES CREDENTIAL ADMIN PANEL
- **URL Admin Panel**: `http://127.0.0.1:8000/admin/`
- **Username**: `admin`
- **Password**: `admin123`
- **Tingkat Akses**: *Superuser / Administrator Utama* (Dapat menambah, mengedit, dan menghapus seluruh konten website).

---

### 📋 3. CHECKLIST ACCEPTANCE CRITERIA

#### A. Produk & Konten
- [x] **Home (Beranda)**: Hero banner, video profil liputan, 3 sekilas desa, 4 potensi unggulan, 3 UMKM pilihan, 4 artikel terbaru, galeri visual, & 4 unduhan edukasi.
- [x] **Profil Desa**: Identitas desa, batas administratif, demografi 4.065 jiwa (semester 1 2026), pie chart interaktif, lokasi & iframe Google Maps.
- [x] **Potensi Desa**: Sektor pertanian padi & tembakau, Jalan Usaha Tani, peternakan ruminansia/unggas, kesenian Singo Barong, & gotong royong.
- [x] **Katalog UMKM**: Katalog 15 field UMKM Mitra (Kuliner, Kriya, Minuman, Jasa), lokasi dusun, filter dusun, pencarian nama UMKM, tombol WA, IG, Maps, QRIS, & catatan pendampingan.
- [x] **Insight Kesehatan**: Data agregat posyandu lansia, grafik pie usia, 4 indikator kesehatan (Hipertensi, Gula Darah, Kolesterol, Asam Urat), & indikator tambahan kustom.
- [x] **Artikel & Cerita**: 8 kategori resmi (Desa, UMKM, Kesehatan, Lingkungan, Pertanian, Edukasi, Pemberdayaan, Kegiatan), baca artikel selengkapnya, & sidebar 3 artikel terkait.
- [x] **Galeri Desa**: Tampilan Masonry Grid responsif 8 kategori visual dengan auto-kompresi JPEG saat admin mengunggah foto.
- [x] **Program Pemberdayaan**: 9 field struktur program (Nama, Latar Belakang, Permasalahan, Tujuan, Sasaran, Pelaksanaan, Hasil, Luaran, 3 Foto Dokumentasi).
- [x] **Pusat Edukasi**: Repositori 8 jenis berkas (Modul, Panduan, Poster, Leaflet, Booklet, Flashcard, Playbook, PDF) dengan tombol unduh langsung.
- [x] **Tentang Website**: 4 pilar tujuan portal, disclaimer non-pemerintah, & panduan keberlanjutan program.
- [x] **Global Search**: Fitur pencarian instan dari navbar yang mencari sekaligus di Artikel, UMKM, Potensi, & Edukasi.

#### B. UX & Responsivitas Perangkat
- [x] **Smartphone (Prioritas 1)**: Layout 1 kolom presisi, hamburger drawer menu mulus, tombol WhatsApp/Maps terakses 1x tekan.
- [x] **Laptop/Desktop (Prioritas 2)**: Tampilan utuh tanpa terpotong pada browser zoom 100% hingga 75%.
- [x] **Tablet (Prioritas 3)**: Grid 2-3 kolom fleksibel.

#### C. Proteksi & Keamanan Data
- [x] **CSRF Protection**: Token `{% csrf_token %}` di seluruh formulir.
- [x] **Validasi Upload**: Pembatasan ekstensi `.pdf`, `.png`, `.jpg`, `.jpeg`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.zip` & pembatasan ukuran berkas maks **10 MB**.
- [x] **Privasi Data**: Hanya menampilkan kontak publik terizin milik pelaku UMKM / perangkat desa.

#### D. Performa & Optimasi
- [x] **Auto-Kompresi PIL**: Foto galeri otomatis dikompresi ke max width 1200px / JPEG ~150KB–300KB.
- [x] **Lazy Loading**: Atribut `loading="lazy"` pada gambar & iframe.
- [x] **GZip Response Compression**: Middleware `GZipMiddleware` aktif di `settings.py`.
- [x] **Embed Video**: Menggunakan YouTube iframe sehingga hemat bandwidth server.

---

### 💾 4. PANDUAN BACKUP DATABASE & MEDIA

#### Command Backup Data (JSON Dump):
```bash
python manage.py dumpdata --exclude auth.permission --exclude contenttypes > backup_data.json
```

#### Command Restore Data (JSON Load):
```bash
python manage.py loaddata backup_data.json
```

#### Backup Berkas Foto & Media Upload:
Cukup salin (copy) folder `media/` dan `CONTENT/` ke media penyimpanan terpisah secara berkala.

---

### 📖 5. PANDUAN PENGELOLAAN HARIAN UNTUK ADMIN PENGELOLA
1. **Tambah Artikel Baru**: Masuk Admin ➔ Klik **Artikel & Edukasi** ➔ Klik **Add Artikel** ➔ Isi Judul, Kategori, Ringkasan, Konten ➔ Centang *Dipublikasikan* ➔ Simpan.
2. **Tambah / Edit UMKM**: Masuk Admin ➔ Klik **UMKM Mitra** ➔ Isi data usaha, lokasi dusun, nomor WA, IG, Maps, QRIS, & foto ➔ Simpan.
3. **Tambah Foto Galeri**: Masuk Admin ➔ Klik **Galeri Visual** ➔ Upload foto (otomatis dikompresi sistem agar ringan) ➔ Simpan.
4. **Unggah Materi Edukasi**: Masuk Admin ➔ Klik **Materi Edukasi** ➔ Pilih jenis berkas ➔ Upload berkas PDF/PNG ➔ Simpan.

---
*Dokumen Handover ini dibuat secara resmi untuk penyerahan aplikasi Web Jelajah Sumberagung.*
