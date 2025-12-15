from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .. import models
from ..database import get_db

router = APIRouter()

@router.get("/profile", response_model=models.UserInDB)
async def read_user_profile(db: Annotated[Session, Depends(get_db)]):
    # Placeholder implementation since authentication has been removed
    # This endpoint now requires different logic without authentication
    return {"id": "placeholder", "username": "guest", "email": "guest@example.com", "background": "beginner", "created_at": "2023-01-01T00:00:00", "updated_at": "2023-01-01T00:00:00"}
