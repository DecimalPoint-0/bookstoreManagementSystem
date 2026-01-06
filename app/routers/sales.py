from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.book import Book
from app.models.sale import Sale
from app.schemas import SaleCreate

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def sell_book(sale: SaleCreate, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == sale.book_id).first()
    if not book or book.quantity < sale.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    book.quantity -= sale.quantity
    total = sale.quantity * book.price
    record = Sale(book_id=book.id, quantity=sale.quantity, total_price=total)
    db.add(record)
    db.commit()
    return {"message": "Sale recorded", "total": total}