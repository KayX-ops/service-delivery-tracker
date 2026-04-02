"""
reports/urls.py
HCI Principle – Learnability: /report/ is the single entry point for
all reporting actions. No ambiguity.
"""

from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.report_issue_view, name='report_issue'),
    path('confirm/<int:pk>/', views.confirm_view, name='confirm'),
]
