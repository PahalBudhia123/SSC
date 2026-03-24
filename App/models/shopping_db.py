from sqlalchemy import Column , Integer,String ,Float,Date,ForeignKey
from App.database import Base
from sqlalchemy.orm import relationship

class ShoppingItemDB(Base):
    __tablename__= "shopping_items"

    item_id = Column(Integer,primary_key=True , index = True)
    name = Column(String , nullable=False,index=True)
    notes = Column(String,nullable =True)
    quantity =Column(Integer,nullable=False)
    category = Column(String,nullable=False,default="uncategorized")
    frequency= Column(String,nullable=True)
    last_purchased= Column(Date,nullable=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    purchases = relationship("PurchaseHistory",back_populates="item")