from datetime import date, timedelta

from faker import Faker

from models.booking import BookingDates
from models.booking import BookingRequest

fake = Faker()


class RandomData:

    @staticmethod
    def booking_payload():

        checkin = date.today() + timedelta(days=1)
        checkout = checkin + timedelta(days=3)

        return BookingRequest(
            firstname=fake.first_name(),
            lastname=fake.last_name(),
            totalprice=fake.random_int(100, 5000),
            depositpaid=fake.boolean(),
            bookingdates=BookingDates(
                checkin=str(checkin),
                checkout=str(checkout),
            ),
            additionalneeds=fake.random_element(
                ["Breakfast", "Lunch", "Dinner", "None"]
            ),
        )