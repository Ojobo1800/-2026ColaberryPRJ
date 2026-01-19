from app.database.db import Base, engine
from app.database import schemas

Base.metadata.create_all(engine, checkfirst=True)