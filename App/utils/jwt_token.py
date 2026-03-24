from datetime import datetime ,timedelta
import jwt
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY =os.getenv("SECRET_KEY")
ALGORITHM =os.getenv("ALGORITHM")

def create_access_token(data:dict,expires_delta:timedelta=timedelta(days=1)):
    to_encode=data.copy()
    expire = datetime.utcnow()+expires_delta
    to_encode.update({"exp":expire,})
    encoded_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt

def decode_token(token:str):
    try:
        #decode does many things it decodes the token 
        #into payload header and signature then again calculate the
        #signature and compares with old one if correct
        #then return the payload and it aalso checks the exp time
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:#its the name of error 
        return None
    except jwt.PyJWTError:
        return None