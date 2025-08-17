from fastapi import APIRouter, Depends , HTTPException, status
from tools.deps import require_roles
from sqlalchemy.orm import Session
from tools.deps import get_db
from schemas.clients import ClientCreate
from controllers.clients_controller import   Client_controller


router = APIRouter(
    prefix="/clients",
    tags=["Clients"]
)

@router.post("/add-client")
def addclients( form_add_clients:ClientCreate,db:Session = Depends(get_db),current_user = Depends(require_roles(["admin", "owner"]))):
    if current_user.magasin_id is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'avez pas les permissions nécessaires pour ajouter un client."
        )
    result = Client_controller.Add(db, form_add_clients ,current_user.magasin_id)
    print ( "=========================================================",current_user.magasin_id)
    print ( "=========================================================",result)

    return result






