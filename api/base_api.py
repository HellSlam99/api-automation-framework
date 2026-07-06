from clients.api_client import APIClient


class BaseAPI:

    def __init__(self):
        self.client = APIClient()

    def get(self, endpoint, **kwargs):
        return self.client.request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self.client.request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self.client.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self.client.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.client.request("DELETE", endpoint, **kwargs)