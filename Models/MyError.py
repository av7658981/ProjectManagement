from typing import Any, Optional


class AppError(Exception):
    status_code: int = 500
    error_code: str = "internal_error"
    default_message: str = "Internal server error"

    def __init__(self, message: Optional[str] = None, details: Any = None):
        self.message = message or self.default_message
        self.details = details
        super().__init__(self.message)


class AuthenticationError(AppError):
    status_code = 401
    error_code = "authentication_error"
    default_message = "Please log in"


class AccessError(AppError):
    status_code = 403
    error_code = "access_denied"
    default_message = "Unauthorized access"


class NotFoundError(AppError):
    status_code = 404
    error_code = "not_found"
    default_message = "Resource not found"


class DataError(AppError):
    status_code = 400
    error_code = "invalid_data"
    default_message = "Illegal details"


class ConflictError(AppError):
    status_code = 409
    error_code = "conflict"
    default_message = "The request conflicts with the current state of the data"


class BusinessRuleError(AppError):
    status_code = 422
    error_code = "business_rule_violation"
    default_message = "The operation violates a business rule"


class DatabaseError(AppError):
    status_code = 503
    error_code = "database_error"
    default_message = "The database is currently unavailable, please try again later"
