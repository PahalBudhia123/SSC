from sqlalchemy.orm import Session
from fastapi import Depends
from App.dependency import get_db
from App.utils.oauth2 import get_current_user
from datetime import timedelta,datetime
from App.models.shopping_db import ShoppingItemDB
from App.models.purchaseHistory import PurchaseHistory
from App.services.ml_pipeline import load_model,predict_next_gap


def predict_next_purchase(db:Session=Depends(get_db),user_id:int=Depends(get_current_user)):
    print("Function called")
    pipeline = load_model()
    items = db.query(ShoppingItemDB).filter(ShoppingItemDB.user_id==user_id).all()
    result=[]

    print("Total items : ",len(items))
    for item in items:
        history = (
            db.query(PurchaseHistory).filter(PurchaseHistory.item_id==item.item_id,PurchaseHistory.user_id==user_id)
            .order_by(PurchaseHistory.purchase_date).all()
        )
       
        print("Each item history: ",len(history))
        if len(history)<4:
            continue
        
        dates =[h.purchase_date for h in history]
        unique_dates = sorted(list(set(dates)))
        if(len(unique_dates)<4):
            return None
        
        gaps = [(unique_dates[i] - unique_dates[i-1]).days for i in range(1,len(unique_dates))]
            
        last_date = unique_dates[-1]
        row_dict={
                "item_id":item.item_id,
                "month":last_date.month,
                "day_of_week":dates[-1].weekday(),
                "prev_gap1":gaps[-1],
                "prev_gap2":gaps[-2],
                "prev_gap3":gaps[-3],
                "quantity":history[-1].quantity,
                "user_history_len":len(dates),
                

                }
        predicted_days = predict_next_gap(pipeline,row_dict)

        next_date= unique_dates[-1]+timedelta(days=predicted_days)
        next_date = next_date.date() if hasattr(next_date, "date") else next_date

        today = datetime.today().date()

        if next_date<today:
            days_passed = (today - last_date).days

            if predicted_days>0:
                cycles = days_passed//predicted_days+1
                next_date=last_date+timedelta(days=cycles*predicted_days)

        days_remaining =(next_date-today).days
        if(days_remaining<=0):
                days_remaining=0
        result.append( {
            "item_name":item.name,
            "predicted_days":days_remaining,
            "next_date":next_date
        })

    return result