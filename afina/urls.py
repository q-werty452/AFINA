
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from apps.main.views import index
from apps.product.views import earrings, bracelets, rings, necklace, contacts

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('earrings/', earrings, name='earrings'),
    path('bracelets/', bracelets, name='bracelets'),
    path('rings/', rings, name='rings'),
    path('necklace/', necklace, name='necklace'),
    path('contacts/', contacts, name='contacts'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


