# from App.database import SessionLocal
# from App.models.shopping_db import ShoppingItemDB
from sqlalchemy.orm import Session
from App.models.shopping_db import ShoppingItemDB
from App.models.shopping import ShoppingItem
from App.models.purchaseHistory import PurchaseHistory
from datetime import date
from App.utils.oauth2 import get_current_user

def get_items(db:Session):
    return db.query(ShoppingItemDB).all()


"""    
def add_items(db:Session ,item:ShoppingItem,user_id : int):
    db_item = ShoppingItemDB(
        name = item.name,
        notes = item.notes,
        quantity = item.quantity,
        last_purchased=date.today(),
        user_id = user_id
    )
    db.add(db_item)
    db.commit() # its like cntsl+S of databases
    db.refresh(db_item) # it is for updating all the latest values from database to python object
    #return db_item

    purchase = PurchaseHistory(
        user_id=user_id,
        #item_id=item.id,
        quantity=item.quantity,
        purchase_date=date.today()

    )
    db.add(purchase)
    db.commit()
    db.refresh(purchase)

    return{
       "message": "Item added and purchse recorded",
       "item":item,
       "purchase_id":purchase.id
    }
"""
def add_items(db: Session, item: ShoppingItem, user_id: int):

    # 1️⃣ Check if item already exists for this user
    existing_item = db.query(ShoppingItemDB).filter(
        ShoppingItemDB.name == item.name,
        ShoppingItemDB.user_id == user_id
    ).first()

    if existing_item:
        db_item = existing_item
    else:
        db_item = ShoppingItemDB(
            name=item.name,
            notes=item.notes,
            quantity=item.quantity,
            last_purchased=date.today(),
            user_id=user_id
        )
        db.add(db_item)
        db.flush()   # generate item_id

    # 2️⃣ Create purchase history record
    purchase = PurchaseHistory(
        user_id=user_id,
        item_id=db_item.item_id,
        quantity=item.quantity,
        purchase_date=date.today()
    )

    db.add(purchase)

    
    db_item.last_purchased = date.today()

    db.commit()

    db.refresh(db_item)
    db.refresh(purchase)

    return {
        "message": "Purchase recorded successfully",
        "item_id": db_item.item_id,
        "purchase_id": purchase.id
    }        

def update_items(db:Session, item_id: int, updated_item : ShoppingItem):
    db_item = db.query(ShoppingItemDB).filter(ShoppingItemDB.id == item_id ).first()
    if not db_item:
      return None
    db_item.name=updated_item.name
    db_item.quantity = updated_item.quantity
    db_item.notes=updated_item.notes
    db.commit()
    db.refresh(db_item)
    return db_item
     
def delete_item(db:Session ,item_id:int):
    db_item = db.query(ShoppingItemDB).filter(ShoppingItemDB.id == item_id ).first()
    if not db_item:
      return None
    db.delete(db_item)
    db.commit()
    return db_item