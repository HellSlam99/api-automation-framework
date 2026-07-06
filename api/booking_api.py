from api.base_api import BaseAPI
from constants.endpoints import BOOKING


class BookingAPI(BaseAPI):

    def create_booking(self, payload):
        return self.post(
            BOOKING,
            json=payload.model_dump()
        )

    def get_booking(self, booking_id):
        return self.get(
            f"{BOOKING}/{booking_id}"
        )

    def update_booking(self, booking_id, token, payload):

        headers = {
            "Cookie": f"token={token}"
        }

        return self.put(
            f"{BOOKING}/{booking_id}",
            headers=headers,
            json=payload.model_dump()
        )

    def partial_update_booking(self, booking_id, token, payload):

        headers = {
            "Cookie": f"token={token}"
        }

        return self.patch(
            f"{BOOKING}/{booking_id}",
            headers=headers,
            json=payload
        )

    def delete_booking(self, booking_id, token):

        headers = {
            "Cookie": f"token={token}"
        }

        return self.delete(
            f"{BOOKING}/{booking_id}",
            headers=headers
        )

    def get_all_bookings(self):
        return self.get(BOOKING)