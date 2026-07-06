class BookingAssertions:

    @staticmethod
    def verify_booking(response, payload):

        body = response.json()

        assert body["firstname"] == payload.firstname
        assert body["lastname"] == payload.lastname
        assert body["totalprice"] == payload.totalprice
        assert body["depositpaid"] == payload.depositpaid