from fastapi import APIRouter,Query,Depends
from sqlalchemy.orm import Session
from App.dependency import get_db
from App.services.category_service import get_or_create_category

router= APIRouter()

@router.get("/categorize/{item_name}")
def categorizeitaem(item_name:str,db:Session=Depends(get_db)):
    category = get_or_create_category(item_name,db)
    return {"item": item_name, "category": category}
