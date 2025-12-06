from core.db import DataBase
from .schemas import ItemServicoCreate, ItemServicoUpdate

class ItemServicoRepository:
    
    def get_all(self, ordem_servico_id: int = None, ativo: bool = None):
        db = DataBase()
        
        sql = "SELECT id, ordem_servico_id, servico_id, valor, ativo FROM item_servico WHERE 1=1"
        params = []

        if ordem_servico_id is not None:
            sql += " AND ordem_servico_id = %s"
            params.append(ordem_servico_id)
            
        if ativo is not None:
            sql += " AND ativo = %s"
            params.append(ativo)

        sql += " ORDER BY id"
        
        rows = db.execute(sql, tuple(params))
        return [
            {"id": r[0], "ordem_servico_id": r[1], "servico_id": r[2], "valor": r[3], "ativo": r[4]} 
            for r in rows
        ]

    def get_by_id(self, id: int):
        db = DataBase()
        sql = "SELECT id, ordem_servico_id, servico_id, valor, ativo FROM item_servico WHERE id = %s"
        row = db.execute(sql, (id,), many=False)
        if row:
            return {"id": row[0], "ordem_servico_id": row[1], "servico_id": row[2], "valor": row[3], "ativo": row[4]}
        return None

    def create(self, item: ItemServicoCreate):
        db = DataBase()
        sql = """
            INSERT INTO item_servico (ordem_servico_id, servico_id, valor, ativo) 
            VALUES (%s, %s, %s, %s) 
            RETURNING id, ordem_servico_id, servico_id, valor, ativo
        """
        row = db.commit(sql, (item.ordem_servico_id, item.servico_id, item.valor, item.ativo))
        return {"id": row[0], "ordem_servico_id": row[1], "servico_id": row[2], "valor": row[3], "ativo": row[4]}

    def update(self, id: int, item: ItemServicoUpdate):
        db = DataBase()
        sql = """
            UPDATE item_servico 
            SET valor = COALESCE(%s, valor)
            WHERE id = %s
            RETURNING id, ordem_servico_id, servico_id, valor, ativo
        """
        row = db.commit(sql, (item.valor, id))
        if row:
            return {"id": row[0], "ordem_servico_id": row[1], "servico_id": row[2], "valor": row[3], "ativo": row[4]}
        return None

    def desativar(self, id: int):
        db = DataBase()
        sql = "UPDATE item_servico SET ativo = false WHERE id = %s RETURNING id, ativo"
        row = db.commit(sql, (id,))
        if row:
            return {"id": row[0], "ativo": row[1]}
        return None