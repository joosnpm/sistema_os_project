from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class OrdemServicoBase(BaseModel):
    cliente_id: int
    data_abertura: Optional[datetime] = None
    status: Optional[str] = "aberta"
    ativo: bool = True

class OrdemServicoCreate(OrdemServicoBase):
    pass

class OrdemServicoUpdate(BaseModel):
    cliente_id: Optional[int] = None
    data_abertura: Optional[datetime] = None
    status: Optional[str] = None

class OrdemServico(OrdemServicoBase):
    id: int
    funcionario_id: Optional[int] = None 

    class Config:
        from_attributes = True

class StatusUpdate(BaseModel):
    status: str
    motivo: Optional[str] = None 

class AtribuirFuncionario(BaseModel):
    funcionario_id: int

class FinalizarOS(BaseModel):
    observacao: Optional[str] = None

class TotalOS(BaseModel):
    ordem_id: int
    subtotal_itens: float
    descontos: float = 0.0
    acrescimos: float = 0.0
    total: float