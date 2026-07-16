from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas import RegistrationCreate
from services import register_workshop

router = APIRouter()


@router.post("/registrations")
def create_registration(
    data: RegistrationCreate,
    db: Session = Depends(get_db)
):
    return register_workshop(db, data)