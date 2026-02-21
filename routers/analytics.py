from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import get_db
import models

router = APIRouter(prefix="/analytics", tags=["analytics"])


# Total count
@router.get("/count")
def count_quotes(db: Session = Depends(get_db)):
    total = db.query(models.Quote).count()
    return {"total_quotes": total}


# Quotes per book
@router.get("/quotes-per-book")
def quotes_per_book(db: Session = Depends(get_db)):
    results = (
        db.query(models.Book.title, func.count(models.Quote.id).label("quote_count"))
        .join(models.Quote, models.Quote.book_id == models.Book.id)
        .group_by(models.Book.title)
        .order_by(func.count(models.Quote.id).desc())
        .all()
    )
    return [{"book": r.title, "quotes": r.quote_count} for r in results]


# Quotes per user
@router.get("/quotes-per-user")
def quotes_per_user(db: Session = Depends(get_db)):
    results = (
        db.query(models.User.username, func.count(models.Quote.id).label("quote_count"))
        .join(models.Quote, models.Quote.user_id == models.User.id)
        .group_by(models.User.username)
        .order_by(func.count(models.Quote.id).desc())
        .all()
    )
    return [{"user": r.username, "quotes": r.quote_count} for r in results]