from core.db import DataBase
from .schemas import ClienteCreate, ClienteUpdate

class ClienteRepository:
    
    def get_all(self):
        db = DataBase()
        sql = "SELECT id, nome, telefone, email, ativo FROM cliente ORDER BY id"
        rows = db.execute(sql)
        return [{"id": r[0], "nome": r[1], "telefone": r[2], "email": r[3], "ativo": r[4]} for r in rows]

    def get_by_id(self, id: int):
        db = DataBase()
        sql = "SELECT id, nome, telefone, email, ativo FROM cliente WHERE id = %s"
        row = db.execute(sql, (id,), many=False)
        if row:
            return {"id": row[0], "nome": row[1], "telefone": row[2], "email": row[3], "ativo": row[4]}
        return None

    def create(self, cliente: ClienteCreate):
        db = DataBase()
        sql = """
            INSERT INTO cliente (nome, telefone, email, ativo) 
            VALUES (%s, %s, %s, %s) 
            RETURNING id, nome, telefone, email, ativo
        """
        row = db.commit(sql, (cliente.nome, cliente.telefone, cliente.email, cliente.ativo))
        return {"id": row[0], "nome": row[1], "telefone": row[2], "email": row[3], "ativo": row[4]}

    def update(self, id: int, cliente: ClienteUpdate):
        db = DataBase()
        sql = """
            UPDATE cliente 
            SET nome = COALESCE(%s, nome), 
                telefone = COALESCE(%s, telefone), 
                email = COALESCE(%s, email)
            WHERE id = %s
            RETURNING id, nome, telefone, email, ativo
        """
        row = db.commit(sql, (cliente.nome, cliente.telefone, cliente.email, id))
        if row:
            return {"id": row[0], "nome": row[1], "telefone": row[2], "email": row[3], "ativo": row[4]}
        return None

    def update(self, id: int, cliente: ClienteUpdate):
        db = DataBase()
        
        sql = """
            UPDATE cliente 
            SET nome = COALESCE(%s, nome), 
                telefone = COALESCE(%s, telefone), 
                email = COALESCE(%s, email),
                ativo = COALESCE(%s, ativo)
            WHERE id = %s
            RETURNING id, nome, telefone, email, ativo
        """
        row = db.commit(sql, (cliente.nome, cliente.telefone, cliente.email, cliente.ativo, id))
        
        if row:
            return {"id": row[0], "nome": row[1], "telefone": row[2], "email": row[3], "ativo": row[4]}
        return None

    def desativar(self, id: int):
        db = DataBase()
        sql = "UPDATE cliente SET ativo = false WHERE id = %s RETURNING id, ativo"
        row = db.commit(sql, (id,))
        if row:
            return {"id": row[0], "ativo": row[1]}
        return None