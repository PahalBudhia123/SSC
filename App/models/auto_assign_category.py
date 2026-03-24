"""
category_map ={
    "milk":"Groceries",
    "rice":"Groceries",
    "dal":"Groceries",
    "soap":"Household",
    "toothpaste":"Household",
    "paracetamol":"Medicines",
    "shampoo":"Household",
    
}
def auto_assign(item:str) -> str:
    item_name_lower = item.lower()
    for keyword,category in category_map.items():
        if keyword in item_name_lower:
            return category
    return "uncategorized"
    """

from sqlalchemy import Column ,Integer,String
from App.database import Base

class CategoryTable(Base):
     __tablename__ ="coomon_items"

     id=Column(Integer,primary_key=True)
     name= Column(String,nullable=False,index=True)
     category= Column(String,nullable=True,index=True)

