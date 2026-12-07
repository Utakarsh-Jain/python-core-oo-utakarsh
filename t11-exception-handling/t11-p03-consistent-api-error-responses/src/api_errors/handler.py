import logging

from api_errors.exceptions import AppError

logger = logging.getLogger(__name__)


def to_response(exc: Exception) -> tuple[int, dict[str, dict[str, str]]]:
    if isinstance(exc, AppError):
        if exc.__cause__ is not None:
            logger.error(
                "Application error caused by: %s",
                exc.__cause__,
                exc_info=(
                    type(exc.__cause__),
                    exc.__cause__,
                    exc.__cause__.__traceback__,
                ),
            )

        return exc.status_code, {
            "error": {
                "code": exc.error_code,
                "message": exc.message,
            }
        }

    logger.exception(
        "Unexpected application error",
        exc_info=(type(exc), exc, exc.__traceback__),
    )

    return 500, {
        "error": {
            "code": "INTERNAL",
            "message": "Internal server error",
        }
    }
