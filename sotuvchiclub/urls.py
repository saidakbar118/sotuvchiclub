"""
SotuvchiClub - Main URL Configuration
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from products import views as product_views

urlpatterns = [
    # Admin panel
    path('admin/', admin.site.urls),

    # Home page
    path('', product_views.home, name='home'),

    # Product URLs
    path('products/', include('products.urls')),

    # Cart URLs
    path('cart/', include('cart.urls')),

    # Order URLs
    path('orders/', include('orders.urls')),

    # User authentication URLs
    path('users/', include('users.urls')),

    # Django built-in password reset (we override in users.urls but keep as fallback)
    path('accounts/', include('django.contrib.auth.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
