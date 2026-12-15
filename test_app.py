
import unittest
from datetime import datetime, timedelta, timezone

from app import app, tokens


class TokenAuthenticationTests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()
        tokens.clear()

    def get_token(self):
        response = self.client.post(
            "/login",
            json={
                "username": "student123",
                "password": "12345"
            }
        )
        return response.get_json()["access_token"]

    # Test 1: Successful login
    def test_valid_login(self):
        response = self.client.post(
            "/login",
            json={
                "username": "student123",
                "password": "12345"
            }
        )
        self.assertEqual(response.status_code, 200)

    # Test 2: Invalid login
    def test_invalid_login(self):
        response = self.client.post(
            "/login",
            json={
                "username": "student123",
                "password": "wrong"
            }
        )
        self.assertEqual(response.status_code, 401)

    # Test 3: Missing token
    def test_missing_token(self):
        response = self.client.get("/student/results")
        self.assertEqual(response.status_code, 401)

    # Test 4: Invalid token
    def test_invalid_token(self):
        response = self.client.get(
            "/student/results",
            headers={"Authorization": "Bearer invalidtoken"}
        )
        self.assertEqual(response.status_code, 401)

    # Test 5: Valid token
    def test_valid_token(self):
        token = self.get_token()

        response = self.client.get(
            "/student/results",
            headers={"Authorization": f"Bearer {token}"}
        )
        self.assertEqual(response.status_code, 200)

    # Test 6: Expired token
    def test_expired_token(self):
        token = self.get_token()

        tokens[token]["expiry"] = (
            datetime.now(timezone.utc) - timedelta(seconds=1)
        )

        response = self.client.get(
            "/student/results",
            headers={"Authorization": f"Bearer {token}"}
        )
        self.assertEqual(response.status_code, 401)

    # Test 7: Logout and token revocation
    def test_logout(self):
        token = self.get_token()

        headers = {"Authorization": f"Bearer {token}"}

        logout_response = self.client.post(
            "/logout", headers=headers
        )
        self.assertEqual(logout_response.status_code, 200)

        response = self.client.get(
            "/student/results", headers=headers
        )
        self.assertEqual(response.status_code, 401)


if __name__ == "__main__":
    unittest.main()
