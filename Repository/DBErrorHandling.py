import functools
import logging

import pyodbc
from pydantic import ValidationError as PydanticValidationError

from Models.MyError import AppError, ConflictError, DatabaseError

logger = logging.getLogger("Error.logging")


def ErrorHandling(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except AppError:
            raise
        except pyodbc.IntegrityError as e:
            logger.warning("Integrity error in %s: %s", func.__name__, e)
            raise ConflictError(
                "The operation conflicts with existing data "
                "(duplicate value or a record that is still referenced)") from e
        except (pyodbc.OperationalError, pyodbc.InterfaceError) as e:
            logger.error("Database unavailable in %s: %s", func.__name__, e)
            raise DatabaseError() from e
        except pyodbc.Error as e:
            logger.error("Database error in %s: %s", func.__name__, e)
            raise DatabaseError("A database error occurred") from e
        except PydanticValidationError as e:
            logger.error("Invalid data stored in DB (%s): %s", func.__name__, e)
            raise DatabaseError("Stored data is invalid") from e
    return wrapper