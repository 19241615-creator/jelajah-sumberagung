from django.contrib import admin
from .models import ProfilDesa, PotensiDesa, ProgramPemberdayaan


@admin.register(ProfilDesa)
class ProfilDesaAdmin(admin.ModelAdmin):
    list_display = ('judul', 'lokasi_alamat', 'updated_at')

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

@admin.register(PotensiDesa)
class PotensiDesaAdmin(admin.ModelAdmin):
    list_display = ('judul', 'kategori', 'icon_name', 'created_at')
    list_filter = ('kategori',)
    search_fields = ('judul', 'ringkasan')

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


@admin.register(ProgramPemberdayaan)
class ProgramPemberdayaanAdmin(admin.ModelAdmin):
    list_display = ('nama_program', 'kategori_sektor', 'sasaran', 'luaran', 'is_executed')
    list_filter = ('kategori_sektor', 'is_executed')
    search_fields = ('nama_program', 'latar_belakang', 'permasalahan', 'tujuan', 'pelaksanaan', 'hasil', 'luaran')
    prepopulated_fields = {'slug': ('nama_program',)}

    fieldsets = (
        ('Identitas & Sektor Program', {
            'fields': (
                'nama_program', 
                'slug', 
                'kategori_sektor', 
                'icon_name', 
                'sasaran'
            )
        }),
        ('Latar Belakang, Permasalahan & Tujuan', {
            'fields': (
                'latar_belakang', 
                'permasalahan', 
                'tujuan'
            )
        }),
        ('Pelaksanaan, Hasil & Luaran Riil', {
            'fields': (
                'pelaksanaan', 
                'hasil', 
                'luaran'
            )
        }),
        ('Dokumentasi Foto & Status Pelaksanaan', {
            'fields': (
                'dokumentasi_1', 
                'dokumentasi_2', 
                'dokumentasi_3', 
                'is_executed'
            )
        }),
    )


