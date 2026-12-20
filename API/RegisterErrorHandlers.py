import logging
from typing import Any, Optional

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from Models.MyError import AppError

logger = logging.getLogger("Error.logging")


def error_payload(status_code: int, code: str, message: str, details: Any = None) -> JSONResponse:
    body = {"error": {"code": code, "message": message}}
    if details is not None:
        body["error"]["details"] = details
    return JSONResponse(status_code=status_code, content=body)


def app_error_response(exc: AppError) -> JSONResponse:
    """Also usable from middleware, where exception handlers do not apply."""
    return error_payload(exc.status_code, exc.error_code, exc.message, exc.details)


def RegisterErrorHandlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def handle_app_error(request: Request, exc: AppError):
        # 5xx: our / infrastructure problem -> log with traceback; 4xx: caller's problem -> warning
        if exc.status_code >= 500:
            logger.error("%s %s -> %s: %s", request.method, request.url.path,
                         exc.error_code, exc.message, exc_info=exc)
        else:
            logger.warning("%s %s -> %s: %s", request.method, request.url.path,
                           exc.error_code, exc.message)
        return app_error_response(exc)

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(request: Request, exc: RequestValidationError):
        details = [
            {"field": ".".join(str(p) for p in e["loc"]), "problem": e["msg"]}
            for e in exc.errors()
        ]
        logger.warning("%s %s -> validation_error: %s", request.method, request.url.path, details)
        return error_payload(422, "validation_error", "Request validation failed", details)

    @app.exception_handler(StarletteHTTPException)
    async def handle_http_exception(request: Request, exc: StarletteHTTPException):
        return error_payload(exc.status_code, "http_error", str(exc.detail))

    @app.exception_handler(Exception)
    async def handle_unexpected(request: Request, exc: Exception):
        logger.exception("Unhandled error on %s %s", request.method, request.url.path)
        # never leak internals to the client
        return error_payload(500, "internal_error", "Internal server error")
