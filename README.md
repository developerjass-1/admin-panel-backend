Backend (Django) with JWT (email-login)

Quick start:

1. Create virtual env and install:
   python -m venv venv
   venv\Scripts\activate   # windows
   source venv/bin/activate  # mac/linux
   pip install -r backend/requirements.txt

2. Set environment variables:
   Copy backend/.env to backend/.env (already present) and edit DB credentials.

3. Run migrations and create a superuser (with email):
   cd backend
   python manage.py migrate
   python manage.py createsuperuser --email admin@example.com

4. Run server:
   python manage.py runserver

5. Test login:
   POST http://127.0.0.1:8000/api/login/  body: { "email": "admin@example.com", "password": "yourpass" }

6. Test protected:
   GET http://127.0.0.1:8000/api/protected/  with Authorization: Bearer <access_token>
