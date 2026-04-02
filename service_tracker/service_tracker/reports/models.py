"""
reports/models.py

Report model — maps directly to:
  Problem identified:  CityMenderSA combines reporting + tracking on one page
  User need (Thabo):   Submit a fault quickly with minimal fields
  User need (Mrs. VW): Track progress through visible milestones
  HCI Principle:       Visibility (status field), Feedback (history log),
                       Efficiency (minimal required fields)
"""

import uuid
from django.db import models
from django.utils import timezone


def generate_reference():
    """
    Generate a short, human-readable reference number.
    HCI Principle – Feedback: users receive a clear reference number
    immediately after submission (replaces vague confirmation messages).
    Maps to: CityMenderSA strength – reference numbers (retained & improved).
    """
    return 'CM-' + uuid.uuid4().hex[:6].upper()


class Report(models.Model):
    """
    Core model for a community fault report.
    Fields kept minimal by design – directly addresses CityMenderSA's
    problem of dense, multi-field forms that increase user effort.
    """

    # --- Status choices (parcel-tracking metaphor from conceptual model) ---
    # HCI Principle – Visibility of system status
    STATUS_CHOICES = [
        ('Reported',    'Reported'),
        ('Assigned',    'Assigned'),
        ('In Progress', 'In Progress'),
        ('Resolved',    'Resolved'),
    ]

    # --- Issue categories (button-selectable on Report screen) ---
    # Covers common South African service-delivery faults + "Other"
    # Addresses CityMenderSA weakness: fixed categories may not fit all cases
    CATEGORY_CHOICES = [
        ('Pothole',        'Pothole'),
        ('Water Leak',     'Water Leak'),
        ('Streetlight',    'Streetlight Fault'),
        ('Waste',          'Waste / Refuse'),
        ('Sewage',         'Sewage / Drain'),
        ('Road Damage',    'Road Damage'),
        ('Other',          'Other'),
    ]

    # --- Core fields ---
    reference_number = models.CharField(
        max_length=20,
        unique=True,
        default=generate_reference,
        editable=False,
        help_text="Auto-generated reference for tracking (e.g. CM-A3F9B2)"
    )
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        help_text="Type of service-delivery issue (button selection on Report screen)"
    )
    description = models.TextField(
        max_length=500,
        help_text="Short description – kept brief to reduce reporting effort (Thabo)"
    )
    location_text = models.CharField(
        max_length=200,
        blank=True,
        help_text="Simulated 'Use My Location' capture or manually typed address"
    )
    image = models.ImageField(
        upload_to='reports/%Y/%m/',
        blank=True,
        null=True,
        help_text="Optional photo upload – visually secondary per AI-feedback revision"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Reported',
        help_text="Current milestone in the parcel-tracking model"
    )
    created_at = models.DateTimeField(
        default=timezone.now,
        help_text="Timestamp of original submission"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Last time any field was modified"
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Report'
        verbose_name_plural = 'Reports'

    def __str__(self):
        return f"{self.reference_number} – {self.category} ({self.status})"

    def get_status_index(self):
        """
        Return 0-based index of current status in the milestone timeline.
        Used by the Track template to highlight the active stage.
        HCI Principle – Visibility of system status (Mrs. Van Wyk need).
        """
        statuses = ['Reported', 'Assigned', 'In Progress', 'Resolved']
        try:
            return statuses.index(self.status)
        except ValueError:
            return 0


class StatusUpdate(models.Model):
    """
    History log of status changes for a report.
    Maps to: CityMenderSA weakness – progress depends on external follow-up.
    HCI Principle – Feedback: every change is recorded and shown to the user.
    User need (Mrs. Van Wyk): "She wants clear progress updates after reporting."
    """
    report = models.ForeignKey(
        Report,
        on_delete=models.CASCADE,
        related_name='updates'
    )
    old_status = models.CharField(max_length=20, blank=True)
    new_status = models.CharField(max_length=20)
    note = models.CharField(
        max_length=300,
        blank=True,
        help_text="Optional note from administrator explaining the change"
    )
    timestamp = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.report.reference_number}: {self.old_status} → {self.new_status}"
