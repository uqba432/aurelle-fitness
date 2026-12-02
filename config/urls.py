
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from core import views as core_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home page
    path('', core_views.home, name='home'),

    # Workouts page
    path('workouts/', include('workouts.urls')),

    # Programs page
    path('programs/', include('programs.urls')),

    # Fitness Tools
    path('tools/', include('tools.urls')),

    # User Accounts
    path('accounts/', include('accounts.urls')),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
