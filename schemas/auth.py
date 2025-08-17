from pydantic import BaseModel

class LoginRequest(BaseModel):
    phone: str
    password: str

class LoginResponse(BaseModel):
    id: int
    name: str
    phone: str
    role: str
    store_id: int | None
    token: str
