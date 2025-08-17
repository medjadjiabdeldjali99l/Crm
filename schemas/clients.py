# schemas/client_schemas.py
from pydantic import BaseModel
from typing import Optional

class ClientCreate(BaseModel):
    name: str
    tel: str
    montant: float
    facebook: Optional[str] = None
    instagram: Optional[str] = None
    tiktok: Optional[str] = None

class ClientResponse(BaseModel):
    message: str
    id: int