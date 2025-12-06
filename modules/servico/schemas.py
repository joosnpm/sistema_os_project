from pydantic import BaseModel
from typing import Optional

class ServicoBase(BaseModel):
    descricao: str
    valor_base: float
    ativo: bool = True

class ServicoCreate(ServicoBase):
    pass

class ServicoUpdate(BaseModel):
    descricao: Optional[str] = None
    valor_base: Optional[float] = None
    ativo: Optional[bool] = None  

class Servico(ServicoBase):
    id: int

    class Config:
        from_attributes = True