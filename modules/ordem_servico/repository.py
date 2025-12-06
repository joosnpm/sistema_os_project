from core.db import DataBase
from .schemas import OrdemServicoCreate, OrdemServicoUpdate
from datetime import datetime

class OrdemServicoRepository:
    
    def get_all(self, cliente_id: int = None, status: str = None, ativo: bool = None):
        db = DataBase()
      
        sql = "SELECT id, cliente_id, data_abertura, status, ativo, funcionario_id FROM ordem_servico WHERE 1=1"
        params = []

        if cliente_id is not None:
            sql += " AND cliente_id = %s"
            params.append(cliente_id)
        
        if status is not None:
            sql += " AND status = %s"
            params.append(status)
            
        if ativo is not None:
            sql += " AND ativo = %s"
            params.append(ativo)

        sql += " ORDER BY id DESC"
        
        rows = db.execute(sql, tuple(params))
        return [
            {
                "id": r[0], 
                "cliente_id": r[1], 
                "data_abertura": r[2], 
                "status": r[3], 
                "ativo": r[4],
                "funcionario_id": r[5] 
            } 
            for r in rows
        ]

    def get_by_id(self, id: int):
        db = DataBase()
        sql = "SELECT id, cliente_id, data_abertura, status, ativo, funcionario_id FROM ordem_servico WHERE id = %s"
        row = db.execute(sql, (id,), many=False)
        if row:
            return {
                "id": row[0], 
                "cliente_id": row[1], 
                "data_abertura": row[2], 
                "status": row[3], 
                "ativo": row[4],
                "funcionario_id": row[5] 
            }
        return None

    def create(self, os: OrdemServicoCreate):
        db = DataBase()
        sql = """
            INSERT INTO ordem_servico (cliente_id, data_abertura, status, ativo) 
            VALUES (%s, COALESCE(%s, CURRENT_TIMESTAMP), %s, %s) 
            RETURNING id, cliente_id, data_abertura, status, ativo, funcionario_id
        """
        row = db.commit(sql, (os.cliente_id, os.data_abertura, os.status, os.ativo))
        return {"id": row[0], "cliente_id": row[1], "data_abertura": row[2], "status": row[3], "ativo": row[4], "funcionario_id": row[5]}

    def update(self, id: int, os: OrdemServicoUpdate):
        db = DataBase()
        sql = """
            UPDATE ordem_servico 
            SET cliente_id = COALESCE(%s, cliente_id),
                data_abertura = COALESCE(%s, data_abertura),
                status = COALESCE(%s, status)
            WHERE id = %s
            RETURNING id, cliente_id, data_abertura, status, ativo, funcionario_id
        """
        row = db.commit(sql, (os.cliente_id, os.data_abertura, os.status, id))
        if row:
            return {"id": row[0], "cliente_id": row[1], "data_abertura": row[2], "status": row[3], "ativo": row[4], "funcionario_id": row[5]}
        return None

    def desativar(self, id: int):
        db = DataBase()
        sql = "UPDATE ordem_servico SET ativo = false WHERE id = %s RETURNING id, ativo"
        row = db.commit(sql, (id,))
        if row:
            return {"id": row[0], "ativo": row[1]}
        return None

    def get_total_itens(self, id: int):
        db = DataBase()
        sql = "SELECT COALESCE(SUM(valor), 0) FROM item_servico WHERE ordem_servico_id = %s AND ativo = true"
        row = db.execute(sql, (id,), many=False)
        return float(row[0]) if row else 0.0

    def update_status(self, id: int, status: str):
        db = DataBase()
        sql = "UPDATE ordem_servico SET status = %s WHERE id = %s RETURNING id, status"
        row = db.commit(sql, (status, id))
        if row:
            return {"id": row[0], "status": row[1]}
        return None

    def assign_employee(self, id: int, funcionario_id: int):
        db = DataBase()
        sql = "UPDATE ordem_servico SET funcionario_id = %s WHERE id = %s RETURNING id, funcionario_id"
        row = db.commit(sql, (funcionario_id, id))
        if row:
            return {"ordem_id": row[0], "funcionario_id": row[1], "atribuido": True}
        return None