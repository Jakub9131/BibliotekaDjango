from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('api.urls')),
    
    # To pozwoli otworzyć test wpisując http://127.0.0.1:8000/test/
    path('test/', RedirectView.as_view(url='/static/index.html')),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)