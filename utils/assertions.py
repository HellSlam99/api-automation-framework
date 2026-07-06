class Assert:

    @staticmethod
    def status_code(response, expected):

        assert response.status_code == expected, (
            f"Expected Status Code: {expected}, "
            f"Actual: {response.status_code}\n"
            f"Response: {response.text}"
        )

    @staticmethod
    def response_time(response, max_ms):

        elapsed = response.elapsed.total_seconds() * 1000

        assert elapsed <= max_ms, (
            f"Response took {elapsed:.2f} ms "
            f"(Expected <= {max_ms} ms)"
        )

    @staticmethod
    def key_exists(response, key):

        body = response.json()

        assert key in body, (
            f"Key '{key}' not found in response"
        )