from django.shortcuts import render
from blog.models.article import Article

# create your view here


def home(request):

    articles = Article.objects.filter(active=True)

    datas = {
        'title': 'IIT L2',
        'articles': articles,
    }

    return render(request, "base_index.html", datas)