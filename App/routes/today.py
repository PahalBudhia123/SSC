from datetime import date
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from App.dependency import get_db
from App.models import User
from App.models import PurchaseHistory,ShoppingItemDB
from App.utils.oauth2 import get_current_user
from App.services.get_purchase_history import get_purchase_history
router = APIRouter()

@router.get("/today")
def get_today_purchases(db:Session = Depends(get_db),current_user:User = Depends(get_current_user)):
    today = date.today()

    purchases = db.query(PurchaseHistory.quantity,ShoppingItemDB.name).join(ShoppingItemDB,PurchaseHistory.item_id==ShoppingItemDB.item_id).filter(PurchaseHistory.user_id==current_user.id, PurchaseHistory.purchase_date==today).all()

    return [
    {
        "name": p.name,
        "quantity": p.quantity
    }
    for p in purchases
]

@router.get("/history")
def get_history(db:Session = Depends(get_db),current_user:User = Depends(get_current_user)):
    #purchases= db.query(PurchaseHistory).filter(PurchaseHistory.user_id==current_user.id).order_by(PurchaseHistory.purchase_date).all()
    purchases = get_purchase_history(db,current_user)
    return [
    {
        "name": row.name,
        "quantity": row.quantity,
        "purchase_date": row.purchase_date
    }
    for row in purchases
]