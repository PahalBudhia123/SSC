from pydantic import BaseModel

class CommonItem(BaseModel):
    name: str

    class Config:
        orm_mode = True  # allows SQLAlchemy objects to be converted automatically
