from django.urls import path
from . import views

app_name = 'shakhi'

urlpatterns = [
    path('', views.home, name='home'),
]