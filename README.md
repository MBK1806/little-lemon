# Little Lemon

A Django website for Little Lemon, a family-owned Italian restaurant in Lebanon. Visitors can read about the restaurant, browse the menu, view individual menu items, and book a table.

## Features

- Home, About, Menu, and Booking pages
- Menu item detail pages with photos
- Table reservation form with date/time picker
- Admin panel for managing menu items and bookings

## Tech stack

- Python 3
- Django
- SQLite
- Pillow (for menu item images)

## Project structure

```
littlelemon/        Project settings and root URLs
restaurant/         The main app (models, views, forms, templates, static files)
manage.py           Django command-line utility
requirements.txt    Python dependencies
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
cd YOUR-REPO-NAME
```

### 2. Create and activate a virtual environment

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up the database

```bash
python manage.py makemigrations restaurant
python manage.py migrate
```

### 5. Create an admin user

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Adding menu items

1. Go to http://127.0.0.1:8000/admin/ and log in with the superuser you created.
2. Click **Menus** > **Add**.
3. Enter the name, price, description, and (optionally) upload an image.
4. Save. The item now appears on the Menu page.

Reservations made through the website appear under **Bookings** in the admin.

## Pages

| URL | Page |
|---|---|
| `/` | Home |
| `/about/` | About us |
| `/menu/` | Full menu |
| `/menu_item/<id>/` | Single menu item |
| `/book/` | Reserve a table |
| `/admin/` | Admin panel |

## Running tests

```bash
python manage.py test
```

## Environment variables (optional)

For production, set these instead of using the development defaults:

```bash
export DJANGO_SECRET_KEY="your-long-random-secret-key"
export DJANGO_DEBUG=0
```

Also set `ALLOWED_HOSTS` in `littlelemon/settings.py` before deploying.

## Notes

- The database (`db.sqlite3`), virtual environment, and uploaded media files are not stored in the repository. Each person who clones the project creates their own database with the steps above.
- Static images used by the templates live in `restaurant/static/img/`.
