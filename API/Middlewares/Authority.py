from fastapi import FastAPI, Response, Request
import jwt
from jwt import ExpiredSignatureError, InvalidSignatureError, InvalidTokenError
from API.UsersAPI import getUserById
from Models.MyError import MyError
from environment import ALGORITHM,SECRET_KEY,per


async def authority(request:Request,call_next):

    if request.url.path=='/login':
        response=await  call_next(request)
        return response
    token=request.cookies.get('Authorization')
    if not token:
         Response(status_code=403, content='please connect')
         raise MyError("please connect")
    user_id=verify_token(token)
    if user_id=='Invalid token' or user_id=='Token expired' or user_id=='Bad signature':
        Response(status_code=403, content='Please try connect again')
        raise MyError("Please try connect again")
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    request.state.user = payload
    request.state.user_id=user_id
    permit= autho(request,token)
    if permit:
        response=await call_next(request)
        return response
    else:
        # Response(status_code=403,context={"error":"an get access","message":str(MyError("Unauthorized access"))})
        Response(status_code=403, content='Unauthorized access')
        raise MyError("Unauthorized access")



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


def autho(request:Request,token):
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    id=payload["id"]
    user= getUserById(id)
    permit=user.permit
    path=request.url.path
    method=request.method
    for i in per[permit]:
        if i["path"]==path or i["path"].startswith(path):
            if i["method"]=="ALL" or i["method"]==method:
                return True
    return False