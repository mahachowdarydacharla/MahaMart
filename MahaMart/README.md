# MahaMart
Educational Django shopping demo. Windows PowerShell setup:

python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe manage.py makemigrations shop
.\venv\Scripts\python.exe manage.py migrate
.\venv\Scripts\python.exe manage.py seed
.\venv\Scripts\python.exe manage.py createsuperuser
.\venv\Scripts\python.exe manage.py runserver

Open http://127.0.0.1:8000/ and /admin/. Register a customer separately. Sample products use emoji illustrations; admin can provide image URLs. Checkout is simulated; use fictional details. Recommendations use category and word overlap, not a trained ML model. Google login, real payments and shipping integrations are not included.

## Public deployment
Generate migrations locally and commit them with source to GitHub. On Render create a PostgreSQL database and Python web service. Set DATABASE_URL to the database connection string and SECRET_KEY to a unique random secret. Build command: pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput && python manage.py seed
Start command: gunicorn mahamart.wsgi:application
Create an admin through an authorized service shell. Hosting and database availability depend on plan. Never commit secrets or real customer data. This is a demo, not production audited.

## Manual verification
Register two users, add a product, change quantity, checkout with fictional details, download invoice, update order status in admin, verify the other account cannot access the invoice. Check mobile layout. Runtime testing was not possible in the packaging environment.
