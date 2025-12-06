from .repository import ItemServicoRepository
from . import schemas
from modules.ordem_servico.repository import OrdemServicoRepository
from modules.servico.repository import ServicoRepository
from modules.timeline.service import TimelineService 

class ItemServicoService:
    def __init__(self):
        self.repo = ItemServicoRepository()
        self.os_repo = OrdemServicoRepository()
        self.servico_repo = ServicoRepository()
        self.timeline = TimelineService() 

    def listar_itens(self, ordem_servico_id: int = None, ativo: bool = None):
        return self.repo.get_all(ordem_servico_id, ativo)

    def buscar_por_id(self, id: int):
        return self.repo.get_by_id(id)

    def adicionar_item(self, item: schemas.ItemServicoCreate):
        if item.valor < 0: raise Exception("Valor negativo não permitido.")

        os = self.os_repo.get_by_id(item.ordem_servico_id)
        if not os: raise Exception("OS não encontrada.")
        if not os['ativo']: raise Exception("OS inativa.")
        if os['status'] in ['finalizada', 'cancelada']: raise Exception("OS finalizada/cancelada.")

        svc = self.servico_repo.get_by_id(item.servico_id)
        if not svc: raise Exception("Serviço não encontrado.")
        
        novo_item = self.repo.create(item)

        self.timeline.registrar_evento(item.ordem_servico_id, "item_add", f"Adicionado: {svc['descricao']} (R$ {item.valor})")
        
        return novo_item

    def atualizar_item(self, id: int, item: schemas.ItemServicoUpdate):
        return self.repo.update(id, item)

    def desativar_item(self, id: int):
        item_atual = self.repo.get_by_id(id)
        res = self.repo.desativar(id)
        
        if res and item_atual:
             self.timeline.registrar_evento(item_atual['ordem_servico_id'], "item_del", f"Item removido (ID {id})")
             
        return res