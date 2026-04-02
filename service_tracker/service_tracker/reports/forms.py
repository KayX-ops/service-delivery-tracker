"""
reports/forms.py

ReportForm – maps to Sketch 1 (Quick Report Screen).
HCI Principle – Efficiency: only the fields users actually need appear.
HCI Principle – Learnability: clear labels, familiar controls, no jargon.

Addresses CityMenderSA weakness: dense one-page layout with too many
competing elements. This form uses only 4 fields (category, location,
description, image) — minimal by design.
"""

from django import forms
from .models import Report


class ReportForm(forms.ModelForm):
    # Location field with simulated "Use My Location" UX
    # HCI Principle – Efficiency (Thabo): one tap to fill location
    location_text = forms.CharField(
        required=False,
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'e.g. Corner of Main Rd & Oak Ave, Kimberley',
            'id': 'id_location_text',
        }),
        label='Location',
        help_text='Tap "Use My Location" to fill automatically, or type an address.'
    )

    class Meta:
        model = Report
        fields = ['category', 'location_text', 'description', 'image']
        widgets = {
            # Category uses radio-style buttons rendered in the template
            'category': forms.Select(attrs={
                'class': 'form-select',
                'id': 'id_category',
            }),
            # Short description only – no lengthy free-text overload
            'description': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 3,
                'placeholder': 'Briefly describe the problem (e.g. "Large pothole blocking lane 2").',
                'maxlength': 500,
            }),
            # Image stays visually secondary (per AI-feedback revision)
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-file',
                'accept': 'image/*',
            }),
        }
        labels = {
            'category': 'Issue Type',
            'description': 'Description',
            'image': 'Photo (optional)',
        }
