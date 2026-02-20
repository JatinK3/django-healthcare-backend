# Healthcare Backend (Django + DRF)

Backend API for a healthcare system with JWT authentication, patient and doctor management, and patient‑doctor mappings.

**Overview**
This project implements the full assignment requirements using Django, Django REST Framework, and PostgreSQL. It includes JWT auth, RESTful CRUD endpoints, data validation, and a complete testing guide (curl + Postman) alongside automated API tests.

**Requirement Coverage**
| Requirement | Implementation |
| --- | --- |
| Django + DRF backend | Project built with Django and `djangorestframework` |
| PostgreSQL database | Configured in `healthcare_backend/healthcare_backend/settings.py` via env vars |
| JWT authentication | `djangorestframework-simplejwt` with access/refresh tokens |
| RESTful APIs for patients/doctors | DRF `ModelViewSet` CRUD endpoints |
| Django ORM modeling | Models in `accounts`, `patients`, `doctors`, `mappings` apps |
| Validation & error handling | Serializer validation + 400/401/403/404 responses |
| Env vars for secrets | `.env` used for `SECRET_KEY` and DB config |
| API testing | Postman + curl guides, automated API tests included |

**Tech Stack**
- Django
- Django REST Framework
- SimpleJWT
- PostgreSQL

**Project Structure**
- `healthcare_backend/accounts` for custom user model and auth
- `healthcare_backend/patients` for patient CRUD
- `healthcare_backend/doctors` for doctor CRUD
- `healthcare_backend/mappings` for patient‑doctor assignments

**ER Diagram**
Mermaid (for GitHub rendering):
```mermaid
erDiagram
    USER ||--o{ PATIENT : creates
    PATIENT ||--o{ PATIENT_DOCTOR_MAPPING : assigned
    DOCTOR ||--o{ PATIENT_DOCTOR_MAPPING : assigned

    USER {
        int id PK
        string name
        string email
        boolean is_active
        boolean is_staff
        datetime created_at
    }
    PATIENT {
        int id PK
        string name
        int age
        string gender
        text medical_history
        int created_by FK
        datetime created_at
        datetime updated_at
    }
    DOCTOR {
        int id PK
        string name
        string specialization
        int experience_years
        string email
        string phone
        datetime created_at
        datetime updated_at
    }
    PATIENT_DOCTOR_MAPPING {
        int id PK
        int patient FK
        int doctor FK
        datetime assigned_at
    }
```

Rendered image:
![ER Diagram](docs/er-diagram.svg)
PNG version:
![ER Diagram PNG](docs/er-diagram.png)

**Local Requirements**
- Python 3.10+
- PostgreSQL running locally

**Environment Setup**
Create a `.env` file in the project root (same directory as `start.sh`). You can copy `.env.example`:
```bash
cp .env.example .env
```
Then update values as needed:
```env
SECRET_KEY=dev-secret-change-me
DEBUG=True
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=5432
```

**Quick Start (Recommended)**
This script installs dependencies, creates the database, runs migrations, and starts the dev server.
```bash
bash start.sh 8000
```
API base URL: `http://127.0.0.1:8000/api/`

**Manual Start (Alternative)**
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python db_init.py
cd healthcare_backend
python manage.py makemigrations
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

**Dependency Install with uv (Alternative)**
If you prefer `uv`, you can install dependencies with:
```bash
uv sync
```
Then continue with the manual steps (db init, migrations, runserver).

**Authentication (JWT)**
Login returns `access` and `refresh` tokens. Use the access token on every protected request:
```
Authorization: Bearer <access_token>
```

**API Endpoints**
| Method | Path | Description |
| --- | --- | --- |
| POST | `/api/auth/register/` | Register a new user |
| POST | `/api/auth/login/` | Log in and get JWT tokens |
| POST | `/api/patients/` | Create a patient (auth required) |
| GET | `/api/patients/` | List your patients (auth required) |
| GET | `/api/patients/<id>/` | Get a patient (auth required) |
| PUT | `/api/patients/<id>/` | Update a patient (auth required) |
| DELETE | `/api/patients/<id>/` | Delete a patient (auth required) |
| POST | `/api/doctors/` | Create a doctor (auth required) |
| GET | `/api/doctors/` | List doctors (auth required) |
| GET | `/api/doctors/<id>/` | Get a doctor (auth required) |
| PUT | `/api/doctors/<id>/` | Update a doctor (auth required) |
| DELETE | `/api/doctors/<id>/` | Delete a doctor (auth required) |
| POST | `/api/mappings/` | Assign doctor to patient (auth required) |
| GET | `/api/mappings/` | List all mappings (auth required) |
| GET | `/api/mappings/<patient_id>/` | List doctors for a patient (auth required) |
| DELETE | `/api/mappings/<id>/` | Remove a mapping (auth required) |

**Validation & Error Handling**
- Duplicate email on register returns `400`.
- Invalid credentials return `400`.
- Missing/invalid token returns `401`.
- Deleting another user’s patient returns `403`.
- Duplicate patient‑doctor mapping returns `400`.
- No doctors for a patient returns `404`.

**Automated Tests**
Run the API test suite:
```bash
cd healthcare_backend
python manage.py test
```
Notes:
- Django creates a separate PostgreSQL test database (usually `test_<DB_NAME>`) and drops it after the run.
- The DB user must have permission to create databases.
- Last verified: 2026-02-20 (5 tests, all passing).

**All Endpoint Requests (curl)**
Register:
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Alice","email":"alice@example.com","password":"password123"}'
```

Login:
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"alice@example.com","password":"password123"}'
```

Create patient:
```bash
curl -X POST http://127.0.0.1:8000/api/patients/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","age":45,"gender":"M","medical_history":"Diabetes"}'
```

List patients:
```bash
curl -H "Authorization: Bearer $TOKEN" \
  http://127.0.0.1:8000/api/patients/
```

Get patient by id:
```bash
curl -H "Authorization: Bearer $TOKEN" \
  http://127.0.0.1:8000/api/patients/1/
```

Update patient by id:
```bash
curl -X PUT http://127.0.0.1:8000/api/patients/1/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","age":46,"gender":"M","medical_history":"Diabetes, hypertension"}'
```

Delete patient by id:
```bash
curl -X DELETE http://127.0.0.1:8000/api/patients/1/ \
  -H "Authorization: Bearer $TOKEN"
```

Create doctor:
```bash
curl -X POST http://127.0.0.1:8000/api/doctors/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"Sarah Smith","specialization":"Cardiology","experience_years":12,"email":"dr.smith@example.com","phone":"555-1234"}'
```

List doctors:
```bash
curl -H "Authorization: Bearer $TOKEN" \
  http://127.0.0.1:8000/api/doctors/
```

Get doctor by id:
```bash
curl -H "Authorization: Bearer $TOKEN" \
  http://127.0.0.1:8000/api/doctors/1/
```

Update doctor by id:
```bash
curl -X PUT http://127.0.0.1:8000/api/doctors/1/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"Sarah Smith","specialization":"Cardiology","experience_years":13,"email":"dr.smith@example.com","phone":"555-9876"}'
```

Delete doctor by id:
```bash
curl -X DELETE http://127.0.0.1:8000/api/doctors/1/ \
  -H "Authorization: Bearer $TOKEN"
```

Assign doctor to patient (create mapping):
```bash
curl -X POST http://127.0.0.1:8000/api/mappings/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"patient":1,"doctor":1}'
```

List mappings:
```bash
curl -H "Authorization: Bearer $TOKEN" \
  http://127.0.0.1:8000/api/mappings/
```

List mappings by patient id:
```bash
curl -H "Authorization: Bearer $TOKEN" \
  http://127.0.0.1:8000/api/mappings/1/
```

Delete mapping by id:
```bash
curl -X DELETE http://127.0.0.1:8000/api/mappings/1/ \
  -H "Authorization: Bearer $TOKEN"
```

**Postman Testing Guide (All Endpoints)**
Step 1: Create a new environment
```text
base_url = http://127.0.0.1:8000/api
token = <leave blank for now>
```

Step 2: Register a user  
Method: `POST`  
URL: `{{base_url}}/auth/register/`  
Headers: `Content-Type: application/json`  
Body (raw JSON):
```json
{
  "name": "Alice",
  "email": "alice@example.com",
  "password": "password123"
}
```

Step 3: Login to get a token  
Method: `POST`  
URL: `{{base_url}}/auth/login/`  
Headers: `Content-Type: application/json`  
Body (raw JSON):
```json
{
  "email": "alice@example.com",
  "password": "password123"
}
```
Copy the `access` value from the response, then set the environment variable `token`.

Step 4: Use this header for all protected requests  
Header: `Authorization: Bearer {{token}}`

Request: Create patient  
Method: `POST`  
URL: `{{base_url}}/patients/`  
Headers: `Content-Type: application/json`; `Authorization: Bearer {{token}}`  
Body (raw JSON):
```json
{
  "name": "John Doe",
  "age": 45,
  "gender": "M",
  "medical_history": "Diabetes"
}
```

Request: List patients  
Method: `GET`  
URL: `{{base_url}}/patients/`  
Headers: `Authorization: Bearer {{token}}`

Request: Get patient by id  
Method: `GET`  
URL: `{{base_url}}/patients/1/`  
Headers: `Authorization: Bearer {{token}}`

Request: Update patient by id  
Method: `PUT`  
URL: `{{base_url}}/patients/1/`  
Headers: `Content-Type: application/json`; `Authorization: Bearer {{token}}`  
Body (raw JSON):
```json
{
  "name": "John Doe",
  "age": 46,
  "gender": "M",
  "medical_history": "Diabetes, hypertension"
}
```

Request: Delete patient by id  
Method: `DELETE`  
URL: `{{base_url}}/patients/1/`  
Headers: `Authorization: Bearer {{token}}`

Request: Create doctor  
Method: `POST`  
URL: `{{base_url}}/doctors/`  
Headers: `Content-Type: application/json`; `Authorization: Bearer {{token}}`  
Body (raw JSON):
```json
{
  "name": "Sarah Smith",
  "specialization": "Cardiology",
  "experience_years": 12,
  "email": "dr.smith@example.com",
  "phone": "555-1234"
}
```

Request: List doctors  
Method: `GET`  
URL: `{{base_url}}/doctors/`  
Headers: `Authorization: Bearer {{token}}`

Request: Get doctor by id  
Method: `GET`  
URL: `{{base_url}}/doctors/1/`  
Headers: `Authorization: Bearer {{token}}`

Request: Update doctor by id  
Method: `PUT`  
URL: `{{base_url}}/doctors/1/`  
Headers: `Content-Type: application/json`; `Authorization: Bearer {{token}}`  
Body (raw JSON):
```json
{
  "name": "Sarah Smith",
  "specialization": "Cardiology",
  "experience_years": 13,
  "email": "dr.smith@example.com",
  "phone": "555-9876"
}
```

Request: Delete doctor by id  
Method: `DELETE`  
URL: `{{base_url}}/doctors/1/`  
Headers: `Authorization: Bearer {{token}}`

Request: Assign doctor to patient (create mapping)  
Method: `POST`  
URL: `{{base_url}}/mappings/`  
Headers: `Content-Type: application/json`; `Authorization: Bearer {{token}}`  
Body (raw JSON):
```json
{
  "patient": 1,
  "doctor": 1
}
```

Request: List mappings  
Method: `GET`  
URL: `{{base_url}}/mappings/`  
Headers: `Authorization: Bearer {{token}}`

Request: List mappings by patient id  
Method: `GET`  
URL: `{{base_url}}/mappings/1/`  
Headers: `Authorization: Bearer {{token}}`

Request: Delete mapping by id  
Method: `DELETE`  
URL: `{{base_url}}/mappings/1/`  
Headers: `Authorization: Bearer {{token}}`

**Notes**
- All non-auth endpoints require `Authorization: Bearer <access_token>`.
- `GET /api/mappings/<patient_id>/` uses the patient ID, while `DELETE /api/mappings/<id>/` uses the mapping ID.
