# CityMender SA · Interface design

Human–Computer Interaction · Michael Kopano Matthews

[Installation and walkthrough](../../README.md)

The prototype separates quick reporting from progress tracking. A reference number connects the two screens.

## Project Structure

```
service_tracker/          ← Django project package
reports/                  ← App: issue submission
  models.py               ← Report + StatusUpdate models
  views.py                ← report_issue_view, confirm_view
  forms.py                ← ReportForm (minimal fields)
  admin.py                ← Admin with auto status-logging
  templates/reports/
    report_issue.html     ← Sketch 1: Quick Report screen
    confirm.html          ← Confirmation + reference number
tracking/                 ← App: progress tracking
  views.py                ← track_report_view
  templates/tracking/
    track_report.html     ← Sketch 2: Track Report screen
templates/
  base.html               ← Shared header/nav/footer
static/css/
  style.css               ← All styles (mobile-responsive)
  script.js               ← Category buttons + Use My Location
```

## HCI Principles Map

| Principle | Where implemented |
|-----------|------------------|
| **Visibility** | Large submit button; ref number prominent; nav always visible |
| **Feedback** | Confirmation page; StatusUpdate history log; colour-coded status |
| **Efficiency** | Minimal form fields; one-tap location; "View Progress" link |
| **Learnability** | Category buttons; milestone labels; familiar search pattern |
| **Consistency** | Shared base template; same spacing/palette on all pages |

## Problems from CityMenderSA → Solutions

| Problem identified | Solution in this prototype |
|--------------------|---------------------------|
| Dense one-page layout | Separate `/report/` and `/track/` pages |
| No post-submission feedback | Confirm page with ref number + status |
| Fragmented tracking (WhatsApp + web) | All history in one `/track/` page |
| Photo upload too prominent | Collapsed `<details>` element |
| Fixed issue categories | Added "Other" category |
