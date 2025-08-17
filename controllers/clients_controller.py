from sqlalchemy.orm import Session
from models.clients_models import   ClientModel
from schemas.clients import ClientCreate, ClientResponse
from tools.password import PasswordUtils
from tools.jwt_utils import JWTUtils
from fastapi import HTTPException ,status
from decimal import Decimal


class Client_controller:
    @staticmethod
    def Add(db: Session, client_data:ClientCreate , id_magasin:int) ->  ClientResponse| None:
        # Chercher l'utilisateur par téléphone
        print("Adding client with data:", client_data , "magasin_id:", id_magasin)

        existing_client = db.query(ClientModel).filter(ClientModel.tel == client_data.tel).first()
        print("Existing client:", existing_client)

        if existing_client:
            if existing_client.magasin_id == id_magasin:
                # Augmenter le montant
                existing_client.montant +=  Decimal(str(client_data.montant))
                db.commit()
                db.refresh(existing_client)
                return {"message": "Montant mis à jour", "client": existing_client}
            else:
                # Créer un nouveau client pour ce magasin
                new_client = ClientModel(
                    magasin_id=id_magasin,  # On prend depuis l'utilisateur connecté
                    name=client_data.name,
                    tel=client_data.tel,
                    montant=client_data.montant,
                    facebook=client_data.facebook,
                    instagram=client_data.instagram,
                    tiktok=client_data.tiktok
                    )
                db.add(new_client)
                db.commit()
                db.refresh(new_client)
                return {"message": "Nouveau client créé (magasin différent)", "client": new_client}
        else:
            # Nouveau client
            new_client = ClientModel(
                magasin_id=id_magasin,  # On prend depuis l'utilisateur connecté
                name=client_data.name,
                tel=client_data.tel,
                montant=client_data.montant,
                facebook=client_data.facebook,
                instagram=client_data.instagram,
                tiktok=client_data.tiktok
            )
            db.add(new_client)
            db.commit()
            db.refresh(new_client)
            return {"message": "Client créé avec succès", "client": new_client}



        # existing_admin = db.query(UserModel).filter(UserModel.tel == admin_data.phone).first()
        # print("Existing admin:", existing_admin)
        # if existing_admin:
        #     if existing_admin.magasin_id == admin_data.magasin_id:
        #         raise HTTPException(
        #             status_code=status.HTTP_400_BAD_REQUEST,
        #             detail="Un admin avec ce numéro existe déjà pour ce magasin. Veuillez utiliser le bon mot de passe."
        #         )
        #     else:
        #         raise HTTPException(
        #             status_code=status.HTTP_400_BAD_REQUEST,
        #             detail="Un admin avec ce numéro existe déjà pour un autre magasin."
        #         )

        # hached_password= PasswordUtils.hash_password(admin_data.password)
        # print("Hashed password:", hached_password)
        # new_admin = UserModel(
        #     nom=admin_data.name,
        #     tel=admin_data.phone,
        #     mdp_hashed=hached_password,
        #     role="admin",
        #     magasin_id=admin_data.magasin_id
        # )
        # db.add(new_admin)
        # db.commit()
        # db.refresh(new_admin)

        # msg_response = CreatAdminsRespons(
        #     message="Admin créé avec succès",
        #     id=new_admin.id
        # )

        # return msg_response


