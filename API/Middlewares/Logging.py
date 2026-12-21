import time
from fastapi import FastAPI, Response, Request
import logging



logging.basicConfig(filename='Error.logging', level=logging.INFO ,format="%(asctime)s %(levelname)s %(name)s %(message)s")
logger = logging.getLogger("ProjectManagement.logging")


async def logging(request:Request,call_next):
    start=time.perf_counter()
    try:
        response = await  call_next(request)
    except Exception:
        end = (time.perf_counter() - start) * 1000
        logger.exception("%s %s crashed after %.0fms", request.method, request.url.path, elapsed)
        raise
    end=(time.perf_counter() - start) * 1000
    user = getattr(request.state, "user", None)
    user_id = user["id"] if user else "anonymous"

    logger.info(
            "%s %s %s %.0fms user=%s",
            request.method,
            request.url.path,
            response.status_code,
            end,
            user_id,
        )
    return response

