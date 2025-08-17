# utils/deps.py
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from tools.jwt_utils import JWTUtils
from database import SessionLocal
from models.user_models import UserModel
from typing import List

# Point d'entrée pour récupérer un token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

# Dépendance DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Vérification du token et récupération de l'utilisateur
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    print('cc 0', token)
    payload = JWTUtils.decode_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide ou expiré",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_id = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user = db.query(UserModel).filter(UserModel.id == int(user_id)).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Utilisateur non trouvé",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user

# Dépendance pour vérifier le rôle
def require_roles(roles: List[str]):
    print('cc 1', roles)
    def role_checker(user: UserModel = Depends(get_current_user)):
        print('cc 2', user.role)
        if user.role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Vous n'avez pas les permissions nécessaires"
            )
        return user
    return role_checker
