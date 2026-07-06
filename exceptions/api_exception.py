class APIException(Exception):
    pass


class AuthenticationException(APIException):
    pass


class ServerException(APIException):
    pass


class ClientException(APIException):
    pass