from django.contrib import admin
from django.urls import path, include  # include para sa app URLs

urlpatterns = [
    path('admin/', admin.site.urls),        # Django admin panel
    path('', include('accadease_app.urls')),  # i-link ang app URLs
]
