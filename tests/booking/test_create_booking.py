from api.booking_api import BookingAPI
import allure
from utils.random_data import RandomData
from utils.assertions import Assert

@allure.feature("Booking")
class TestBooking:

    @allure.story("Create Booking")
    @allure.title("Verify booking can be created successfully")
    def test_create_booking(self):

        payload = RandomData.booking_payload()

        response = BookingAPI().create_booking(payload)

        Assert.status_code(response, 200)

        body = response.json()

        assert body["booking"]["firstname"] == payload.firstname