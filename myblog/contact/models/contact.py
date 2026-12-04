from django.db import models
from base.models.standard_models import DefaultStandard

OBJETS = [('renseignement', 'Renseignement'), ('reclamation', 'Reclamation')]

class Contact(DefaultStandard):

    name = models.CharField(choices=OBJETS, max_length=30, verbose_name='Objet')

    nom = models.CharField(max_length=50)
    prenoms = models.CharField(max_length=100)
    message = models.TextField()
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=15)
    adresse = models.TextField(null=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Contact"
        verbose_name_plural = "Contacts"

    def __str__(self):
        return f"{self.nom} {self.prenoms} - {self.name}"