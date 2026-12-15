# Blood Bank Management System (Django)

A beginner-friendly educational project using Python, Django and SQLite.

## Features
- User registration as donor or patient
- Login/logout and role-based dashboards
- Donors can submit donation records
- Admin can verify donations
- Patients can submit blood requests and view request history
- Staff can approve/reject requests
- Home page displays indicative verified stock by blood group

## Setup (Windows / VS Code)

1. Install Python 3.10+.
2. Extract this ZIP and open the `blood_bank_management` folder in VS Code.
3. Open Terminal in VS Code and run:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations bank
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

4. Open `http://127.0.0.1:8000/`.
5. Admin panel: `http://127.0.0.1:8000/admin/`. Sign in using the superuser created above.
6. In admin, verify donation records under Donations. Staff users can manage patient requests at `/manage-requests/`.

## macOS / Linux activation
```bash
source venv/bin/activate
```

