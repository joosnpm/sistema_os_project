from .repository import ClienteRepository
from .schemas import ClienteCreate, ClienteUpdate

class ClienteService:
    def __init__(self):
        self.repo = ClienteRepository()

    def listar_todos(self):
        return self.repo.get_all()

    def buscar_por_id(self, id: int):
        return self.repo.get_by_id(id)

    def criar_cliente(self, cliente: ClienteCreate):
        return self.repo.create(cliente)

    def atualizar_cliente(self, id: int, cliente: ClienteUpdate):
        return self.repo.update(id, cliente)

    def desativar_cliente(self, id: int):
        return self.repo.desativar(id)