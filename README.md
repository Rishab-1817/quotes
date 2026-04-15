# Random Quote Django App

A simple Django project that shows a random quote on the homepage.

## Setup

1. Create and activate a Python virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Run migrations:

   ```powershell
   python manage.py migrate
   ```

4. Start locally with Gunicorn (Windows users should run this from WSL or a Linux environment, because Gunicorn is not supported natively on Windows):

   ```bash
   gunicorn quoteproject.wsgi:application --bind 0.0.0.0:8000
   ```

5. Open `http://127.0.0.1:8000/` in your browser.
