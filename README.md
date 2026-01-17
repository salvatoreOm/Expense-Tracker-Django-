# Expense Tracker

A full-stack expense tracking web application built with Django. Users can sign up, log in, and manage their personal expenses with data visualization.

## Features

- User authentication (signup, login, logout)
- Add, edit, and delete expenses
- Dashboard with expense summaries (daily, weekly, monthly, yearly)
- Interactive charts for expense visualization
- Category-based expense tracking
- User data isolation (each user sees only their own expenses)

## Tech Stack

- Backend: Django 6.0, Python 3.12
- Database: SQLite
- Frontend: HTML5, Tailwind CSS
- Charts: Chart.js

## Installation

1. Clone the repository
```bash
git clone https://github.com/salvatoreOm/Expense-Tracker-Django-.git
cd Expense-Tracker-Django-
```

2. Create and activate virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies
```bash
pip install django
```

4. Run migrations
```bash
cd mysite
python manage.py migrate
```

5. Start the development server
```bash
python manage.py runserver
```

6. Open your browser and navigate to `http://127.0.0.1:8000`

## Usage

1. Create an account or log in
2. Add expenses with name, amount, and category
3. View your expense summaries on the dashboard
4. Edit or delete expenses as needed

## Project Structure

```
mysite/
├── myapp/
│   ├── models.py        # Expense model
│   ├── views.py         # View functions
│   ├── forms.py         # Django forms
│   ├── urls.py          # URL routing
│   └── templates/       # HTML templates
├── mysite/
│   └── settings.py      # Django settings
└── manage.py
```

## License

This project is open source.
