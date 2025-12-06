from pydantic import BaseModel
from datetime import datetime

class TimelineBase(BaseModel):
    ordem_servico_id: int
    tipo: str
    descricao: str

class TimelineCreate(TimelineBase):
    pass

class Timeline(TimelineBase):
    id: int
    data_evento: datetime

    class Config:
        from_attributes = True