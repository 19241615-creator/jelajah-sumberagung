from django.contrib import admin
from .models import UMKM

@admin.register(UMKM)
class UMKMAdmin(admin.ModelAdmin):
    list_display = (
        'nama_umkm', 
        'pemilik', 
        'kategori', 
        'produk_unggulan',
        'lokasi_dusun', 
        'whatsapp', 
        'qris_tersedia', 
        'is_featured', 
        'created_at'
    )
    list_filter = ('kategori', 'qris_tersedia', 'is_mitra_kkn', 'is_featured')
    search_fields = ('nama_umkm', 'pemilik', 'produk_unggulan', 'deskripsi', 'lokasi_dusun', 'hasil_pendampingan')
    prepopulated_fields = {'slug': ('nama_umkm',)}

    fieldsets = (
        ('Informasi Usaha & Pemilik', {
            'fields': (
                'nama_umkm', 
                'slug', 
                'pemilik', 
                'kategori', 
                'produk_unggulan', 
                'deskripsi', 
                'lokasi_dusun'
            )
        }),
        ('Kontak Terizin & Media Sosial', {
            'fields': (
                'nomor_kontak_izin', 
                'whatsapp', 
                'instagram', 
                'marketplace', 
                'google_maps_link', 
                'qris_tersedia'
            )
        }),
        ('Foto Produk & Logo Usaha', {
            'fields': (
                'gambar_utama', 
                'logo_umkm'
            )
        }),
        ('Hasil Pendampingan KKN (Foto Sebelum & Sesudah)', {
            'fields': (
                'hasil_pendampingan', 
                'foto_sebelum',
                'teks_sebelum',
                'foto_sesudah',
                'teks_sesudah',
                'is_mitra_kkn', 
                'is_featured'
            )
        }),
    )




