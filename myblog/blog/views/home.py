from django.shortcuts import render

# create your view here


def home(request):

    datas = {}

    return render(request, "base_index.html", datas)
