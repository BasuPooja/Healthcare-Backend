# Healthcare Backend

🚀 **Features**
- User Authentication - JWT-based registration and login
- Patient Management - Full CRUD operations for patient records
- Doctor Management - Full CRUD operations for doctor profiles
- Patient-Doctor Assignment - Assign doctors to patients with notes
- PostgreSQL Database - Secure data storage
- RESTful APIs - Clean and consistent API endpoints
- JWT Security - Secure authentication with access and refresh tokens

🛠️ **Technology Stack**
- **Backend**: Django 5.2.5 + Django REST Framework
- **Database**: PostgreSQL
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Environment Management**: python-dotenv

📋 **API Endpoints**

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/token/refresh/` - Refresh JWT token

### Patient Management (Authenticated)
- `POST /api/patients/` - Create new patient
- `GET /api/patients/` - List all patients (user-specific)
- `GET /api/patients/<id>/` - Get patient details
- `PUT /api/patients/<id>/` - Update patient
- `DELETE /api/patients/<id>/` - Delete patient

### Doctor Management (Authenticated)
- `POST /api/doctors/` - Create new doctor
- `GET /api/doctors/` - List all doctors
- `GET /api/doctors/<id>/` - Get doctor details
- `PUT /api/doctors/<id>/` - Update doctor
- `DELETE /api/doctors/<id>/` - Delete doctor

### Patient-Doctor Mapping
- `POST /api/mappings/` - Assign doctor to patient
- `GET /api/mappings/` - List all assignments
- `GET /api/mappings/<patient_id>/` - Get doctors for a patient
- `DELETE /api/mappings/<id>/` - Remove assignment

---

🚀 **Installation & Setup**

### Prerequisites
- Python 3.8+
- PostgreSQL
- pip

### 1. Clone and Setup
```bash
# Create project directory
mkdir healthcare
cd healthcare

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install Django djangorestframework djangorestframework-simplejwt psycopg2-binary python-dotenv requests
```

### 2. Database Setup
```bash
# Create PostgreSQL database
createdb healthcare
```

### 3. Configuration
```bash
# Create environment file
cp .env.example .env

# Edit .env with your credentials
DEBUG=True
SECRET_KEY=your-secure-secret-key-here
DB_NAME=healthcare
DB_USER=postgres
DB_PASSWORD=Post@1234
DB_HOST=localhost
DB_PORT=5432
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 4. Database Migrations
```bash
# Apply migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

### 5. Run Development Server
```bash
python manage.py runserver
```
Server will start at: http://127.0.0.1:8000/

---

📝 **API Usage Examples**

#### User Registration
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/   -H "Content-Type: application/json"   -d '{
    "email": "user@example.com",
    "username": "testuser",
    "password": "securepassword123"
  }'
```

#### User Login
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/   -H "Content-Type: application/json"   -d '{
    "email": "user@example.com",
    "password": "securepassword123"
  }'
```

#### Create Patient (with JWT)
```bash
curl -X POST http://127.0.0.1:8000/api/patients/   -H "Content-Type: application/json"   -H "Authorization: Bearer YOUR_ACCESS_TOKEN"   -d '{
    "first_name": "John",
    "last_name": "Doe",
    "date_of_birth": "1990-01-01",
    "gender": "M",
    "contact_number": "1234567890",
    "address": "123 Main Street",
    "medical_history": "No significant history"
  }'
```

---

🧪 **Testing**

**Manual Testing with Thunder Client**
- Install Thunder Client VS Code extension
- Test endpoints in sequence:
  - Register user
  - Login to get JWT token
  - Create patient/doctor with token
  - Assign doctor to patient
  - Verify data retrieval

**Automated Testing**
```bash
# Run comprehensive test
python test_all.py
```

---

📊 **Database Schema**

**Models**
- User - Custom user model with email authentication
- Patient - Patient records with medical information
- Doctor - Doctor profiles with specialization
- PatientDoctorMapping - Many-to-many relationship between patients and doctors

---

🔒 **Security Features**
- JWT token authentication
- Password hashing with PBKDF2
- Environment variable configuration
- SQL injection prevention with Django ORM
- CORS protection
- Input validation and sanitization

---
