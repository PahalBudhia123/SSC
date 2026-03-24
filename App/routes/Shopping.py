# APIRouter is a tool in fastAPI to organize my endpoints
from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session
from App.models.shopping import ShoppingItem
from App.services import shopping_db_service as shopping_service
from App.dependency import get_db
from App.utils.oauth2 import get_current_user
router = APIRouter()

@router.get("/items")
def read_items(db:Session = Depends(get_db)):
    return shopping_service.get_items(db)

@router.post("/items")
def create_items(item:ShoppingItem ,db:Session = Depends(get_db),current_user = Depends(get_current_user)):
    return shopping_service.add_items(db,item,current_user.id)

@router.put("/items/{item_id}")
def update_item(item_id: int, item: ShoppingItem, db: Session = Depends(get_db)):
    updated = shopping_service.update_items(db,item_id,item)
    if not updated:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated

@router.delete("/items/{item_id}")
def delete_item(item_id:int ,db:Session = Depends(get_db)):
    deleted = shopping_service.delete_item(item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Item not found")
    return deleted


"""
# response_model tells FastAPi what my function will return 
@router.get("/items", response_model=list[ShoppingItem])
def read_items():
    return shopping_service.get_items()

@router.post("/items",response_model=ShoppingItem)
def create_item(item:ShoppingItem):
    return  shopping_service.add_items(item)
 
@router.put("/items/{item_id}",response_model=ShoppingItem)
def update_item(item_id:int , item:ShoppingItem):
    updated = shopping_service.update_item(item_id,item)
# whatever in the detail the response JSON will have that error message
    if not updated :
         raise HTTPException(status_code=404 ,detail="Item not found")
    
    return updated
    

@router.delete("/items/{item_id}",response_model=ShoppingItem)
def delete_item(item_id:int):
    deleted = shopping_service.delete_item(item_id)
# whatever in the detail the response JSON will have that error message
    if not deleted :
         raise HTTPException(status_code=404 ,detail="Item not found")
    return deleted
"""