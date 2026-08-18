from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView
from django.views.static import serve

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/users/', include('users.urls')),
    path('api/store/', include('store.urls')),

    # Serve the frontend HTML/CSS/JS files from the frontend/ directory at /app/
    re_path(r'^app/(?P<path>.*)$', serve, {
        'document_root': settings.FRONTEND_ROOT,
        'show_indexes': False,
    }),

    # Redirect bare root to frontend index page
    path('', RedirectView.as_view(url='/app/index.html', permanent=False)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)