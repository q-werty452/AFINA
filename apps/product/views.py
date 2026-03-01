from django.shortcuts import render

def earrings(request):
    return render(request, 'pages/earrings.html')

def bracelets(request):
    return render(request, 'pages/bracelets.html')

def rings(request):
    return render(request, 'pages/rings.html')

def necklace(request):
    return render(request, 'pages/necklace.html')

def contacts(request):
    return render(request, 'pages/contacts.html')