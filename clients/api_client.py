import time

from clients.session_manager import SessionManager
from config.settings import settings
from exceptions.api_exception import (
    AuthenticationException,
    ClientException,
    ServerException,
)
from utils.logger import framework_logger
from utils.retry import retry_api

class APIClient:

    def __init__(self):
        self.session = SessionManager.get_session()
        self.base_url = settings["base_url"]
        self.timeout = settings["timeout"]

    @retry_api
    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"

        framework_logger.info(f"{method} {url}")

        if "json" in kwargs:
            framework_logger.info(f"Payload: {kwargs['json']}")

        start = time.time()

        response = self.session.request(
            method=method,
            url=url,
            timeout=self.timeout,
            verify=settings["verify_ssl"],
            **kwargs
        )

        elapsed = round((time.time() - start) * 1000, 2)

        framework_logger.info(f"Status Code : {response.status_code}")
        framework_logger.info(f"Response Time : {elapsed} ms")
        framework_logger.info(response.text)

        if response.status_code == 401:
            raise AuthenticationException("Authentication Failed")

        if response.status_code >= 500:
            raise ServerException(response.text)

        if response.status_code >= 400:
            raise ClientException(response.text)

        return response