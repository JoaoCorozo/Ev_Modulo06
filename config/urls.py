from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/', include('gestion.urls')),  # Para el registro
    path('', include('gestion.urls')), # Temp for root access if needed, or implement home view later
]
