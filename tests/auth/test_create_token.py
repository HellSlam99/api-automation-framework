from api.auth_api import AuthAPI
from config.settings import settings
from models.auth import AuthRequest


class TestAuth:

    def test_create_token(self):
        api = AuthAPI()

        payload = AuthRequest(
            username=settings["username"],
            password=settings["password"]
        )

        response = api.create_token(
            payload.model_dump()
        )

        assert response.status_code == 200

        token = response.json()["token"]

        assert token is not None