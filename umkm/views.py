from django.shortcuts import render, get_object_or_404
from .models import UMKM

def umkm_list(request):
    kategori = request.GET.get('kategori')
    dusun = request.GET.get('dusun')
    query = request.GET.get('q', '').strip()
    
    umkms = UMKM.objects.all()

    if kategori:
        umkms = umkms.filter(kategori=kategori)
    if dusun:
        umkms = umkms.filter(lokasi_dusun__icontains=dusun)
    if query:
        from django.db.models import Q
        umkms = umkms.filter(
            Q(nama_umkm__icontains=query) |
            Q(pemilik__icontains=query) |
            Q(produk_unggulan__icontains=query) |
            Q(deskripsi__icontains=query) |
            Q(lokasi_dusun__icontains=query)
        )

    # Get distinct list of dusun for dropdown filter
    dusun_list = UMKM.objects.values_list('lokasi_dusun', flat=True).distinct()
    dusun_list = [d for d in dusun_list if d]

    context = {
        'umkms': umkms,
        'selected_kategori': kategori,
        'selected_dusun': dusun,
        'query': query,
        'dusun_list': dusun_list,
    }
    return render(request, 'umkm/index.html', context)


def umkm_detail(request, slug):
    umkm = get_object_or_404(UMKM, slug=slug)
    related_umkms = UMKM.objects.exclude(id=umkm.id)[:3]
    return render(request, 'umkm/detail.html', {'umkm': umkm, 'related_umkms': related_umkms})

