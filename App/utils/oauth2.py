from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from App.services.user_service import get_user_by_email
from App.dependency import get_db
from sqlalchemy.orm import Session
from jose import JWTError,jwt
from App.utils.jwt_token import SECRET_KEY,ALGORITHM
#oauth2_scheme is a variable holding a callable object.

#FastAPI’s Depends() knows how to call it automatically.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="user/login")

def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
    credentials_exception= HTTPException(
        status_code= status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate":"Bearer"}
    )
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        email:str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = get_user_by_email(db,email=email)
    if user is None:
        raise credentials_exception
    return user
        