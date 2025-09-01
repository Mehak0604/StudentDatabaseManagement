from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import DB_URL
from model import Base

engine = create_engine(DB_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

def init_db():
    Base.metadata.create_all(engine)

def get_session():
    return SessionLocal()
