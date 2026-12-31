from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse


User = get_user_model()


class AuthenticationSecurityTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="StrongPassword123!"
        )

    def authenticate_user(self):
        response = self.client.post(
            reverse("token_obtain_pair"),
            {
                "email": "test@example.com",
                "password": "StrongPassword123!"
            },
            format="json"
        )

        access_token = response.data["access"]

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {access_token}"
        )

    def test_user_registration(self):
        response = self.client.post(
            "/api/register/",
            {
                "username": "newuser",
                "email": "new@example.com",
                "password": "AnotherStrongPassword123!",
                "confirm_password": "AnotherStrongPassword123!"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        new_user = User.objects.get(email="new@example.com")

        self.assertTrue(
            new_user.check_password("AnotherStrongPassword123!")
        )

    def test_registration_cannot_create_admin(self):
        response = self.client.post(
            "/api/register/",
            {
                "username": "hacker",
                "email": "hacker@example.com",
                "password": "AnotherStrongPassword123!",
                "confirm_password": "AnotherStrongPassword123!",
                "is_staff": True,
                "is_superuser": True
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertFalse(
            User.objects.filter(email="hacker@example.com").exists()
        )

    def test_login_returns_jwt_tokens(self):
        response = self.client.post(
            reverse("token_obtain_pair"),
            {
                "email": "test@example.com",
                "password": "StrongPassword123!"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

    def test_dashboard_requires_authentication(self):
        response = self.client.get("/api/dashboard/")

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_authenticated_user_can_access_dashboard(self):
        self.authenticate_user()

        response = self.client.get("/api/dashboard/")

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_user_can_access_own_profile(self):
        self.authenticate_user()

        response = self.client.get(
            reverse("profile")
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.data["email"],
            "test@example.com"
        )

    def test_normal_user_cannot_access_staff_dashboard(self):
        self.authenticate_user()

        response = self.client.get("/api/staff/")

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

    def test_normal_user_cannot_access_admin_dashboard(self):
        self.authenticate_user()

        response = self.client.get("/api/admin-dashboard/")

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )