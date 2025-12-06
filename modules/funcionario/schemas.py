from pydantic import BaseModel
from typing import Optional

class FuncionarioBase(BaseModel):
    nome: str
    cargo: str
    ativo: bool = True

class FuncionarioCreate(FuncionarioBase):
    pass

class FuncionarioUpdate(BaseModel):
    nome: Optional[str] = None
    cargo: Optional[str] = None
    ativo: Optional[bool] = None  

class Funcionario(FuncionarioBase):
    id: int

    class Config:
        from_attributes = True