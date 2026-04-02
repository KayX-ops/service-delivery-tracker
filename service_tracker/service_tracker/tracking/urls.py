"""
tracking/urls.py
HCI Principle – Learnability: /track/ is the single, memorable
entry point for all tracking actions.
"""

from django.urls import path
from . import views

app_name = 'tracking'

urlpatterns = [
    path('', views.track_report_view, name='track_report'),
]
