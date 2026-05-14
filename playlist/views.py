from django.shortcuts import render

def favourite(request):
    return render(request,'favourites.html')

def Liked_Songs(request):
    return render(request,'liked.html')