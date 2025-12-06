from pydantic import BaseModel
from typing import Optional

class ItemServicoBase(BaseModel):
    ordem_servico_id: int
    servico_id: int
    valor: float
    ativo: bool = True

class ItemServicoCreate(ItemServicoBase):
    pass

class ItemServicoUpdate(BaseModel):
    valor: Optional[float] = None

class ItemServico(ItemServicoBase):
    id: int

    class Config:
        from_attributes = True