# Service Delivery Tracker · CityMender SA

A Django prototype for a Human–Computer Interaction assignment at Sol Plaatje University. Residents can report a fault, save a reference number and check progress without creating an account.

## Run locally

Start in the repository root with Python 3.11 and a virtual environment. The requirements file includes Django and Pillow.

```sh
cd service_tracker/service_tracker
python -m venv .venv
```

Activate the environment with `.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` in Bash. Then run these commands in the same directory.

```sh
python -m pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Try the reporting flow

1. Submit a fictional issue at [Report](http://127.0.0.1:8000/report/) and copy the reference number.
2. Sign in to [Django admin](http://127.0.0.1:8000/admin/) with the superuser account and update the report status.
3. Enter the reference at [Track](http://127.0.0.1:8000/track/) to see the current milestone.

[Design notes](service_tracker/service_tracker/README.md) · [Report model](service_tracker/service_tracker/reports/models.py) · [Tracking view](service_tracker/service_tracker/tracking/views.py)
