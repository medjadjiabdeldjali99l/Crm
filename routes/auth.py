from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from tools.deps import get_db
from controllers.auth_controller import AuthController
from schemas.auth import LoginRequest, LoginResponse

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/login", response_model=LoginResponse)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    result = AuthController.login(db, login_data)
    print ( "Login attempt:", login_data.phone, "Result:", result)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Numéro de téléphone ou mot de passe incorrect",
        )
    return result
