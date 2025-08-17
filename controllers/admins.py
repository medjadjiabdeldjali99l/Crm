from sqlalchemy.orm import Session
from models.user_models import UserModel
from schemas.admins import CreatAdmins ,CreatAdminsRespons , Admins , UpdateAdmins
from tools.password import PasswordUtils
from tools.jwt_utils import JWTUtils
from fastapi import HTTPException ,status
from typing import List


class Admins_update:
    @staticmethod
    def Creat(db: Session, admin_data:CreatAdmins ) -> CreatAdminsRespons | None:
        # Chercher l'utilisateur par téléphone
        print ( "Creating admin with data:", admin_data)


        existing_admin = db.query(UserModel).filter(UserModel.tel == admin_data.phone).first()
        print("Existing admin:", existing_admin)
        if existing_admin:
            if existing_admin.magasin_id == admin_data.magasin_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Un admin avec ce numéro existe déjà pour ce magasin. Veuillez utiliser le bon mot de passe."
                )
            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Un admin avec ce numéro existe déjà pour un autre magasin."
                )

        hached_password= PasswordUtils.hash_password(admin_data.password)
        print("Hashed password:", hached_password)
        new_admin = UserModel(
            nom=admin_data.name,
            tel=admin_data.phone,
            mdp_hashed=hached_password,
            role="admin",
            magasin_id=admin_data.magasin_id
        )
        db.add(new_admin)
        db.commit()
        db.refresh(new_admin)

        msg_response = CreatAdminsRespons(
            message="Admin créé avec succès",
            id=new_admin.id
        )

        return msg_response
    
    @staticmethod
    def Get_all(db: Session ,id_magasin:int) -> List[Admins] | None:
        # Chercher l'utilisateur par téléphone
        print ( "Creating admin with data:" , id_magasin)


        admins=db.query(UserModel).filter(
            # UserModel.role == "admin",
            UserModel.magasin_id == id_magasin
        ).all()
        print("Admins found:", admins)
        return [
            Admins(
                id=admin.id,
                nom=admin.nom,
                tel=admin.tel,
                role=admin.role,
                magasin_id=admin.magasin_id
            )
            for admin in admins
        ]


    @staticmethod
    def Update(db: Session ,admin_data:UpdateAdmins) -> CreatAdminsRespons | None:
        # Chercher l'utilisateur par téléphone
        print ( "Updating admin with data:", admin_data)
        admin = db.query(UserModel).filter(UserModel.tel == admin_data.phone).first()
        if not admin:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Admin non trouvé"
            )
        if admin_data.new_phone is not None:
            admin.tel = admin_data.new_phone
        if admin_data.new_password is not None:
            admin.mdp_hashed = PasswordUtils.hash_password(admin_data.new_password)
        if admin_data.role is not None:
            admin.role = admin_data.role
        if admin_data.name is not None:
            admin.nom = admin_data.name

        # sauvegarde
        db.commit()
        db.refresh(admin)

        msg_response = CreatAdminsRespons(
            message="Admin update avec succès",
            id=admin.id
        )

        return msg_response

    @staticmethod
    def Delete(db: Session ,id_admin:int) -> bool :
        admin = db.query(UserModel).filter(UserModel.id == id_admin).first()
        if not admin:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Admin non trouvé"
            )
        db.delete(admin)
        db.commit()

        return True



