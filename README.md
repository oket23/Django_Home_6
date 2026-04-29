# Django Forms, Validation & Search

A Django project demonstrating the implementation of custom forms, data validation, database queries, and pagination. This application fulfills multiple functional requirements through separate, focused tools.

## Problem Statement
The goal of this project is to implement four specific tasks using Django Forms and Views:
1. **App Review Form:** A form to collect app feedback (Nickname, Email, Star Rating, Description) with custom validation (e.g., minimum nickname length) and formatted output.
2. **Book Review Form:** A form for book reviews (Nickname, Rating 0-100, Review Text, Spoiler Checkbox) with strict integer boundary validation.
3. **Person Search Engine:** A database search tool allowing users to find people by their Full Name and City using GET parameters and partial text matching (`icontains`).
4. **Data Pagination:** Enhancing the search engine with pagination to display a maximum of 10 records per page, including dynamic navigation links that preserve active search queries.

## Technology Stack
- **Backend:** Python 3.14+, Django 6.0+
- **Frontend:** HTML5, CSS3 (Custom styling within templates)
- **Database:** SQLite3 (`Person` model for search logic)
- **Logic:** Function-Based Views (FBV), Django `forms.Form`, Django `Paginator`

## Architecture Overview
The application is built within a dedicated `home13` app, showcasing modular design:
1. **Form Validation (`forms.py`)**: Centralized logic for form definition, including built-in validators (`min_value`, `max_value`) and custom cleaning methods (`clean_nickname`).
2. **Database Searching (`models.py` & `views.py`)**: Utilizing Django ORM's filtering capabilities to construct dynamic queries based on user input.
3. **Pagination Engine**: Implementation of `django.core.paginator` combined with template logic to manage URL parameters (`?full_name=...&page=...`) for seamless and stateful navigation.

## Project Structure
```text
.
├── home13/               # Core application
│   ├── forms.py          # AppReviewForm, BookReviewForm, PersonSearchForm
│   ├── models.py         # Person model for the search directory
│   ├── admin.py          # Admin interface registration for Person
│   ├── urls.py           # App-level routing
│   ├── views.py          # FBVs for handling form logic and pagination
│   ├── templates/        # App specific templates
│   │   └── tools/        
│   │       ├── app_review.html
│   │       ├── book_review.html
│   │       └── person_search.html
│   └── migrations/       # Database schema history
├── config/               # System-wide configuration
│   ├── settings.py       # App registration
│   └── urls.py           # Root routing mapping to home13.urls
├── db.sqlite3            # SQLite database
└── manage.py             # Django management script
```

## How to Run Locally

1. Clone the repository or navigate to the project folder.
2. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   # For Windows:
   .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install django
   ```
4. Apply migrations to set up the `Person` database table:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
5. Create a superuser to populate the database with test data (for the search task):
   ```bash
   python manage.py createsuperuser
   ```
6. Start the server:
   ```bash
   python manage.py runserver
   ```
7. Open your browser to test the features:
   - **App Review:** `http://127.0.0.1:8000/app-review/`
   - **Book Review:** `http://127.0.0.1:8000/book-review/`
   - **Person Search:** `http://127.0.0.1:8000/person-search/`
   - **Admin Panel (to add people for searching):** `http://127.0.0.1:8000/admin/`