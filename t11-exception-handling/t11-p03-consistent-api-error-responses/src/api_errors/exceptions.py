class AppError(Exception):
    status_code = 500
    error_code = "INTERNAL"
    message = "Internal server error"


class UserNotFound(AppError):
    status_code = 404
    error_code = "USER_NOT_FOUND"

    def __init__(self, user_id: int) -> None:
        self.user_id = user_id
        self.message = f"User {user_id} not found"
        super().__init__(self.message)


class ServiceUnavailable(AppError):
    status_code = 503
    error_code = "SERVICE_UNAVAILABLE"

    def __init__(self, service: str) -> None:
        self.service = service
        self.message = f"{service} is unavailable"
        super().__init__(self.message)
