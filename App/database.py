from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATBASE_URL = "postgresql+psycopg2://shopping_user:Pahal%40456@localhost:5432/shopping_db"
engine = create_engine(DATBASE_URL)

SessionLocal = sessionmaker(autocommit =False ,autoflush=False,bind=engine)

Base = declarative_base()

