from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from database import get_db
import models, schemas

router = APIRouter(prefix="/quotes", tags=["quotes"])

@router.get("/", response_model=list[schemas.QuoteResponse])
def get_quotes(
    skip: int = 0,
    limit: int = 10,
    user_id: UUID | None = None,
    book_id: UUID | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Quote)

    if user_id:
        query = query.filter(models.Quote.user_id == user_id)
    if book_id:
        query = query.filter(models.Quote.book_id == book_id)

    quotes = query.offset(skip).limit(limit).all()

    for quote in quotes:
        if quote.book:
            quote.book_title = quote.book.title

    return quotes


@router.get("/{quote_id}", response_model=schemas.QuoteResponse)
def get_quote(quote_id: UUID, db: Session = Depends(get_db)):
    quote = db.query(models.Quote).filter(models.Quote.id == quote_id).first()
    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")
    return quote


@router.get("/{quote_id}", response_model=schemas.QuoteResponse)
def get_quote(quote_id: UUID, db: Session = Depends(get_db)):
    quote = db.query(models.Quote).filter(models.Quote.id == quote_id).first()
    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")
    return quote


@router.post("/", response_model=schemas.QuoteResponse, status_code=201)
def create_quote(quote: schemas.QuoteCreate, db: Session = Depends(get_db)):
    db_quote = models.Quote(**quote.model_dump())
    db.add(db_quote)
    db.commit()
    db.refresh(db_quote)
    return db_quote


@router.put("/{quote_id}", response_model=schemas.QuoteResponse)
def update_quote(quote_id: UUID, updated: schemas.QuoteCreate, db: Session = Depends(get_db)):
    quote = db.query(models.Quote).filter(models.Quote.id == quote_id).first()
    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")

    quote.content = updated.content
    quote.user_id = updated.user_id
    quote.book_id = updated.book_id

    db.commit()
    db.refresh(quote)
    return quote


@router.patch("/{quote_id}", response_model=schemas.QuoteResponse)
def patch_quote(quote_id: UUID, data: dict, db: Session = Depends(get_db)):
    quote = db.query(models.Quote).filter(models.Quote.id == quote_id).first()
    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")

    for key, value in data.items():
        if hasattr(quote, key):
            setattr(quote, key, value)

    db.commit()
    db.refresh(quote)
    return quote

@router.delete("/{quote_id}", status_code=204)
def delete_quote(quote_id: UUID, db: Session = Depends(get_db)):
    quote = db.query(models.Quote).filter(models.Quote.id == quote_id).first()
    if not quote:
        raise HTTPException(status_code=404, detail="Quote not found")
    db.delete(quote)
    db.commit()