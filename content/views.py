from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')
def error(request):
    return render(request, 'error.html')
def portfolio_details(request):
    return render(request, 'portfolio_details.html')
def privacy(request):
    return render(request, 'privacy.html')
def terms(request):
    return render(request, 'terms.html')
def starter_page(request):
    return render(request, 'starter_page.html')
def service_details(request):
    return render(request, 'service_details.html')