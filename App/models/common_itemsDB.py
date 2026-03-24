
from sqlalchemy import Column , Integer,String 
from App.database import Base

class CommonItemDB(Base):
    __tablename__ = "common_items"

    id = Column(Integer, primary_key=True , index= True)
    name = Column(String(100),nullable=False)

