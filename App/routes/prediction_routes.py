from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from App.dependency import get_db
from App.services.ml_predict import predict_next_purchase
from App.utils.oauth2 import get_current_user

router = APIRouter()

@router.get("/predict_ml")
def ml_prediction(user=Depends(get_current_user) , db:Session = Depends(get_db)):
    result = predict_next_purchase(db,user.id)
    if result is None:
        return {"message:" "Not enogh Purchase history"}
    
    return result 