from django.db import models
from base.models.standard_models import DefaultStandard


class Projet(DefaultStandard):
    nom = models.CharField(max_length=50)
    description = models.TextField()
    lien = models.URLField(blank=True, null=True)
    image = models.ImageField(upload_to="projet/apercu", null=True)

    class Meta:
        verbose_name = "Projet"
        verbose_name_plural = "Projets"
    
    def __str__(self):
        return self.nom