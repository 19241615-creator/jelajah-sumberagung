from django.shortcuts import render
from django.http import HttpResponse
from .models import ProfilDesa, PotensiDesa
from umkm.models import UMKM
from artikel.models import Artikel
from galeri.models import Galeri
from edukasi.models import MateriEdukasi
from insight.models import InsightKesehatan

def home(request):
    profil = ProfilDesa.objects.first()
    potensi_list = PotensiDesa.objects.all()[:4]
    umkm_list = UMKM.objects.filter(is_featured=True)[:3]
    if not umkm_list.exists():
        umkm_list = UMKM.objects.all()[:3]
    artikel_list = Artikel.objects.filter(is_published=True)[:4]
    galeri_list = Galeri.objects.all()[:5]
    edukasi_list = MateriEdukasi.objects.all()[:4]
    insight = InsightKesehatan.objects.first()

    context = {
        'profil': profil,
        'potensi_list': potensi_list,
        'umkm_list': umkm_list,
        'artikel_list': artikel_list,
        'galeri_list': galeri_list,
        'edukasi_list': edukasi_list,
        'insight': insight,
    }
    return render(request, 'core/home.html', context)

def profil(request):
    profil = ProfilDesa.objects.first()
    return render(request, 'core/profil.html', {'profil': profil})

def potensi(request):
    potensi_list = PotensiDesa.objects.all()
    return render(request, 'core/potensi.html', {'potensi_list': potensi_list})

def tentang(request):
    return render(request, 'core/tentang.html')

def pemberdayaan(request):
    from .models import ProgramPemberdayaan
    programs = ProgramPemberdayaan.objects.filter(is_executed=True)
    
    sector_groups = [
        ('umkm', 'Program UMKM & Digitalisasi', programs.filter(kategori_sektor='umkm')),
        ('kesehatan', 'Program Kesehatan Masyarakat', programs.filter(kategori_sektor='kesehatan')),
        ('lingkungan', 'Program Lingkungan Hijau', programs.filter(kategori_sektor='lingkungan')),
        ('edukasi', 'Program Edukasi Kreatif', programs.filter(kategori_sektor='edukasi')),
    ]
    
    context = {
        'sector_groups': sector_groups,
    }
    return render(request, 'core/pemberdayaan.html', context)




def search_global(request):
    q = request.GET.get('q', '').strip()
    results_artikel = []
    results_umkm = []
    results_potensi = []
    results_edukasi = []

    if q:
        from django.db.models import Q
        results_artikel = Artikel.objects.filter(is_published=True).filter(
            Q(judul__icontains=q) | Q(ringkasan__icontains=q) | Q(konten__icontains=q)
        )
        results_umkm = UMKM.objects.filter(
            Q(nama_umkm__icontains=q) | Q(pemilik__icontains=q) | Q(produk_unggulan__icontains=q) | Q(deskripsi__icontains=q) | Q(lokasi_dusun__icontains=q)
        )
        results_potensi = PotensiDesa.objects.filter(
            Q(judul__icontains=q) | Q(ringkasan__icontains=q) | Q(deskripsi_lengkap__icontains=q)
        )
        results_edukasi = MateriEdukasi.objects.filter(
            Q(judul__icontains=q) | Q(deskripsi__icontains=q) | Q(penulis_sumber__icontains=q)
        )

    total_count = len(results_artikel) + len(results_umkm) + len(results_potensi) + len(results_edukasi)

    # Check if request asks for JSON output
    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.GET.get('format') == 'json':
        from django.http import JsonResponse
        data = {
            'results': {
                'artikel': [{'judul': a.judul, 'url': a.get_absolute_url(), 'kategori': a.get_kategori_display()} for a in results_artikel[:4]],
                'umkm': [{'nama_umkm': u.nama_umkm, 'url': u.get_absolute_url(), 'pemilik': u.pemilik, 'kategori': u.get_kategori_display()} for u in results_umkm[:4]],
                'potensi': [{'judul': p.judul, 'url': '/potensi/', 'icon': p.icon_name} for p in results_potensi[:4]],
                'edukasi': [{'judul': e.judul, 'url': '/edukasi/?q=' + e.judul, 'jenis': e.get_jenis_file_display()} for e in results_edukasi[:4]],
            },
            'total_count': total_count
        }
        return JsonResponse(data)

    context = {
        'q': q,
        'results_artikel': results_artikel,
        'results_umkm': results_umkm,
        'results_potensi': results_potensi,
        'results_edukasi': results_edukasi,
        'total_count': total_count,
    }
    return render(request, 'core/search.html', context)


def robots_txt(request):

    content = "User-agent: *\nAllow: /\nDisallow: /admin/\nSitemap: " + request.build_absolute_uri('/sitemap.xml')
    return HttpResponse(content, content_type="text/plain")

def sitemap_xml(request):
    urls = [
        request.build_absolute_uri('/'),
        request.build_absolute_uri('/profil/'),
        request.build_absolute_uri('/potensi/'),
        request.build_absolute_uri('/umkm/'),
        request.build_absolute_uri('/artikel/'),
        request.build_absolute_uri('/galeri/'),
        request.build_absolute_uri('/pemberdayaan/'),
        request.build_absolute_uri('/edukasi/'),
        request.build_absolute_uri('/insight/'),
        request.build_absolute_uri('/tentang/'),
    ]

    for art in Artikel.objects.filter(is_published=True):
        urls.append(request.build_absolute_uri(art.get_absolute_url()))

    for u in UMKM.objects.all():
        urls.append(request.build_absolute_uri(u.get_absolute_url()))

    xml_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc in urls:
        xml_lines.append(f'  <url><loc>{loc}</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>')
    xml_lines.append('</urlset>')

    return HttpResponse('\n'.join(xml_lines), content_type="application/xml")


