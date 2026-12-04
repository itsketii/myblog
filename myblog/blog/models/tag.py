from django.db import models
from base.models.standard_models import DefaultStandard


class Tag(DefaultStandard):
    nom = models.CharField(max_length=100)

    class Meta:
        pass

    def __str__(self):
        return self.nom