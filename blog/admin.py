from django.contrib import admin

from blog.models import Artikel

# Register your models here.
@admin.register(Artikel)
class ArtikelAdmin(admin.ModelAdmin):
    list_display = ('judul', 'kategori', 'created_at')
    search_fields = ('judul', 'kategori')
    list_filter = ('kategori', 'created_at')