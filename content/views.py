from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def contact(request):
    return render(request, 'contact.html')
def services(request):
    return render(request, 'services.html')
def portfolio(request):
    return render(request, 'portfolio.html')
def team(request):
    return render(request, 'team.html')
def hero(request):
    return render(request, 'hero.html')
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