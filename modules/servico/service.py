from .repository import ServicoRepository
from .schemas import ServicoCreate, ServicoUpdate

class ServicoService:
    def __init__(self):
        self.repo = ServicoRepository()

    def listar_todos(self):
        return self.repo.get_all()

    def buscar_por_id(self, id: int):
        return self.repo.get_by_id(id)

    def criar_servico(self, servico: ServicoCreate):
        if servico.valor_base < 0:
            raise Exception("O valor base não pode ser negativo.")
        return self.repo.create(servico)

    def atualizar_servico(self, id: int, servico: ServicoUpdate):
        return self.repo.update(id, servico)

    def desativar_servico(self, id: int):
        return self.repo.desativar(id)