from datetime import datetime
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from datetime import date
from typing import List
from App.models import purchaseHistory,shopping_db
from App.dependency import get_db
from App.utils.oauth2 import get_current_user
from App.models.shopping_db import ShoppingItemDB
from pydantic import BaseModel
from App.services.category_service import get_or_create_category 

router = APIRouter()

class PurchaseItemReq(BaseModel):
    name:str
    quantity : int =1
    notes : str = None
    category : str= None
    # frequency= Column(String,nullable=True)
    # last_purchased= Column(Date,nullable=True)

class PurchaseBulkReq(BaseModel):
    items: List[PurchaseItemReq]

@router.post("/")
def record_purchase(payload:PurchaseBulkReq,current_user = Depends(get_current_user),db:Session=Depends(get_db)):
    if not payload.items:
        raise HTTPException(status_code=400, detail ="No items provided")
    
    now = datetime.utcnow()
    created_or_found_items = 0
    purchase_rows =[]

    for p in payload.items:

        item = db.query(ShoppingItemDB).filter(ShoppingItemDB.name.ilike(p.name.strip())).first()
        if not item:
         
            category = get_or_create_category(p.name,db)

            item = ShoppingItemDB(
                name = p.name.strip(),
                notes = p.notes.strip() if p.notes else None,
                quantity = p.quantity if p.quantity is  not None else  1,
                category=category,
                frequency=None,
                last_purchased= now.date(),
                user_id = current_user.id
             )
            
            db.add(item)
            db.commit()
            db.refresh(item)
            created_or_found_items+=1
        else:
            if p.notes:
                item.notes=p.notes.strip()
            if p.quantity is not None:
                item.quantity=p.quantity

            item.last_purchased=now.date()
            db.add(item)

        ph = purchaseHistory(
            user_id=current_user.id,
            item_id=item.id,
             quantity=(p.quantity if p.quantity is not None else 1),
            purchase_date=now,
        )
        db.add(ph)
        purchase_rows.append(ph)

        db.commit()
        for ph in purchase_rows:
            db.refresh(ph)
        
        return {
        "message": "Purchases recorded successfully",
        "purchases_recorded": len(purchase_rows),
        "items_created": created_or_found_items,
    }


    