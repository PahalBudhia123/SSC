from sqlalchemy.orm import Session
from App.models.auto_assign_category import CategoryTable
from App.utils.ai_category import categorize_item_gemini
def get_or_create_category(item_name:str,db:Session)->str:
    item = db.query(CategoryTable).filter(CategoryTable.name.ilike(f"%{item_name}%")).first()
    if item:
        return item.category
    
    Category = categorize_item_gemini(item_name)
    new_entry = CategoryTable(name=item_name,category=Category)  
    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)

    return Category