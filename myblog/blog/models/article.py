from django.db import models
from base.models.standard_models import DefaultStandard



class Article(DefaultStandard):
    categorie_id = models.ForeignKey('blog.Categorie', on_delete=models.CASCADE, related_name="articles")
    tags_ids = models.ManyToManyField('blog.Tag', related_name="tag_artcles", verbose_name="Article de la catégorie") 

    titre = models.CharField(max_length=50, verbose_name='Titre')
    contenu = models.TextField(verbose_name='Contenu')
    image = models.ImageField(upload_to="articles/cover", null=True)
    date_publication = models.DateTimeField()



    class Meta:
        verbose_name = "Article"
        verbose_name_plural = "Articles"

    def __str__(self):
        return self.titre