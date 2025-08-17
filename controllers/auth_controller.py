from sqlalchemy.orm import Session
from models.user_models import UserModel
from schemas.auth import LoginRequest, LoginResponse
from tools.password import PasswordUtils
from tools.jwt_utils import JWTUtils

class AuthController:
    @staticmethod
    def login(db: Session, login_data: LoginRequest) -> LoginResponse | None:
        # Chercher l'utilisateur par téléphone
        user = db.query(UserModel).filter(UserModel.tel == login_data.phone).first()
        if not user:
            return None
        
        # Vérifier le mot de passe haché
        if not PasswordUtils.verify_password(login_data.password, user.mdp_hashed):
            return None
        
        # Générer le token JWT
        token_data = {"sub": str(user.id), "role": user.role}
        token = JWTUtils.create_token(token_data)

        return LoginResponse(
            id=user.id,
            name=user.nom,
            phone=user.tel,
            role=user.role,
            store_id=user.magasin_id,
            token=token
        )
