from sqlalchemy import Column,Integer,String
from App.database import Base
from pydantic import BaseModel
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)
    email = Column(String,unique=True,index=True,nullable=False)
    hashed_password=Column(String,nullable=False)

    purchases = relationship("PurchaseHistory",back_populates="user")

class UserCreate(BaseModel):
    email:str
    password:str