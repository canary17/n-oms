from fastapi import APIRouter
from app.schemas.user_schema import UserCreate
from app.services.user_service import create_user

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/")
async def create_user_api(user: UserCreate):
    return create_user(user)
