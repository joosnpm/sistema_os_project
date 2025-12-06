from .repository import FuncionarioRepository
from .schemas import FuncionarioCreate, FuncionarioUpdate

class FuncionarioService:
    def __init__(self):
        self.repo = FuncionarioRepository()

    def listar_todos(self):
        return self.repo.get_all()

    def buscar_por_id(self, id: int):
        return self.repo.get_by_id(id)

    def criar_funcionario(self, func: FuncionarioCreate):
        return self.repo.create(func)

    def atualizar_funcionario(self, id: int, func: FuncionarioUpdate):
        return self.repo.update(id, func)

    def desativar_funcionario(self, id: int):
        return self.repo.desativar(id)