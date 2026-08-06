from fastapi import HTTPException
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.book_model import BookModel
from app.schemas.book_schema import BookCreate


def create_book(db: Session, book: BookCreate):
    new_book = BookModel(**book.model_dump())

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book


def get_books(db: Session):
    return db.query(BookModel).all()


def get_book_by_id(db: Session, book_id: int):
    book = db.query(BookModel).filter(BookModel.id == book_id).first()

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    return book


def update_book(db: Session, book_id: int, book: BookCreate):
    old_book = db.query(BookModel).filter(BookModel.id == book_id).first()

    if not old_book:
        raise HTTPException(status_code=404, detail="Book not found")

    for key, value in book.model_dump().items():
        setattr(old_book, key, value)

    db.commit()
    db.refresh(old_book)

    return old_book


def delete_book(db: Session, book_id: int):
    book = db.query(BookModel).filter(BookModel.id == book_id).first()

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    db.delete(book)
    db.commit()

    return {"message": "Delete successfully"}


def search_books(db: Session, query: str):
    return (
        db.query(BookModel)
        .filter(
            or_(
                BookModel.title.ilike(f"%{query}%"),
                BookModel.author.ilike(f"%{query}%"),
                BookModel.category.ilike(f"%{query}%")
            )
        )
        .all()
    )


def borrow_warning(db: Session, threshold: int):
    return (
        db.query(BookModel)
        .filter(BookModel.available_quantity <= threshold)
        .all()
    )


def top_borrowed(db: Session, limit: int):
    return (
        db.query(BookModel)
        .order_by(BookModel.borrow_count.desc())
        .limit(limit)
        .all()
    )