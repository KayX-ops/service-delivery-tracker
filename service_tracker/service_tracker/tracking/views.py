"""
tracking/views.py

Views for the Track Report screen (Sketch 2 in assignment).

track_report_view – GET: show search form  |  POST: look up by reference number

Maps to:
  Problem:  CityMenderSA fragmented tracking across web + WhatsApp channels
  User:     Mrs. Van Wyk – wants to see progress without switching platforms
  HCI:      Feedback (timeline), Visibility of system status (highlighted stage),
            Learnability (familiar milestone labels), Consistency (same system)
"""

from django.shortcuts import render
from reports.models import Report


# Ordered list of all possible milestones for the timeline display
# HCI Principle – Visibility of system status: every stage is always shown,
# with the current one highlighted. Users never wonder "what comes next?"
MILESTONES = ['Reported', 'Assigned', 'In Progress', 'Resolved']


def track_report_view(request):
    """
    GET  → show empty reference-number search form
    POST → search for report and display timeline + history

    Addresses: CityMenderSA weakness – users must leave the platform
    (go to WhatsApp) to find full update history. This view consolidates
    everything in one place (HCI Principle – Consistency).
    """
    report = None
    error = None
    milestone_data = []
    ref_query = ''

    if request.method == 'POST' or 'ref' in request.GET:
        # Resolve confirmation links directly, without an auto-submitting form.
        value = request.POST.get('reference_number', '') if request.method == 'POST' else request.GET['ref']
        ref_query = value.strip().upper()

        if ref_query:
            try:
                report = Report.objects.get(reference_number=ref_query)

                # Build timeline data for template rendering
                # HCI Principle – Visibility: each milestone has a state:
                #   'done'    – completed stages (filled circle)
                #   'active'  – current stage (highlighted)
                #   'pending' – future stages (empty circle)
                current_idx = report.get_status_index()
                for i, milestone in enumerate(MILESTONES):
                    if i < current_idx:
                        state = 'done'
                    elif i == current_idx:
                        state = 'active'
                    else:
                        state = 'pending'
                    milestone_data.append({
                        'label': milestone,
                        'state': state,
                        'index': i,
                    })

            except Report.DoesNotExist:
                # HCI Principle – Feedback: clear error message, not a blank page
                error = f'No report found with reference number "{ref_query}". Please check and try again.'
        else:
            error = 'Please enter a reference number to search.'

    return render(request, 'tracking/track_report.html', {
        'report': report,
        'error': error,
        'milestone_data': milestone_data,
        'milestones': MILESTONES,
        'ref_query': ref_query,
    })
