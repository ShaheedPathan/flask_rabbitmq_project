from sqlalchemy import Column, Integer, String
from database import Base

class Item(Base):

    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)

    item = Column(String(20))

    status = Column(String(20))