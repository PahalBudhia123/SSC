from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from App.dependency import get_db 
from App.services import user_service as user
from App.models.userdetails import UserCreate
from fastapi.security import OAuth2PasswordRequestForm
router = APIRouter()

@router.post("/signup")
def signup(user_data:UserCreate,db:Session=Depends(get_db)):
    existing_user=user.get_user_by_email(db,user_data.email)
    if existing_user:
        return HTTPException(status_code=400,detail="Email already registered")
    Newuser=user.create_user(db,user_data.email,user_data.password)
    return {"SignIn Successfull"}

"""
@router.post("/login")
def login(email:str,password:str,db:Session=Depends(get_db) ):
    auth_data= user.authenticate_User(db,email,password)
    if not auth_data:
        return HTTPException(status_code=400,detail="Invalid Credentials")
    return auth_data
"""
@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    print("Username received:", form_data.username)
    print("Password received:", form_data.password)
    auth_data = user.authenticate_User(
        db,
        form_data.username,
        form_data.password
    )

    if not auth_data:
        raise HTTPException(status_code=400, detail="Invalid Credentials")

    return {
        "access_token": auth_data["access_token"],
        "token_type": "bearer"
    }