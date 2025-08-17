from pydantic import BaseModel

class CreatAdmins(BaseModel):
    phone: str
    password: str
    magasin_id: int | None = None
    role: str = "admin"  # Default role is admin
    name: str = "Admin"  # Default name is Admin


class CreatAdminsRespons(BaseModel):
    message: str
    id: int

class Admins(BaseModel):
    id: int
    nom: str
    tel: str
    role: str
    magasin_id: int | None = None


class UpdateAdmins(BaseModel):
    phone: str
    new_phone: str | None = None
    new_password: str | None = None
    role: str = "admin"  # Default role is admin
    name: str = "Admin"  # Default name is Admin
