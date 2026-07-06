from api.booking_api import BookingAPI
from utils.assertions import Assert
import allure

@allure.feature("Booking")
class TestGetBooking:
      
    @allure.story("Get Booking")
    @allure.title("Booking can be 'get' successfully")   
    def test_get_booking(self, booking):

        booking_id = booking["bookingid"]

        response = BookingAPI().get_booking(booking_id)

        Assert.status_code(response, 200)
        Assert.response_time(response, 2000)