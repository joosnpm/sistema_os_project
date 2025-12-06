from pydantic import BaseModel
from typing import Optional

class ClienteBase(BaseModel):
    nome: str
    telefone: Optional[str] = None
    email: str
    ativo: bool = True

class ClienteCreate(ClienteBase):
    pass

class ClienteUpdate(BaseModel):
    nome: Optional[str] = None
    telefone: Optional[str] = None
    email: Optional[str] = None
    ativo: Optional[bool] = None  

class Cliente(ClienteBase):
    id: int

    class Config:
        from_attributes = True