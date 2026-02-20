from rest_framework import status
from rest_framework.test import APITestCase


class APISmokeTests(APITestCase):
    def setUp(self):
        self.register_url = "/api/auth/register/"
        self.login_url = "/api/auth/login/"
        self.user_payload = {
            "name": "Alice",
            "email": "alice@example.com",
            "password": "password123",
        }
        self.login_payload = {
            "email": "alice@example.com",
            "password": "password123",
        }

    def register_user(self):
        return self.client.post(self.register_url, self.user_payload, format="json")

    def login_user(self):
        self.register_user()
        response = self.client.post(self.login_url, self.login_payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        token = response.data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
        return response

    def test_auth_register_and_login(self):
        register_response = self.register_user()
        self.assertEqual(register_response.status_code, status.HTTP_201_CREATED)

        login_response = self.client.post(self.login_url, self.login_payload, format="json")
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        self.assertIn("access", login_response.data)

    def test_patients_endpoints(self):
        self.login_user()

        create_response = self.client.post(
            "/api/patients/",
            {
                "name": "John Doe",
                "age": 45,
                "gender": "M",
                "medical_history": "Diabetes",
            },
            format="json",
        )
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        patient_id = create_response.data["id"]

        list_response = self.client.get("/api/patients/")
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(list_response.data), 1)

        detail_response = self.client.get(f"/api/patients/{patient_id}/")
        self.assertEqual(detail_response.status_code, status.HTTP_200_OK)

        update_response = self.client.put(
            f"/api/patients/{patient_id}/",
            {
                "name": "John Doe",
                "age": 46,
                "gender": "M",
                "medical_history": "Diabetes, hypertension",
            },
            format="json",
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)

        delete_response = self.client.delete(f"/api/patients/{patient_id}/")
        self.assertEqual(delete_response.status_code, status.HTTP_200_OK)

    def test_doctors_endpoints(self):
        self.login_user()

        create_response = self.client.post(
            "/api/doctors/",
            {
                "name": "Sarah Smith",
                "specialization": "Cardiology",
                "experience_years": 12,
                "email": "dr.smith@example.com",
                "phone": "555-1234",
            },
            format="json",
        )
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        doctor_id = create_response.data["id"]

        list_response = self.client.get("/api/doctors/")
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(list_response.data), 1)

        detail_response = self.client.get(f"/api/doctors/{doctor_id}/")
        self.assertEqual(detail_response.status_code, status.HTTP_200_OK)

        update_response = self.client.put(
            f"/api/doctors/{doctor_id}/",
            {
                "name": "Sarah Smith",
                "specialization": "Cardiology",
                "experience_years": 13,
                "email": "dr.smith@example.com",
                "phone": "555-9876",
            },
            format="json",
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)

        delete_response = self.client.delete(f"/api/doctors/{doctor_id}/")
        self.assertEqual(delete_response.status_code, status.HTTP_200_OK)

    def test_mappings_endpoints(self):
        self.login_user()

        patient_response = self.client.post(
            "/api/patients/",
            {
                "name": "John Doe",
                "age": 45,
                "gender": "M",
                "medical_history": "Diabetes",
            },
            format="json",
        )
        patient_id = patient_response.data["id"]

        doctor_response = self.client.post(
            "/api/doctors/",
            {
                "name": "Sarah Smith",
                "specialization": "Cardiology",
                "experience_years": 12,
                "email": "dr.smith@example.com",
                "phone": "555-1234",
            },
            format="json",
        )
        doctor_id = doctor_response.data["id"]

        mapping_response = self.client.post(
            "/api/mappings/",
            {"patient": patient_id, "doctor": doctor_id},
            format="json",
        )
        self.assertEqual(mapping_response.status_code, status.HTTP_201_CREATED)
        mapping_id = mapping_response.data["id"]

        list_response = self.client.get("/api/mappings/")
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(list_response.data), 1)

        by_patient_response = self.client.get(f"/api/mappings/{patient_id}/")
        self.assertEqual(by_patient_response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(by_patient_response.data), 1)

        delete_response = self.client.delete(f"/api/mappings/{mapping_id}/")
        self.assertEqual(delete_response.status_code, status.HTTP_200_OK)

    def test_patients_requires_auth(self):
        response = self.client.get("/api/patients/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
