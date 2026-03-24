import pandas as pd
from sqlalchemy.orm import Session
from App.models.purchaseHistory import PurchaseHistory
from App.models.shopping_db import ShoppingItemDB
# This function converts purchase history table into ml  training data
def build_training_dataframe(db:Session):
    all_items = db.query(ShoppingItemDB).all()
    rows=[]

    for item in all_items:
        history = db.query(PurchaseHistory).filter(PurchaseHistory.item_id==item.item_id).order_by(PurchaseHistory.purchase_date).all()

        if len(history)<4:
                continue
        
        dates =[h.purchase_date for h in history]
        quantities = [h.quantity for h in history]

        gaps = [(dates[i] - dates[i-1]).days for i in range(1,len(dates))]
        for i in range(3,len(gaps)):
            prev_gaps1 = gaps[i-1]
            prev_gaps2 = gaps[i-2]
            prev_gaps3 = gaps[i-3]
            next_gap = gaps[i]

            rows.append({
                "item_id":item.item_id,
                "month":dates[i].month,
                "day_of_week":dates[i].weekday(),
                "prev_gap1":prev_gaps1,
                "prev_gap2":prev_gaps2,
                "prev_gap3":prev_gaps3,
                "quantity":quantities[i],
                "user_history_len":len(dates),
                "next_gap":next_gap
            })

    return pd.DataFrame(rows)