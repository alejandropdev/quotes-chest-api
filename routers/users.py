from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from database import get_db
import models, schemas

router = APIRouter(prefix="/users", tags=["Usuarios"])

# CRUD - Create Read(list, detail) Update Delete

# Traernos todos los usuarios
@router.get('/', response_model=list[schemas.UserResponse])
def get_users(page: int=0, limit: int=20, db: Session = Depends(get_db)):
    return db.query(models.User).offset(page).limit(limit).all()

# Traer un solo usuario
@router.get('/{user_id}', response_model=schemas.UserResponse)
def get_user(user_id: UUID, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="No existe ningun usuario con ese id")
    
    return user

@router.post('/', response_model=schemas.UserResponse, status_code=201)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh
    return db_user

@router.delete('/{user_id}', status_code=204)
def delete_user(user_id: UUID, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="No existe ningun usuario con ese id")
    
    db.delete(user)
    db.commit()
