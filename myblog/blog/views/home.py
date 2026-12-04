from django.shortcuts import render

#create your view here


def home(request):

    datas = {
        
    }

    return render(request, 'index.html', datas)