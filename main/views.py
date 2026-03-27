from django.shortcuts import render

def home(request):
    contenxt = {
        "ism": "Elbek",
        "title": "index",
    }
    return render(request, "home.html", contenxt)

def uznews(request):
    return render(request, 'uznews.html')

def jahon(request):
    return render(request, 'jahon.html')

def sport(request):
    return render(request, 'sport.html')