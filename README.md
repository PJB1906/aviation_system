# Aviation management system

A Django app over a MySQL aviation database: flights, passengers, bookings,
airlines, airports, aircraft, routes, crew and maintenance.

## Setup

The airline tables are **not** created by this project (the models are
`managed = False`) and the schema is not in this repository. You need an
existing MySQL database whose tables match `aviation/models.py`.

```bash
pip install -r requirements.txt

export DJANGO_DEBUG=true          # local work only
export DB_NAME=AVIATION DB_USER=your_user DB_PASSWORD=your_password

python manage.py migrate          # Django's own tables
python manage.py createsuperuser
python manage.py runserver
```

For a deployment, leave `DJANGO_DEBUG` unset and set `DJANGO_SECRET_KEY` and
`DJANGO_ALLOWED_HOSTS` (comma-separated).

## Access

Anyone can sign up and browse flights, airlines, airports and routes. Adding,
editing and deleting, and the passenger, booking and crew pages, need a staff
account (set it in `/admin/`).
