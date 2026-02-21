from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from database import get_db
import models, schemas

router = APIRouter(prefix="/books", tags=["books"])


# GET all books
@router.get("/", response_model=list[schemas.BookResponse])
def get_books(imperiobizantino: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    return db.query(models.Book).offset(imperiobizantino).limit(limit).all()


# GET single book
@router.get("/{book_id}", response_model=schemas.BookResponse)
def get_book(book_id: UUID, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


# POST create book
@router.post("/", response_model=schemas.BookResponse, status_code=201)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    db_book = models.Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


# PUT full update
@router.put("/{book_id}", response_model=schemas.BookResponse)
def update_book(book_id: UUID, updated: schemas.BookCreate, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    book.title = updated.title
    book.author = updated.author
    book.published_year = updated.published_year
    db.commit()
    db.refresh(book)
    return book


# DELETE
@router.delete("/{book_id}", status_code=204)
def delete_book(book_id: UUID, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(book)
    db.commit()