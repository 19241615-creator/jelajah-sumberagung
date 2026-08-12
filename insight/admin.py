from django.contrib import admin
from .models import InsightKesehatan, IndikatorLain

class IndikatorLainInline(admin.TabularInline):
    model = IndikatorLain
    extra = 1
    verbose_name = "Indikator Tambahan Skrining"
    verbose_name_plural = "Indikator-Indikator Tambahan Skrining (Tampil jika diisi)"

@admin.register(InsightKesehatan)
class InsightKesehatanAdmin(admin.ModelAdmin):
    inlines = [IndikatorLainInline]
    list_display = (
        'judul_kegiatan', 
        'tanggal_kegiatan', 
        'jumlah_peserta', 
        'lokasi', 
        'jumlah_gula_darah_diatas', 
        'jumlah_kolesterol_diatas', 
        'jumlah_asam_urat_normal',
        'jumlah_tekanan_darah_diatas'
    )

    list_filter = ('tanggal_kegiatan',)
    search_fields = ('judul_kegiatan', 'ringkasan_hasil', 'lokasi', 'indikator_lain')

    def has_module_permission(self, request):
        return request.user.is_superuser

    def has_view_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser


    fieldsets = (
        ('Informasi Kegiatan & Peserta', {
            'fields': (
                'judul_kegiatan', 
                'tanggal_kegiatan', 
                'lokasi', 
                'jumlah_peserta', 
                'jumlah_lakilaki', 
                'jumlah_perempuan'
            )
        }),

        ('Distribusi Rentang Usia (Jumlah Real Orang)', {
            'fields': (
                'jumlah_usia_60_65', 
                'jumlah_usia_66_70', 
                'jumlah_usia_71_75', 
                'jumlah_usia_75_plus'
            )
        }),

        ('Hasil Skrining Metabolik (Input Jumlah Orang Peserta)', {
            'fields': (
                'jumlah_gula_darah_diatas', 'gula_darah_ket',
                'jumlah_kolesterol_diatas', 'kolesterol_ket',
                'jumlah_asam_urat_normal', 'asam_urat_ket',
                'jumlah_tekanan_darah_diatas', 'tekanan_darah_ket'
            )
        }),

        ('Indikator Lain & Catatan Pelaksanaan', {
            'fields': (
                'indikator_lain', 
                'ringkasan_hasil', 
                'detail_kegiatan', 
                'disclaimer', 
                'gambar'
            )
        }),
    )


