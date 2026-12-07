import logging

from api_errors import ServiceUnavailable, UserNotFound, to_response

logging.basicConfig(level=logging.ERROR)


def get_orders() -> None:
    try:
        raise TimeoutError("Database connection timed out")
    except TimeoutError as error:
        raise ServiceUnavailable("orders") from error


print(to_response(UserNotFound(42)))

try:
    get_orders()
except ServiceUnavailable as error:
    print(to_response(error))

print(to_response(ValueError("db password is x")))
