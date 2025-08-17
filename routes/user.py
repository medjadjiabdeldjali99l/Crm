from fastapi import APIRouter, Depends
from tools.deps import get_current_user
from models.user_models import UserModel

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/me")
def get_me(current_user: UserModel = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "phone": current_user.phone,
        "role": current_user.role,
        "store_id": current_user.store_id
    }
