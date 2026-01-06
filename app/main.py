from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import auth, books, sales

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bookstore Management System")

app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(books.router, prefix="/books", tags=["Books"])
app.include_router(sales.router, prefix="/sales", tags=["Sales"])

@app.get("/")
def root():
    return {"message": "Bookstore Management System API"}