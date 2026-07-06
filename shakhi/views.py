from django.shortcuts import render

def home(request):
    """
    Renders the main landing page for SHAKHI.
    Context can be expanded later to inject active programs or impact metrics.
    """
    return render(request, 'shakhi/home.html')