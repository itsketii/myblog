from django.db import models
from base.models.standard_models import DefaultStandard


class Adresse(DefaultStandard):

    name = models.CharField(max_length=100, verbose_name='Indication')

    pays = models.CharField(max_length=100)
    commune = models.CharField(max_length=30)
    ville = models.CharField(max_length=100)
    quartier = models.CharField(max_length=100)
    rue = models.CharField(max_length=100)
    longitude = models.FloatField()
    latitude = models.FloatField()
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Adresse"
        verbose_name_plural = "Adresses"

    def __str__(self):
        return f"{self.name}"