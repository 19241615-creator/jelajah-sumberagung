from django.db import models

class InsightKesehatan(models.Model):
    judul_kegiatan = models.CharField(max_length=200, help_text="Contoh: Skrining Kesehatan Lansia Dusun Kemiri", verbose_name="Judul Kegiatan")
    tanggal_kegiatan = models.DateField(verbose_name="Tanggal Pelaksanaan")
    lokasi = models.CharField(max_length=150, default="Posyandu Lansia Dusun Kemiri", verbose_name="Lokasi Skrining")
    
    # 1. Jumlah Peserta & Demografi Jumlah Real
    jumlah_peserta = models.PositiveIntegerField(default=45, help_text="Total jumlah warga peserta program", verbose_name="Total Jumlah Peserta")
    
    jumlah_lakilaki = models.PositiveIntegerField(default=16, help_text="Jumlah riil peserta laki-laki (misal: 16)", verbose_name="Jumlah Peserta Laki-laki")
    jumlah_perempuan = models.PositiveIntegerField(default=29, help_text="Jumlah riil peserta perempuan (misal: 29)", verbose_name="Jumlah Peserta Perempuan")

    @property
    def total_demografi(self):
        total = self.jumlah_lakilaki + self.jumlah_perempuan
        return total if total > 0 else self.jumlah_peserta

    @property
    def lakilaki_persen(self):
        total = self.total_demografi
        if total <= 0:
            return 0
        return round((self.jumlah_lakilaki / total * 100), 1)

    @property
    def perempuan_persen(self):
        total = self.total_demografi
        if total <= 0:
            return 0
        return round((self.jumlah_perempuan / total * 100), 1)

    @property
    def lakilaki_persen_css(self):
        return str(self.lakilaki_persen).replace(',', '.')

    @property
    def perempuan_persen_css(self):
        return str(self.perempuan_persen).replace(',', '.')

    @property
    def lakilaki_svg_x(self):
        import math
        angle_deg = (self.lakilaki_persen / 100.0) * 360.0 - 90.0
        rad = math.radians(angle_deg)
        return str(round(100 + 80 * math.cos(rad), 2)).replace(',', '.')

    @property
    def lakilaki_svg_y(self):
        import math
        angle_deg = (self.lakilaki_persen / 100.0) * 360.0 - 90.0
        rad = math.radians(angle_deg)
        return str(round(100 + 80 * math.sin(rad), 2)).replace(',', '.')

    @property
    def lakilaki_large_arc(self):
        return 1 if self.lakilaki_persen > 50 else 0

    @property
    def perempuan_large_arc(self):
        return 1 if self.perempuan_persen > 50 else 0



    # 2. Rentang Usia (Jumlah Riil Warga & Persentase Otomatis)
    jumlah_usia_60_65 = models.PositiveIntegerField(default=14, help_text="Jumlah riil warga usia 60-65 tahun (misal: 14)", verbose_name="Jumlah Usia 60-65 Th (Orang)")
    jumlah_usia_66_70 = models.PositiveIntegerField(default=22, help_text="Jumlah riil warga usia 66-70 tahun (misal: 22)", verbose_name="Jumlah Usia 66-70 Th (Orang)")
    jumlah_usia_71_75 = models.PositiveIntegerField(default=7, help_text="Jumlah riil warga usia 71-75 tahun (misal: 7)", verbose_name="Jumlah Usia 71-75 Th (Orang)")
    jumlah_usia_75_plus = models.PositiveIntegerField(default=2, help_text="Jumlah riil warga usia 75+ tahun (misal: 2)", verbose_name="Jumlah Usia 75+ Th (Orang)")

    @property
    def total_warga_usia(self):
        t = self.jumlah_usia_60_65 + self.jumlah_usia_66_70 + self.jumlah_usia_71_75 + self.jumlah_usia_75_plus
        return t if t > 0 else self.total_demografi

    @property
    def persen_usia_60_65(self):
        t = self.total_warga_usia
        return round((self.jumlah_usia_60_65 / t * 100), 1) if t > 0 else 0

    @property
    def persen_usia_66_70(self):
        t = self.total_warga_usia
        return round((self.jumlah_usia_66_70 / t * 100), 1) if t > 0 else 0

    @property
    def persen_usia_71_75(self):
        t = self.total_warga_usia
        return round((self.jumlah_usia_71_75 / t * 100), 1) if t > 0 else 0

    @property
    def persen_usia_75_plus(self):
        t = self.total_warga_usia
        return round((self.jumlah_usia_75_plus / t * 100), 1) if t > 0 else 0

    @property
    def persen_usia_60_65_css(self):
        return str(self.persen_usia_60_65).replace(',', '.')

    @property
    def persen_usia_66_70_css(self):
        return str(self.persen_usia_66_70).replace(',', '.')

    @property
    def persen_usia_71_75_css(self):
        return str(self.persen_usia_71_75).replace(',', '.')

    @property
    def persen_usia_75_plus_css(self):
        return str(self.persen_usia_75_plus).replace(',', '.')


    # 3. Gula Darah (Input Jumlah Orang, Output Persen Otomatis)
    jumlah_gula_darah_diatas = models.PositiveIntegerField(default=31, help_text="Jumlah riil peserta dengan gula darah di atas acuan (misal: 31 orang dari 45 peserta)", verbose_name="Jumlah Orang Gula Darah Di Atas Acuan")
    gula_darah_ket = models.CharField(max_length=100, default="Di atas rentang acuan", verbose_name="Keterangan Gula Darah")

    @property
    def gula_darah_persen(self):
        t = self.total_demografi
        return round((self.jumlah_gula_darah_diatas / t * 100), 1) if t > 0 else 0

    @property
    def gula_darah_persen_css(self):
        return str(self.gula_darah_persen).replace(',', '.')

    # 4. Kolesterol (Input Jumlah Orang, Output Persen Otomatis)
    jumlah_kolesterol_diatas = models.PositiveIntegerField(default=19, help_text="Jumlah riil peserta dengan kolesterol di atas acuan (misal: 19 orang dari 45 peserta)", verbose_name="Jumlah Orang Kolesterol Di Atas Acuan")
    kolesterol_ket = models.CharField(max_length=100, default="Di atas rentang acuan", verbose_name="Keterangan Kolesterol")

    @property
    def kolesterol_persen(self):
        t = self.total_demografi
        return round((self.jumlah_kolesterol_diatas / t * 100), 1) if t > 0 else 0

    @property
    def kolesterol_persen_css(self):
        return str(self.kolesterol_persen).replace(',', '.')

    # 5. Asam Urat (Input Jumlah Orang, Output Persen Otomatis)
    jumlah_asam_urat_normal = models.PositiveIntegerField(default=38, help_text="Jumlah riil peserta dengan asam urat normal (misal: 38 orang dari 45 peserta)", verbose_name="Jumlah Orang Asam Urat Normal")
    asam_urat_ket = models.CharField(max_length=100, default="Dalam rentang normal", verbose_name="Keterangan Asam Urat")

    @property
    def asam_urat_persen(self):
        t = self.total_demografi
        return round((self.jumlah_asam_urat_normal / t * 100), 1) if t > 0 else 0

    @property
    def asam_urat_persen_css(self):
        return str(self.asam_urat_persen).replace(',', '.')

    # 6. Tekanan Darah (Input Jumlah Orang, Output Persen Otomatis)
    jumlah_tekanan_darah_diatas = models.PositiveIntegerField(default=27, help_text="Jumlah riil peserta dengan hipertensi / tekanan darah tinggi (misal: 27 orang dari 45 peserta)", verbose_name="Jumlah Orang Tekanan Darah Di Atas Normal")
    tekanan_darah_ket = models.CharField(max_length=100, default="Hipertensi / Di atas normal", verbose_name="Keterangan Tekanan Darah")

    @property
    def tekanan_darah_persen(self):
        t = self.total_demografi
        return round((self.jumlah_tekanan_darah_diatas / t * 100), 1) if t > 0 else 0

    @property
    def tekanan_darah_persen_css(self):
        return str(self.tekanan_darah_persen).replace(',', '.')


    # 7. Indikator Lain Yang Diperiksa
    indikator_lain = models.TextField(blank=True, default="Pemeriksaan Penimbangan Berat Badan (BB), Tinggi Badan (TB), Indeks Massa Tubuh (IMT), & Pengukuran Lingkar Perut", help_text="Daftar indikator atau fisik lain yang diperiksa saat skrining", verbose_name="Indikator Lain Yang Diperiksa")

    # Narasi & Disclaimer
    ringkasan_hasil = models.TextField(help_text="Kutipan ringkasan hasil skrining", verbose_name="Ringkasan Hasil")
    detail_kegiatan = models.TextField(blank=True, help_text="Catatan pelaksanaan kegiatan pendampingan KKN", verbose_name="Catatan Pelaksanaan")
    disclaimer = models.TextField(
        default="Data pada halaman ini merupakan ringkasan hasil kegiatan/skrining peserta program dan tidak merepresentasikan kondisi kesehatan seluruh masyarakat Desa Sumberagung. Informasi ditampilkan untuk tujuan dokumentasi dan edukasi, bukan sebagai diagnosis medis.",
        help_text="Disclaimer medis & parsial data",
        verbose_name="Disclaimer Medis"
    )
    gambar = models.ImageField(upload_to='insight/', blank=True, null=True, verbose_name="Dokumentasi Skrining")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Insight Kesehatan KKN"
        verbose_name_plural = "Daftar Insight Kesehatan KKN"
        ordering = ['-tanggal_kegiatan']

    def __str__(self):
        return f"{self.judul_kegiatan} ({self.tanggal_kegiatan})"


class IndikatorLain(models.Model):
    insight = models.ForeignKey(InsightKesehatan, on_delete=models.CASCADE, related_name='indikator_tambahan', verbose_name="Insight Kesehatan")
    nama_indikator = models.CharField(max_length=100, help_text="Contoh: Lingkar Perut, Hemoglobin (HB), IMT, dll.", verbose_name="Nama Indikator")
    nilai_persen = models.CharField(max_length=50, help_text="Contoh: 40% atau 12.5 g/dL", verbose_name="Nilai / Persentase")
    keterangan = models.CharField(max_length=150, help_text="Contoh: Di atas rentang acuan / Normal", verbose_name="Keterangan Status")

    class Meta:
        verbose_name = "Indikator Tambahan Skrining"
        verbose_name_plural = "Daftar Indikator Tambahan Skrining"

    def __str__(self):
        return f"{self.nama_indikator}: {self.nilai_persen} ({self.keterangan})"



