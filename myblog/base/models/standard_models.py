from django.db import models

#create your models here

class DefaultStandard(models.Model):
    class Meta :
        abstract = True

    #standard
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_updated_at = models.DateTimeField(auto_now=True)


#simple is better than complex, medium + django, 