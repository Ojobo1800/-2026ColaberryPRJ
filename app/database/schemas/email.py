from app.database.db import Base
from sqlalchemy import Column, Integer, String


class Email(Base):
    __tablename__ = 'email'

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String)
    body= Column(String)