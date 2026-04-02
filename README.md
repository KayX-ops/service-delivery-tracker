# service-delivery-tracker
# Service Delivery Tracking System (Django)

This project is a prototype developed for the Human-Computer Interaction module.

## Features
- Quick issue reporting
- Reference number generation
- Report tracking system
- Status updates (Reported → Assigned → In Progress → Resolved)

## Tech Stack
- Python
- Django
- HTML/CSS

## How to Run

1. Install dependencies:
   pip install django

2. Run migrations:
   python manage.py migrate

3. Start server:
   python manage.py runserver

4. Open in browser:
   http://127.0.0.1:8000/

## Project Structure
- reports app → handles issue submission
- tracking app → handles report tracking
