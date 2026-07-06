from api.booking_api import BookingAPI
from utils.random_data import RandomData
from utils.assertions import Assert
from utils.booking_assertions import BookingAssertions
import allure

@allure.feature("Booking")
class TestUpdateBooking:
    @allure.story("Update Booking")
    @allure.title("Booking can be updated successfully")
    def test_update_booking(self, auth_token, booking):

        booking_id = booking["bookingid"]

        payload = RandomData.booking_payload()

        response = BookingAPI().update_booking(
            booking_id=booking_id,
            token=auth_token,
            payload=payload
        )

        Assert.status_code(response, 200)
        BookingAssertions.verify_booking(response, payload)