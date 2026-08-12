from django.core.management.base import BaseCommand
from core.models import ProfilDesa, PotensiDesa
from umkm.models import UMKM
from artikel.models import Artikel
from galeri.models import Galeri
from edukasi.models import MateriEdukasi
from insight.models import InsightKesehatan
import datetime

class Command(BaseCommand):
    help = 'Seeds initial data for Jelajah Sumberagung'

    def handle(self, *args, **options):
        self.stdout.write('Seeding data...')

        # 1. Profil Desa
        profil, created = ProfilDesa.objects.get_or_create(
            id=1,
            defaults={
                'judul': 'Profil Desa Sumberagung',
                'tentang': 'Desa Sumberagung berlokasi di Kecamatan Weleri, Kabupaten Kendal, Provinsi Jawa Tengah. Desa ini memiliki lanskap pedesaan agraris yang asri dengan semangat gotong royong warga yang erat.',
                'sejarah': '[DATA SEJARAH DESA BELUM TERSEDIA - Membutuhkan validasi dokumen resmi pemerintah desa]',
                'geografis': 'Terletak di kawasan produktif Kecamatan Weleri, Kabupaten Kendal. Wilayah didominasi oleh perawahan, perkebunan, dan pemukiman warga.',
                'demografi': '[DATA DEMOGRAFI & JUMLAH PENDUDUK BELUM TERSEDIA - Membutuhkan pendataan resmi terbaru]',
                'lokasi_alamat': 'Dusun Bojong, RT 002 / RW 005, Desa Sumberagung, Kec. Weleri, Kab. Kendal, Jawa Tengah 51355',
                'video_url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'
            }
        )

        # 2. Potensi Desa
        potensi_list = [
            {
                'judul': 'Pertanian Padi & Tembakau',
                'kategori': 'pertanian',
                'ringkasan': 'Hamparan lahan subur penopang ketahanan pangan lokal dengan hasil bumi berkualitas tinggi.',
                'icon_name': 'agriculture'
            },
            {
                'judul': 'Peternakan Mandiri',
                'kategori': 'peternakan',
                'ringkasan': 'Pengembangan peternakan sapi dan kambing mandiri yang mendukung perekonomian warga secara berkelanjutan.',
                'icon_name': 'pets'
            },
            {
                'judul': 'UMKM & Olahan Makanan',
                'kategori': 'umkm',
                'ringkasan': 'Ragam produk olahan pangan dan kriya olahan buatan tangan terampil masyarakat lokal.',
                'icon_name': 'storefront'
            },
            {
                'judul': 'Budaya & Gotong Royong',
                'kategori': 'budaya',
                'ringkasan': 'Tradisi kesenian dan kearifan lokal yang terus dijaga melintasi generasi.',
                'icon_name': 'diversity_3'
            }
        ]
        for p in potensi_list:
            PotensiDesa.objects.get_or_create(judul=p['judul'], defaults=p)

        # 3. UMKM Mitra KKN
        umkm_list = [
            {
                'nama_umkm': 'Keripik Pisang Bu Ani',
                'pemilik': 'Bu Ani',
                'kategori': 'kuliner',
                'deskripsi': 'Olahan keripik pisang renyah dengan berbagai varian rasa manis dan gurih, diproduksi menggunakan bahan baku pisang lokal berkualitas.',
                'whatsapp': '6281234567890',
                'instagram': 'keripikbuani_sumberagung',
                'alamat': 'Dusun Bojong, Desa Sumberagung',
                'is_featured': True
            },
            {
                'nama_umkm': 'Kerajinan Bambu Pak Budi',
                'pemilik': 'Pak Budi',
                'kategori': 'kriya',
                'deskripsi': 'Kerajinan tangan anyaman bambu fungsional dan estetis, mulai dari keranjang, alat rumah tangga, hingga hiasan dinding.',
                'whatsapp': '6281234567891',
                'instagram': 'bambukreatif_sumberagung',
                'alamat': 'Desa Sumberagung',
                'is_featured': True
            },
            {
                'nama_umkm': 'Kopi Seduh Sumberagung',
                'pemilik': 'Pak Joko',
                'kategori': 'minuman',
                'deskripsi': 'Kopi robusta khas hasil panenan petani lokal yang disangrai secara tradisional menghasilkan aroma dan citarasa mantap.',
                'whatsapp': '6281234567892',
                'instagram': 'kopisumberagung',
                'alamat': 'Desa Sumberagung',
                'is_featured': True
            }
        ]
        for u in umkm_list:
            UMKM.objects.get_or_create(nama_umkm=u['nama_umkm'], defaults=u)

        # 4. Artikel Terbaru
        artikel_list = [
            {
                'judul': 'Gotong Royong Perbaikan Saluran Irigasi Sambut Musim Tanam',
                'kategori': 'desa',
                'ringkasan': 'Masyarakat Desa Sumberagung bahu-membahu membersihkan dan memperbaiki saluran irigasi guna memastikan aliran air lancar.',
                'konten': '<p>Gotong royong merupakan tradisi yang melekat kuat di Desa Sumberagung. Menjelang musim tanam, warga desa berkumpul untuk membersihkan saluran irigasi sawah...</p>',
                'is_featured': True
            },
            {
                'judul': 'Pelatihan Digital Marketing Bantu UMKM Perluas Pasar',
                'kategori': 'umkm',
                'ringkasan': 'Program pendampingan KKN Undip memberikan pelatihan pembuatan profil usaha online dan kemasan produk bagi UMKM desa.',
                'konten': '<p>Dalam rangka meningkatkan daya saing UMKM lokal, tim KKN menginisiasi sesi pelatihan digital marketing sederhana...</p>',
                'is_featured': True
            },
            {
                'judul': 'Posyandu Lansia Rutin Digelar Tingkatkan Kualitas Hidup',
                'kategori': 'kesehatan',
                'ringkasan': 'Kegiatan penimbangan, cek gula darah, dan edukasi pola makan sehat dilaksanakan secara berkala di Posyandu.',
                'konten': '<p>Pelayanan kesehatan warga lanjut usia menjadi perhatian utama dalam kegiatan pendampingan kesehatan desa...</p>',
                'is_featured': True
            },
            {
                'judul': 'Program Penanaman Pohon di Kawasan Mata Air Desa',
                'kategori': 'pemberdayaan',
                'ringkasan': 'Aksi penghijauan dilakukan sebagai upaya menjaga kelestarian pasokan air bersih dan mencegah erosi.',
                'konten': '<p>Penanaman bibit pohon buah dan pelindung dilaksanakan bersama pemuda desa dan mahasiswa KKN...</p>',
                'is_featured': True
            }
        ]
        for a in artikel_list:
            Artikel.objects.get_or_create(judul=a['judul'], defaults=a)

        # 5. Materi Edukasi
        edukasi_list = [
            {
                'judul': 'Modul Pemasaran Digital UMKM Desa',
                'jenis_file': 'modul',
                'ukuran_file': 'PDF • 2.4 MB',
                'deskripsi': 'Panduan praktis mengelola media sosial dan pendaftaran lokasi usaha di Google Maps bagi pelaku usaha kecil.',
                'icon_type': 'picture_as_pdf',
                'is_featured': True
            },
            {
                'judul': 'Buku Saku PHBS Keluarga Sehat',
                'jenis_file': 'pdf',
                'ukuran_file': 'PDF • 1.8 MB',
                'deskripsi': 'Buku panduan Pola Hidup Bersih dan Sehat untuk pencegahan penyakit dan pencegahan stunting pada anak.',
                'icon_type': 'picture_as_pdf',
                'is_featured': True
            },
            {
                'judul': 'Panduan Pembuatan Pupuk Kompos Organik',
                'jenis_file': 'modul',
                'ukuran_file': 'PDF • 3.1 MB',
                'deskripsi': 'Langkah-langkah pengolahan limbah rumah tangga dan pertanian menjadi pupuk kompos ramah lingkungan.',
                'icon_type': 'picture_as_pdf',
                'is_featured': True
            },
            {
                'judul': 'Poster Pemilahan Sampah Organik & Anorganik',
                'jenis_file': 'poster',
                'ukuran_file': 'PNG • 1.2 MB',
                'deskripsi': 'Infografis edukasi tata cara pemilahan sampah di tingkat rumah tangga.',
                'icon_type': 'image',
                'is_featured': True
            }
        ]
        for e in edukasi_list:
            MateriEdukasi.objects.get_or_create(judul=e['judul'], defaults=e)

        # 6. Insight Kesehatan
        InsightKesehatan.objects.get_or_create(
            judul_kegiatan='Skrining Kesehatan Lansia & Balita Program KKN Undip',
            defaults={
                'tanggal_kegiatan': datetime.date(2026, 2, 1),
                'lokasi': 'Posyandu Dusun Bojong, Desa Sumberagung',
                'jumlah_peserta': 45,
                'ringkasan_hasil': 'Telah dilakukan pemeriksaan tekanan darah, gula darah sewaktu, dan penimbangan berat badan balita untuk 45 warga peserta program pendampingan.',
                'detail_kegiatan': 'Kegiatan berjalan lancar dengan antusiasme tinggi dari para lansia dan ibu balita. Hasil skrining diserahkan kepada kader posyandu sebagai catatan pendampingan.',
                'disclaimer': 'Data kesehatan ini merupakan hasil skrining/kegiatan pendampingan program KKN Undip untuk peserta terdaftar, bukan merupakan database resmi atau data kesehatan seluruh masyarakat Desa Sumberagung.'
            }
        )

        # 7. Galeri Foto
        galeri_list = [
            {'judul': 'Kecerian Acara Warga Desa', 'kategori': 'masyarakat', 'keterangan': 'Suasana kebersamaan masyarakat Sumberagung dalam kegiatan desa.', 'is_featured': True},
            {'judul': 'Hasil Panen Pertanian', 'kategori': 'potensi', 'keterangan': 'Hasil bumi segar pertanian Desa Sumberagung.', 'is_featured': True},
            {'judul': 'Pendampingan UMKM Lokal', 'kategori': 'umkm', 'keterangan': 'Mahasiswa KKN bersama pelaku UMKM dalam pembuatan kemasan.', 'is_featured': True},
            {'judul': 'Lanskap Perawahan Asri', 'kategori': 'potensi', 'keterangan': 'Pemandangan hijau sawah Sumberagung di pagi hari.', 'is_featured': True},
        ]
        # 8. Program Pemberdayaan Berkelanjutan
        from core.models import ProgramPemberdayaan
        pemberdayaan_list = [
            {
                'nama_program': 'Digital Branding & Implementasi QRIS UMKM Mitra',
                'kategori_sektor': 'umkm',
                'icon_name': 'storefront',
                'latar_belakang': 'Pelaku UMKM kuliner dan kriya di Desa Sumberagung memiliki produk berkualitas tinggi, namun desain kemasan belum modern dan sistem transaksi masih 100% tunai konvensional.',
                'permasalahan': 'Keterbatasan akses pasar luar desa dan belum tersedianya saluran pembayaran digital cashless.',
                'tujuan': 'Meningkatkan nilai jual produk lokal melalui pendampingan desain logo, standing pouch kemasan modern, serta adopsi pembayaran QRIS.',
                'sasaran': '15 Pelaku UMKM Unggulan Desa Sumberagung',
                'pelaksanaan': 'Pendampingan intensif selama 4 minggu meliputi product photography, perancangan logo baru, cetak stiker standing pouch, dan pendaftaran merchant QRIS.',
                'hasil': '15 UMKM berhasil memiliki branding profesional baru dan 100% merchant telah aktif menerima pembayaran digital QRIS.',
                'luaran': 'Desain Logo Baru, Stiker Label Kemasan, Standee Akrilik QRIS, dan Katalog Fisik/Digital UMKM',
                'is_executed': True
            },
            {
                'nama_program': 'Posyandu Lansia & Skrining Kesehatan Metabolik',
                'kategori_sektor': 'kesehatan',
                'icon_name': 'health_and_safety',
                'latar_belakang': 'Tingginya risiko penyakit tidak menular (PTM) pada warga berusia lanjut di pedesaan yang jarang melakukan pemeriksaan berkala.',
                'permasalahan': 'Kurangnya kesadaran deteksi dini tekanan darah, gula darah sewaktu, kolesterol, dan asam urat pada kelompok lansia.',
                'tujuan': 'Melakukan pemantauan kondisi fisik dan indikator metabolik lansia secara berkala serta memberikan konseling gizi dan distribusi PMT sehat.',
                'sasaran': 'Warga Lansia Usia 60+ Tahun Dusun Kemiri & Bojong',
                'pelaksanaan': 'Pemeriksaan rutin setiap awal bulan bersama Kader Posyandu Lansia, pencatatan KMS, dan konseling gizi harian.',
                'hasil': 'Tercatat 45+ lansia mengikuti skrining rutin dengan pelaporan grafik kesehatan yang diserahkan kepada Puskesmas Weleri.',
                'luaran': 'Buku Rekap Skrining Kesehatan, Leaflet Konseling Gizi Lansia, Paket PMT Nutrisi Sehat',
                'is_executed': True
            },
            {
                'nama_program': 'Pembuatan Lubang Resapan Biopori & Pestisida Nabati',
                'kategori_sektor': 'lingkungan',
                'icon_name': 'eco',
                'latar_belakang': 'Potensi genangan air saat musim hujan dan penggunaan pestisida kimia berlebih yang berisiko merusak unsur hara tanah sawah.',
                'permasalahan': 'Limbah sampah organik rumah tangga belum terolah dan minimnya penggunaan racikan organik untuk mengendalikan hama tanaman.',
                'tujuan': 'Meningkatkan daya serap air tanah melalui biopori dan mengedukasi racikan pestisida nabati dari bahan dapur dan rempah herbal.',
                'sasaran': 'Kelompok Tani & Ibu Rumah Tangga Desa Sumberagung',
                'pelaksanaan': 'Pelatihan pembuatan pipa biopori di pekarangan dan workshop peracikan larutan pestisida nabati dari daun mimba dan bawang putih.',
                'hasil': 'Terpasang 20+ titik biopori di pemukiman warga dan kelompok tani mulai mengaplikasikan pestisida organik ramah lingkungan.',
                'luaran': 'Titik Resapan Biopori Aktif, Modul Racikan Pestisida Nabati, Botol Sampel Pestisida Organik',
                'is_executed': True
            },
            {
                'nama_program': 'Media Pembelajaran Kreatif & Playbook Edukasi Anak',
                'kategori_sektor': 'edukasi',
                'icon_name': 'school',
                'latar_belakang': 'Perlu adanya sarana edukasi interaktif yang menarik untuk meningkatkan minat belajar dan literasi anak-anak desa di luar jam sekolah.',
                'permasalahan': 'Terbatasnya variasi media pembelajaran visual yang menyenangkan di pos baca desa.',
                'tujuan': 'Menyediakan media belajar visual berbasis poster interaktif, flashcard kosakata, dan playbook pembelajaran karakter.',
                'sasaran': 'Anak-anak Usia Sekolah Dasar (SD/MI) Desa Sumberagung',
                'pelaksanaan': 'Sesi belajar bersama akhir pekan (Rumah Belajar Warga) dengan pemanfaatan permainan edukatif dan kartu cerita.',
                'hasil': 'Anak-anak antusias mengikuti sesi belajar dan literasi membaca anak meningkat secara signifikan.',
                'luaran': 'Flashcard Edukasi Visual, Poster Infografis Pembelajaran, dan Playbook Belajar Mandiri',
                'is_executed': True
            }
        ]
        for pb in pemberdayaan_list:
            ProgramPemberdayaan.objects.get_or_create(nama_program=pb['nama_program'], defaults=pb)

        self.stdout.write(self.style.SUCCESS('Successfully seeded initial data!'))

