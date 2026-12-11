from django.shortcuts import render
from blog.models.article import Article

# create your view here


def home(request):

    # tous les articles actifs, du plus récent au plus ancien
    articles = list(Article.objects.filter(active=True).order_by('-date_publication'))

    une = articles[0] if articles else None      # le plus récent = l'article à la une
    autres = articles[1:]                        # tous les autres

    # le layout dépend du nombre d'articles à afficher sous la une
    layouts = {0: 'vide', 1: 'un', 2: 'deux', 3: 'trois'}
    layout = layouts.get(len(autres), 'grille')  # 4 et plus : grille

    datas = {
        'title': 'IIT L2',
        'une': une,
        'autres': autres,
        'layout': layout,
    }

    return render(request, "blog/index.html", datas)