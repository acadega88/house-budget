from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg://house_user:house_pass@localhost:5432/house_budget"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

def init_db():
    from app import models
    Base.metadata.create_all(bind=engine)