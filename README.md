# Expense Tracker

A full-featured personal finance web app built with Django. Track one-time and recurring expenses, monitor income, visualize spending patterns, and convert currencies — all in one responsive dashboard.

The free PythonAnywhere deployment has expired, so run it locally (below).

---

## Features

**Authentication & User Isolation**
Each user sees only their own data. Supports registration, login, and profile management with session-based auth.

**Expense & Income Tracking**
Log one-time expenses and multiple income sources. Edit or delete records at any time. All data is user-scoped.

**Recurring Expenses**
Schedule expenses by frequency — daily, monthly, or yearly. Amounts are calculated automatically based on the selected interval.

**Financial Dashboard**
A summary view of total income, one-time expenses, recurring expenses, and net income — with interactive Chart.js visualizations for monthly projections.

**Currency Converter**
Live exchange rate integration supporting USD, EUR, INR, GBP, JPY, and more. Convert amounts directly within the app.

**Responsive UI**
Built with Material Dashboard and Bootstrap 5. Fixed sidebar on desktop, offcanvas menu on mobile.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django (Python 3.8+) |
| Frontend | HTML, Bootstrap 5, Material Dashboard, Chart.js |
| Database | SQLite (PythonAnywhere) / MySQL (local) |
| Deployment | PythonAnywhere |
| Version Control | Git + GitHub |

---

## Local Setup

### Prerequisites
- Python 3.8+
- Git

### Steps

```bash
# 1. Clone the repo
git clone https://github.com/Anishbh06/Expense-Tracker.git
cd Expense-Tracker

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply migrations
python manage.py migrate

# 5. Collect static files
python manage.py collectstatic

# 6. Start the development server
python manage.py runserver
```

Visit [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

For deployment, follow the [PythonAnywhere Django guide](https://help.pythonanywhere.com/pages/DeployingDjango/).

---

## Project Structure

```
Expense-Tracker/
├── tracker/
│   ├── models.py         # Expense, Income, RecurringExpense models
│   ├── views.py          # Dashboard, CRUD, currency converter
│   ├── urls.py
│   └── templates/        # HTML templates
├── static/               # CSS, JS, Material Dashboard assets
├── manage.py
└── requirements.txt
```



## Contact

**Anish** — [anishbharish@gmail.com](mailto:anishbharish@gmail.com)

## Tests

```bash
python manage.py test
```

The tests cover login protection on the main pages and the rule that one user cannot edit or delete another user's expense.

## Configuration

`DJANGO_SECRET_KEY` sets the secret key and `DJANGO_DEBUG=1` turns on debug mode. The secret key used to be hard-coded in `settings.py`; it now comes from the environment.
