from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from datetime import timedelta,date
from App.dependency import get_db
from App.utils.oauth2 import get_current_user
from App.models.shopping_db import ShoppingItemDB

router = APIRouter()
@router.get("/weekly")
def auto_weekly(db:Session=Depends(get_db),current_user = Depends(get_current_user)):
    items = db.query(ShoppingItemDB).filter((ShoppingItemDB.name!=None)& (ShoppingItemDB.frequency=='weekly')).all()
    return[{"name":"i.name" for i in items}]

@router.get("/monthly")
def auto_monthly(db:Session=Depends(get_db),current_user = Depends(get_current_user)):
    items = db.query(ShoppingItemDB).filter((ShoppingItemDB.name!=None)& (ShoppingItemDB.frequency=='monthly')).all()
    return[{"name":i.name for i in items}]

@router.get("/predict")
def predict_next(db:Session=Depends(get_db)):
    items = db.query(ShoppingItemDB).filter((ShoppingItemDB.frequency!=None)&(ShoppingItemDB.last_purchased!=None)).all()
    result=[]
    for i in items:
        if(i.frequency=='weekly'):
            next_date=i.last_purchased+timedelta(days=7)
        else:
            next_date=i.last_purchased+timedelta(days=30)

        result.append({"name":i.name,"next_purchase":next_date})
    return result