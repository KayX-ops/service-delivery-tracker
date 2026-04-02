"""
reports/views.py

Views for the Quick Report Flow (Sketch 1 in assignment).

report_issue_view  – GET: show empty form  |  POST: save & redirect to confirm
confirm_view       – show reference number + "View Progress" button

Maps to:
  Problem:  CityMenderSA dense one-page layout, no clear post-submission feedback
  User:     Thabo – report quickly with minimal steps
  HCI:      Efficiency (short form), Feedback (confirmation), Visibility (ref number)
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Report, StatusUpdate
from .forms import ReportForm


def report_issue_view(request):
    """
    GET  → render the Quick Report form (Sketch 1)
    POST → validate, save, auto-log first StatusUpdate, redirect to confirm page

    HCI Principle – Efficiency: POST redirects immediately; no page reload loop.
    HCI Principle – Feedback: a StatusUpdate ('Reported') is created automatically
    so the tracking history begins the moment the user submits.
    """
    if request.method == 'POST':
        form = ReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save()

            # --- Automatic Feedback: create first history entry immediately ---
            # Maps to: CityMenderSA weakness – progress depends on external follow-up
            # HCI Principle – Feedback: the system immediately confirms receipt
            StatusUpdate.objects.create(
                report=report,
                old_status='',
                new_status='Reported',
                note='Report received. A reference number has been assigned.'
            )

            # Store reference number in session so confirm page can display it
            request.session['last_ref'] = report.reference_number

            return redirect('reports:confirm', pk=report.pk)
        # If invalid, fall through and re-render with errors visible
    else:
        form = ReportForm()

    return render(request, 'reports/report_issue.html', {
        'form': form,
        # Pass category choices for button-style rendering in template
        'categories': Report.CATEGORY_CHOICES,
    })


def confirm_view(request, pk):
    """
    Confirmation screen shown immediately after successful submission.

    Maps to: assignment requirement – "Show confirmation page with reference number,
    current status = Reported, and a View Progress button."
    HCI Principle – Feedback: visible, immediate, unambiguous confirmation.
    HCI Principle – Visibility: reference number is large and prominent.
    User need (Thabo): knows the report was accepted without further searching.
    """
    report = get_object_or_404(Report, pk=pk)
    return render(request, 'reports/confirm.html', {
        'report': report,
    })
