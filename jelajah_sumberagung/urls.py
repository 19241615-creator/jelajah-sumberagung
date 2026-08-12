"""
URL configuration for jelajah_sumberagung project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core import views as core_views
from umkm import views as umkm_views
from artikel import views as artikel_views
from galeri import views as galeri_views
from edukasi import views as edukasi_views
from insight import views as insight_views
from kegiatan import views as kegiatan_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Core routes
    path('', core_views.home, name='home'),
    path('profil/', core_views.profil, name='profil'),
    path('potensi/', core_views.potensi, name='potensi'),
    path('pemberdayaan/', core_views.pemberdayaan, name='pemberdayaan'),
    path('tentang/', core_views.tentang, name='tentang'),
    path('search/', core_views.search_global, name='search_global'),


    path('robots.txt', core_views.robots_txt, name='robots_txt'),
    path('sitemap.xml', core_views.sitemap_xml, name='sitemap_xml'),

    # Apps routes
    path('umkm/', umkm_views.umkm_list, name='umkm_list'),
    path('umkm/<slug:slug>/', umkm_views.umkm_detail, name='umkm_detail'),

    path('artikel/', artikel_views.artikel_list, name='artikel_list'),
    path('artikel/<slug:slug>/', artikel_views.artikel_detail, name='artikel_detail'),

    path('galeri/', galeri_views.galeri_list, name='galeri_list'),
    path('edukasi/', edukasi_views.edukasi_list, name='edukasi_list'),
    path('insight/', insight_views.insight_list, name='insight_list'),
    path('kegiatan/', kegiatan_views.kegiatan_list, name='kegiatan_list'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

