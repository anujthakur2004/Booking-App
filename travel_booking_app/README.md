# Travel Booking Application (Django)

A simple travel booking web app where users can browse travel options (flight/train/bus), book seats, and manage bookings.

## Features
- User registration/login/logout (Django auth)
- Profile management (phone, city)
- Browse & filter travel options by type, source, destination, date
- Book seats with validation against available seats
- View & cancel bookings (seats are released on cancel)
- Bootstrap-based responsive UI
- SQLite by default; switch to **MySQL** easily (see below)
- Basic unit tests for booking flow

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Add some `TravelOption` entries via `/admin/` and try booking!

## Switch to MySQL (Bonus)
1. Install MySQL server & client libraries.
2. In `travel_app/settings.py`, comment out SQLite block and uncomment the MySQL block. Fill credentials.
3. Run:
```bash
pip install -r requirements.txt
python manage.py migrate
```

## Deployment (PythonAnywhere quick guide)
- Create a new web app (Manual config), set virtualenv and WSGI to point to `{project_name}.wsgi`.
- Set working directory to project root.
- Add environment variable `DJANGO_SETTINGS_MODULE={project_name}.settings`.
- Collect static (optional for production): `python manage.py collectstatic` and configure static mapping.

## Project Structure
```
travel_booking_app/
├── manage.py
├── requirements.txt
├── README.md
├── travel_app/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── bookings/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── signals.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── templates/
│   ├── base.html
│   ├── register.html
│   ├── profile.html
│   ├── profile_edit.html
│   ├── travel_list.html
│   ├── travel_detail.html
│   ├── booking_form.html
│   └── booking_list.html
├── templates/registration/
│   ├── login.html
│   ├── logged_out.html
│   └── password_change_form.html
└── static/
    └── css/
        └── styles.css
```
