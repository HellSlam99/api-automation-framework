from api.base_api import BaseAPI
from constants.endpoints import AUTH


class AuthAPI(BaseAPI):

    def create_token(self, payload):
        return self.post(
            AUTH,
            json=payload
        )