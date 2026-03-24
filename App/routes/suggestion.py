from fastapi import APIRouter,Query,Depends
from sqlalchemy.orm import Session
from typing import List
from App.dependency import get_db
from App.models.shopping_db import ShoppingItemDB
from App.models.shopping import ShoppingItem

router = APIRouter()
@router.get("/suggest-items/",response_model=List[ShoppingItem])
def suggest_items(query: str = Query(...,min_length=1),db :Session = Depends(get_db)):
    items = db.query(ShoppingItemDB).filter(ShoppingItemDB.name.ilike(f"{query}%")).limit(10).all()
    return items

