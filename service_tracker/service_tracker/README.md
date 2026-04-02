# CityMender SA — Django Prototype
**HCI Assignment · NHCI63110 · Kopano Matthews / 202402065**

A responsive Django web app for community service-delivery issue reporting and tracking.
Directly reflects the interface sketches, personas, design principles, and UX improvements
identified in the assignment.

---

## Quick Start

```bash
# 1. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Navigate into the project folder
cd service_tracker

# 4. Create the database
python manage.py makemigrations
python manage.py migrate

# 5. Create a superuser (to manage reports via /admin/)
python manage.py createsuperuser

# 6. Run the development server
python manage.py runserver
```

## URLs

| URL | Purpose |
|-----|---------|
| `http://127.0.0.1:8000/report/` | Quick Report screen (Thabo's task) |
| `http://127.0.0.1:8000/track/`  | Track Report screen (Mrs. Van Wyk's task) |
| `http://127.0.0.1:8000/admin/`  | Admin panel — update report statuses |

## How to simulate a full flow

1. Go to `/report/` → fill in the form → click **Submit Report**
2. Note the reference number on the confirmation page → click **View Progress**
3. The tracking page will auto-search and show the timeline (`Reported` stage active)
4. Go to `/admin/` → open the report → change Status to `In Progress` → save
5. Return to `/track/` → enter the reference number → see the updated timeline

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
