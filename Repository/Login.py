from Models.User import User
from environment import conn_str,ALGORITHM,SECRET_KEY
import pyodbc
import bcrypt
from fastapi import APIRouter,Response, Request
from datetime import timedelta, datetime
import jwt
import logging
from DTOs.ModelIn.UserIn import UserIn,UserInConnection
from Models.MyError import AuthenticationError
from Repository.DBErrorHandling import ErrorHandling

logging.basicConfig(filename='Error.logging', level=logging.INFO)
logger = logging.getLogger(__name__)


@ErrorHandling
def login(response:Response,user:UserInConnection):
    correntUser=None
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Users WHERE username = ?", (user.username,))
            for row in cursor.fetchall():
                correntUser = (User(id=row.Id, name=row.name, username=row.username, password=row.password, permit=row.permit))
            if correntUser == None:
                logger.warning("Login failed: unknown username")
                raise AuthenticationError("Incorrect username or password")
    if bcrypt.checkpw(user.password.encode('utf-8'), correntUser.password.encode('utf-8')):
        user_data = {'id': correntUser.id ,"permit":correntUser.permit}
        expire_delta = timedelta(minutes=60)
        token = create_token(data=user_data, expires_delta=expire_delta)
        response.set_cookie(key='Authorization', value=token, httponly=True, secure=True, samesite='strict')
        return 'login successfully'
    else:
        logger.info("Incorrect password")
        response.status_code = 403
        return {"message": "Incorrect password"}

@ErrorHandling
def create_token(data:dict,expires_delta:timedelta=None):
    to_encode=data.copy()
    if expires_delta:
        expire=datetime.utcnow()+expires_delta
    else:
        expire=datetime.utcnow()+timedelta(minutes=30)
    to_encode.update({'expire':expire.isoformat()})
    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt