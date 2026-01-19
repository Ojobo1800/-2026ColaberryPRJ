
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session, DeclarativeBase

from ..config import SQLALCHEMY_DATABASE_URL

class Base(DeclarativeBase):
    pass

# Initialize SQLAlchemy
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args= {
        "check_same_thread": False
    }
)

SessionLocal = sessionmaker(bind=engine, autoflush=False)

def get_db():
    db =  SessionLocal()
    try:
        yield db
    finally:
        db.close()