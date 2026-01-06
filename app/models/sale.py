from sqlalchemy import Column, Integer, Float, ForeignKey
from app.core.database import Base

class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id"))
    quantity = Column(Integer)
    total_price = Column(Float)