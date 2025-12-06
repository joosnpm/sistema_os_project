from .repository import OrdemServicoRepository
from . import schemas
from modules.cliente.repository import ClienteRepository
from modules.funcionario.repository import FuncionarioRepository
from modules.timeline.service import TimelineService 

class OrdemServicoService:
    def __init__(self):
        self.repo = OrdemServicoRepository()
        self.cliente_repo = ClienteRepository()
        self.func_repo = FuncionarioRepository()
        self.timeline = TimelineService() 

    def listar_todos(self, cliente_id: int = None, status: str = None, ativo: bool = None):
        return self.repo.get_all(cliente_id, status, ativo)

    def buscar_por_id(self, id: int):
        return self.repo.get_by_id(id)

    def abrir_os(self, os: schemas.OrdemServicoCreate):
        cliente = self.cliente_repo.get_by_id(os.cliente_id)
        if not cliente: raise Exception("Cliente não encontrado.")
        if not cliente['ativo']: raise Exception("Cliente inativo.")
        
        nova_os = self.repo.create(os)
  
        self.timeline.registrar_evento(nova_os['id'], "criacao", f"OS Aberta para {cliente['nome']}")
        
        return nova_os

    def atualizar_os(self, id: int, os: schemas.OrdemServicoUpdate):
        os_atual = self.repo.get_by_id(id)
        if os_atual and os_atual['status'] in ['finalizada', 'cancelada']:
             raise Exception(f"OS está {os_atual['status']}. Não é possível alterar dados.")
        
        res = self.repo.update(id, os)
        if res:
             self.timeline.registrar_evento(id, "edicao", "Dados gerais atualizados")
        return res

    def desativar_os(self, id: int):
        return self.repo.desativar(id)

    def alterar_status(self, id: int, dados: schemas.StatusUpdate):
        os = self.repo.get_by_id(id)
        if not os: raise Exception("OS não encontrada")
        
        if os['status'] in ['finalizada', 'cancelada']:
             raise Exception(f"A OS {id} está bloqueada ({os['status']}). Use /reabrir.")

        antigo = os['status']
        novo = dados.status
        
        res = self.repo.update_status(id, novo)

        self.timeline.registrar_evento(id, "status", f"Status alterado: {antigo} -> {novo}")
        
        return res

    def atribuir_funcionario(self, id: int, dados: schemas.AtribuirFuncionario):
        os = self.repo.get_by_id(id)
        if not os: raise Exception("OS não encontrada")
        
        if os['status'] in ['finalizada', 'cancelada']:
             raise Exception(f"OS finalizada. Reabra para alterar.")

        func = self.func_repo.get_by_id(dados.funcionario_id)
        if not func: raise Exception("Funcionário não encontrado")
        if not func['ativo']: raise Exception("Funcionário inativo")

        self.timeline.registrar_evento(id, "atribuicao", f"Técnico atribuído: {func['nome']}")
        
        return res

    def calcular_total(self, id: int):
        os = self.repo.get_by_id(id)
        if not os: raise Exception("OS não encontrada")
        subtotal = self.repo.get_total_itens(id)
        return {"ordem_id": id, "subtotal_itens": subtotal, "descontos": 0.0, "acrescimos": 0.0, "total": subtotal}

    def finalizar_os(self, id: int):
        os = self.repo.get_by_id(id)
        if not os: raise Exception("OS não encontrada")
        if os['status'] == 'finalizada': raise Exception("Esta OS já está finalizada.")

        total = self.repo.get_total_itens(id)
        if total <= 0: raise Exception("Não é permitido finalizar sem itens.")

        res = self.repo.update_status(id, "finalizada")

        self.timeline.registrar_evento(id, "finalizacao", f"OS Finalizada com sucesso. Total: R$ {total}")
        
        return res

    def reabrir_os(self, id: int):
        os = self.repo.get_by_id(id)
        if not os: raise Exception("OS não encontrada")
        if os['status'] == 'aberta': raise Exception("A OS já está aberta.")

        res = self.repo.update_status(id, "aberta")

        self.timeline.registrar_evento(id, "reabertura", "OS Reaberta pelo usuário")
        
        return res
   
    def get_timeline(self, id: int):
        return self.timeline.listar_por_os(id)