from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('shakhi.urls')), # Forwards the root URL to the shakhi app
]