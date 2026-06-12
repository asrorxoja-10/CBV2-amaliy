from django.db import models
from django.urls import reverse

class Maqola(models.Model):
    nomi = models.CharField(max_length=200)
    muallif = models.CharField(max_length=100)
    yili = models.IntegerField(default=2026)  # Standart qiymat berildi

    def __str__(self):
        return self.nomi

    def get_absolute_url(self):
        return reverse('kitob_detail', kwargs={'pk': self.pk})