from fastapi import FastAPI, Response, Request
import jwt
from jwt import ExpiredSignatureError, InvalidSignatureError, InvalidTokenError
from Service.UsersService import getUserById
from Models.CurrenrUser import CurrentUser
from Models.MyError import AccessError,AuthenticationError
from environment import ALGORITHM, SECRET_KEY, NumberPermit


async def authority(request:Request,call_next):

    if request.url.path=='/login':
        response=await  call_next(request)
        return response
    token=request.cookies.get('Authorization')
    if not token:
         Response(status_code=403, content='please connect')
         raise AuthenticationError
    user_id=verify_token(token)
    if user_id=='Invalid token' or user_id=='Token expired' or user_id=='Bad signature':
        Response(status_code=403, content='Please try connect again')
        raise AuthenticationError
    response = await call_next(request)
    return response


def verify_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except ExpiredSignatureError:
        return "Token expired"
    except InvalidSignatureError:
        return "Bad signature"
    except InvalidTokenError:
        return "Invalid token"


def autho(permit:int):
    def HasPermit(request:Request):
        token = request.cookies.get('Authorization')
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        id = payload["id"]
        user = getUserById(id)
        user_permit = user.permit
        if NumberPermit[user_permit]<=permit:
            return CurrentUser(id=id,permit=user_permit)
        else:
            raise AccessError
    return HasPermit


