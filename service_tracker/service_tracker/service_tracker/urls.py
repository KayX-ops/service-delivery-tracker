"""
service_tracker/urls.py
HCI Principle – Efficiency & Learnability: clean, memorable URLs give
users direct access to the two main tasks without extra navigation steps.
/report/ → Report Issue   (Thabo's primary task)
/track/  → Track Report   (Mrs. Van Wyk's primary task)
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

def home_redirect(request):
    return redirect('/report/')

urlpatterns = [
    path('', home_redirect),
    path('admin/', admin.site.urls),
    # HCI: two clearly separated task areas
    path('report/', include('reports.urls')),
    path('track/', include('tracking.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
