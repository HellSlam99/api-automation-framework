import pytest

from api.booking_api import BookingAPI
from utils.random_data import RandomData


@pytest.fixture()
def booking():

    payload = RandomData.booking_payload()

    response = BookingAPI().create_booking(payload)

    assert response.status_code == 200

    return response.json()