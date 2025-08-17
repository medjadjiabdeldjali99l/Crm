from fastapi import APIRouter, Depends
from tools.deps import require_roles
from sqlalchemy.orm import Session
from tools.deps import get_db
from schemas.admins import CreatAdmins ,UpdateAdmins
from controllers.admins import Admins_update


router = APIRouter(
    prefix="/admins",
    tags=["Admins"]
)

# @router.get("/owner-data")
# def owner_data(current_user = Depends(require_roles(["owner"]))):
#     return {"message": f"Bonjour {current_user.nom}, vous êtes owner !"}

# # Route accessible aux admin et owner
# @router.get("/admin-or-owner-data")
# def admin_or_owner_data(current_user = Depends(require_roles(["admin", "owner"]))):
#     return {"message": f"Bonjour {current_user.nom}, vous avez accès à cette route !"}


@router.get("/all-admins")
def alladmins(db:Session = Depends(get_db),current_user = Depends(require_roles(["owner"]))):
    admins = Admins_update.Get_all(db , current_user.magasin_id)
    print("All admins:", admins ,current_user.magasin_id)


    return admins

@router.post("/create-admin")
def creatadmins( form_creat_admins:CreatAdmins,db:Session = Depends(get_db),current_user = Depends(require_roles(["owner"]))):

    result = Admins_update.Creat(db, form_creat_admins)
    print ( "=========================================================",result)

    return result


@router.put("/update-admin")
def updateadmins( form_update_admins:UpdateAdmins,db:Session = Depends(get_db),current_user = Depends(require_roles(["owner"]))):

    result = Admins_update.Update(db, form_update_admins)
    print ( "=========================================================",result)

    return result


@router.delete("/delete-admin")
def updateadmins( id_admin:int,db:Session = Depends(get_db),current_user = Depends(require_roles(["owner"]))):

    result = Admins_update.Delete(db, id_admin)
    print ( "=========================================================",result)

    return result