from django.db import models

# Create your models here.
class Artikel(models.Model):
    judul = models.CharField(max_length=200)
    isi = models.TextField()
    kategori = models.CharField(max_length=100)
    foto = models.ImageField(upload_to='artikel_foto/')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Artikel"

    def __str__(self):
        return self.judul