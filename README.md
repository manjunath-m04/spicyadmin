# Spicy Backend - Restaurant Admin API

A Django-based backend application for managing restaurant menus and admin operations with MongoDB integration.

## Project Structure

```
spicybackend/          # Main Django project settings
spicyadmin/            # Admin app with models and APIs
  ├── models.py        # Database models
  ├── serializers.py   # DRF serializers
  ├── views.py         # API views
  ├── urls.py          # URL routing
  └── management/      # Custom management commands
templates/             # HTML templates
static/                # Static assets (CSS, JS, images)
media/                 # User uploads (menu images)
requirements.txt       # Python dependencies
manage.py              # Django CLI
```

## Setup & Installation

1. **Activate virtual environment:**
   ```bash
   .venv\Scripts\Activate.ps1
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

4. **Seed MongoDB data (optional):**
   ```bash
   python manage.py seed_mongo
   ```

5. **Start development server:**
   ```bash
   python manage.py runserver
   ```

## Key Commands

- **Create admin user:** `python create_admin.py`
- **Run tests:** `python tests.py`
- **Test API:** `python test_api.py`
- **Delete items:** `python delete_items.py`

## Technology Stack

- **Backend:** Django REST Framework
- **Database:** SQLite (development) / MongoDB (production)
- **Python:** 3.x

## API Endpoints

Access the API through the configured URLs in `spicyadmin/urls.py` and `spicybackend/urls.py`.

## Notes

- Database file: `db.sqlite3`
- Menu images stored in: `media/menu_images/`
- Configuration in: `spicybackend/settings.py`
