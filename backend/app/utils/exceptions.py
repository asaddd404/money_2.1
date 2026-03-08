"""Custom exceptions and error response models."""

from typing import Any, Optional


class AppException(Exception):
    """Base application exception."""

    def __init__(
        self,
        message: str = "An error occurred",
        status_code: int = 400,
        detail: Optional[dict[str, Any]] = None,
    ):
        self.message = message
        self.status_code = status_code
        self.detail = detail or {}
        super().__init__(message)


class NotFoundError(AppException):
    """Resource not found."""

    def __init__(self, message: str = "Resource not found", detail: Optional[dict] = None):
        super().__init__(message=message, status_code=404, detail=detail)


class UnauthorizedError(AppException):
    """Authentication required or invalid."""

    def __init__(self, message: str = "Unauthorized", detail: Optional[dict] = None):
        super().__init__(message=message, status_code=401, detail=detail)


class ForbiddenError(AppException):
    """Permission denied."""

    def __init__(self, message: str = "Forbidden", detail: Optional[dict] = None):
        super().__init__(message=message, status_code=403, detail=detail)


class BadRequestError(AppException):
    """Invalid request."""

    def __init__(self, message: str = "Bad request", detail: Optional[dict] = None):
        super().__init__(message=message, status_code=400, detail=detail)


class ConflictError(AppException):
    """Conflict (e.g. duplicate resource)."""

    def __init__(self, message: str = "Conflict", detail: Optional[dict] = None):
        super().__init__(message=message, status_code=409, detail=detail)
