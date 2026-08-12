from django.shortcuts import render
from .models import MateriEdukasi

def edukasi_list(request):
    jenis = request.GET.get('jenis')
    q = request.GET.get('q', '').strip()
    materi_list = MateriEdukasi.objects.all()

    if jenis:
        materi_list = materi_list.filter(jenis_file=jenis)
    if q:
        from django.db.models import Q
        materi_list = materi_list.filter(Q(judul__icontains=q) | Q(deskripsi__icontains=q) | Q(penulis_sumber__icontains=q))

    context = {
        'materi_list': materi_list,
        'selected_jenis': jenis,
        'search_query': q,
    }
    return render(request, 'edukasi/index.html', context)


