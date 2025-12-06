from core.db import DataBase
from .schemas import ServicoCreate, ServicoUpdate

class ServicoRepository:
    def get_all(self):
        db = DataBase()
        sql = "SELECT id, descricao, valor_base, ativo FROM servico ORDER BY id"
        rows = db.execute(sql)
        return [{"id": r[0], "descricao": r[1], "valor_base": r[2], "ativo": r[3]} for r in rows]

    def get_by_id(self, id: int):
        db = DataBase()
        sql = "SELECT id, descricao, valor_base, ativo FROM servico WHERE id = %s"
        row = db.execute(sql, (id,), many=False)
        if row:
            return {"id": row[0], "descricao": row[1], "valor_base": row[2], "ativo": row[3]}
        return None

    def create(self, servico: ServicoCreate):
        db = DataBase()
        sql = """
            INSERT INTO servico (descricao, valor_base, ativo) 
            VALUES (%s, %s, %s) 
            RETURNING id, descricao, valor_base, ativo
        """
        row = db.commit(sql, (servico.descricao, servico.valor_base, servico.ativo))
        return {"id": row[0], "descricao": row[1], "valor_base": row[2], "ativo": row[3]}

    def update(self, id: int, servico: ServicoUpdate):
        db = DataBase()
        sql = """
            UPDATE servico 
            SET descricao = COALESCE(%s, descricao), 
                valor_base = COALESCE(%s, valor_base),
                ativo = COALESCE(%s, ativo)
            WHERE id = %s
            RETURNING id, descricao, valor_base, ativo
        """
        
        row = db.commit(sql, (servico.descricao, servico.valor_base, servico.ativo, id))
        if row:
            return {"id": row[0], "descricao": row[1], "valor_base": row[2], "ativo": row[3]}
        return None

    def desativar(self, id: int):
        db = DataBase()
        sql = "UPDATE servico SET ativo = false WHERE id = %s RETURNING id, ativo"
        row = db.commit(sql, (id,))
        if row:
            return {"id": row[0], "ativo": row[1]}
        return None