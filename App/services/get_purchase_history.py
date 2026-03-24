from sqlalchemy.orm import Session
from fastapi import Depends
from App.dependency import get_db
from App.utils.oauth2 import get_current_user
from App.models import PurchaseHistory,ShoppingItemDB

def get_purchase_history(db: Session = Depends(get_db),current_user=Depends(get_current_user)):
    result= db.query(
        PurchaseHistory.quantity,
        PurchaseHistory.purchase_date,
        ShoppingItemDB.name

    ).join(
        ShoppingItemDB,
        PurchaseHistory.item_id==ShoppingItemDB.item_id
    ).filter(
        PurchaseHistory.user_id == current_user.id
    ).order_by(
        PurchaseHistory.purchase_date.desc()
    ).all()

    return result