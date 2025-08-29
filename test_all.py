import requests
import json

BASE_URL = "http://127.0.0.1:8000"  
headers = {"Content-Type": "application/json"}

# 1. Login
login_data = {"email": "test@example.com", "password": "testpassword123"}
login_response = requests.post(f"{BASE_URL}/api/auth/login/", json=login_data, headers=headers)
access_token = login_response.json()['tokens']['access']
auth_headers = {**headers, "Authorization": f"Bearer {access_token}"}

print("Login successful")

# 2. Create Doctor
doctor_data = {
    "first_name": "Emily", "last_name": "Smith", "specialization": "CARDIOLOGY",
    "contact_number": "9876543210", "email": "emily.smith@hospital.com",
    "address": "456 Doctor Lane", "license_number": "MD789012", "years_of_experience": 8
}
doctor_response = requests.post(f"{BASE_URL}/api/doctors/", json=doctor_data, headers=auth_headers)
print("Doctor created:", doctor_response.json())

# 3. Assign Doctor to Patient
mapping_data = {"patient": 1, "doctor": 1, "notes": "Regular checkup"}
mapping_response = requests.post(f"{BASE_URL}/api/mappings/", json=mapping_data, headers=auth_headers)
print("Mapping created:", mapping_response.json())

# 4. View All Data
patients_response = requests.get(f"{BASE_URL}/api/patients/", headers=auth_headers)
doctors_response = requests.get(f"{BASE_URL}/api/doctors/", headers=auth_headers)  
mappings_response = requests.get(f"{BASE_URL}/api/mappings/1/", headers=auth_headers)

print("\n1. Patients:", patients_response.json())
print("2. Doctors:", doctors_response.json())
print("3. Patient's Doctors:", mappings_response.json())