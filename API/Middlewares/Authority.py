from fastapi import FastAPI, Response, Request
import jwt
from jwt import ExpiredSignatureError, InvalidSignatureError, InvalidTokenError
from Service.UsersService import getUserById
from Models.CurrenrUser import CurrentUser
from Models.MyError import AccessError,AuthenticationError,AppError, NotFoundError
from environment import ALGORITHM, SECRET_KEY, NumberPermit
from API.RegisterErrorHandlers import app_error_response


def verify_token(token):
    try:
        return  jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except ExpiredSignatureError:
        return app_error_response(AuthenticationError("Session expired, please log in again"))
    except InvalidTokenError:  # bad signature, malformed token, ...
        return app_error_response(AuthenticationError("Invalid token, please log in again"))


async def authority(request:Request,call_next):
        if request.url.path=='/login':
            return await  call_next(request)
        token=request.cookies.get('Authorization')
        if not token:
             Response(status_code=403, content='please connect')
             return app_error_response(AuthenticationError())
        try:
            request.state.user = verify_token(token)
        except AppError as e:
            return app_error_response(e)
        return await call_next(request)



def autho(permit:int):
    def HasPermit(request:Request):
        token = request.cookies.get('Authorization')
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        try:
            user = getUserById(payload["id"])
        except NotFoundError:
            raise AuthenticationError("User no longer exists, please log in again")
        level = NumberPermit[user.permit]
        if level is None or level > permit:
            raise AccessError("You do not have permission to do this")
        return CurrentUser(id=user.id, permit=user.permit)
    return HasPermit



