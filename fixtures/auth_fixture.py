import pytest

from api.auth_api import AuthAPI
from config.settings import settings
from models.auth import AuthRequest


@pytest.fixture(scope="session")
def auth_token():

    payload = AuthRequest(
        username=settings["username"],
        password=settings["password"],
    )

    response = AuthAPI().create_token(payload.model_dump())

    assert response.status_code == 200

    return response.json()["token"]