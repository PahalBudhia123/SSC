from sqlalchemy.orm import Session
from App.models.userdetails import User
from App.utils.hashingpass import verify_password,hash_password
import logging
from App.utils.jwt_token import create_access_token

logger = logging.getLogger(__name__)

def create_user(db:Session,email:str,password:str):
    logger.info("Password being hashed: %r",password)
    hashed_pw = hash_password(password)
    user= User(email=email,hashed_password=hashed_pw)
    db.add(user)
    db.commit()
    db.refresh(user)

def get_user_by_email(db:Session,email:str):
    return db.query(User).filter(User.email==email).first()

def authenticate_User(db:Session, email:str,password:str):
    user = get_user_by_email(db,email)
    print("User from DB: ",user)
    print("Entered password: ",password)

    if user:
        print("Stored hash: ",user.hashed_password)
        print("Verification result: ",verify_password(password,user.hashed_password))

    if not user or not verify_password(password,user.hashed_password):
        return None
    token = create_access_token({"sub":user.email})
    return {"access_token":token,"token_type":"bearer","user":user}