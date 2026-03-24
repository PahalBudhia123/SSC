from pydantic import BaseModel
from typing import Optional

class ShoppingItem(BaseModel):
    name :str
    quantity:Optional[int] =1
    notes: Optional[str]= " "
    category:Optional[str]= " "

class ShoppingItemResponse(BaseModel):
    id : int 
    name :str
    quantity:Optional[int] =1
    notes: Optional[str]= " "
    category:str
    
    class Config:
        orm_mode = True