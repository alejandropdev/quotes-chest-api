from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from database import get_db
import models, schemas

router = APIRouter(prefix="/analytics", tags=["analytics"])