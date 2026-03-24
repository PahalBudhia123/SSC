from sqlalchemy.orm import Session
from App.models.purchaseHistory import PurchaseHistory
from App.models.shopping_db import ShoppingItemDB
from datetime import timedelta
from App.utils.oauth2 import get_current_user
from fastapi import Depends
from App.dependency import get_db

def update_frequencies_for_user(item_name:str,current_user = Depends(get_current_user),db=Depends(get_db),lookback_n: int=6):
    item = db.query(ShoppingItemDB).filter(ShoppingItemDB.item_name == item_name)
    if not item:
        return 
    item_id = item_id
    
    rows = db.query(PurchaseHistory).filter(
        PurchaseHistory.user_id==current_user.id,
        PurchaseHistory.item_id==item_id
        ).order_by(PurchaseHistory.purchase_date.desc()).limit(lookback_n).all()
    
    if(len(rows)<2):
        return
    
    dates = [r.purchase_date for r in rows]
    gaps=[]
    for i in range(len(dates)-2):
        dt = (dates[i]-dates[i+1]).days()
        if(dt>=0):
            gaps.append(dt)
    
    avg_gaps= sum(gaps)/len(gaps)
    freq = "weekly" if avg_gaps<=10 else "monthly"
    db.query(ShoppingItemDB).filter(ShoppingItemDB.item_id==item_id).update({"frequency":freq})
    db.commit()
    db.refresh(item)

