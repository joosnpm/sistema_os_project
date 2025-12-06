from .repository import TimelineRepository
from .schemas import TimelineCreate

class TimelineService:
    def __init__(self):
        self.repo = TimelineRepository()

    def listar_por_os(self, os_id: int):
        return self.repo.get_by_os(os_id)

    def registrar_evento(self, os_id: int, tipo: str, descricao: str):
        evento = TimelineCreate(
            ordem_servico_id=os_id,
            tipo=tipo,
            descricao=descricao
        )
        return self.repo.create(evento)