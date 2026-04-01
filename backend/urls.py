from django.contrib import admin
from django.urls import path
from inventory.views import home, vehicle_detail

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('vehicle/<int:id>/', vehicle_detail),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)