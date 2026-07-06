from api.booking_api import BookingAPI
from utils.assertions import Assert
import allure

@allure.feature("Booking")
class TestDeleteBooking:

    @allure.story("Delete Booking")
    @allure.title("Booking can be deleted successfully")
    def test_delete_booking(self, auth_token, booking):

        booking_id = booking["bookingid"]

        response = BookingAPI().delete_booking(
            booking_id=booking_id,
            token=auth_token
        )

        Assert.status_code(response, 201)