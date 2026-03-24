from sqlalchemy import Column,Integer,String,Date,ForeignKey
from sqlalchemy.orm import relationship
from App.database import Base

class PurchaseHistory(Base):
    __tablename__ ="purchase_history"
    id = Column(Integer,primary_key=True,index=True)
    user_id = Column(Integer,ForeignKey("users.id"),nullable=False)
    item_id = Column(Integer,ForeignKey("shopping_items.item_id"),nullable=True)
    quantity= Column(Integer,default=1)
    purchase_date= Column(Date,nullable=False)

    user = relationship("User", back_populates="purchases")
    item = relationship("ShoppingItemDB", back_populates="purchases")