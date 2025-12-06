from core.db import DataBase
from .schemas import FuncionarioCreate, FuncionarioUpdate

class FuncionarioRepository:
    def get_all(self):
        db = DataBase()
        sql = "SELECT id, nome, cargo, ativo FROM funcionario ORDER BY id"
        rows = db.execute(sql)
        return [{"id": r[0], "nome": r[1], "cargo": r[2], "ativo": r[3]} for r in rows]

    def get_by_id(self, id: int):
        db = DataBase()
        sql = "SELECT id, nome, cargo, ativo FROM funcionario WHERE id = %s"
        row = db.execute(sql, (id,), many=False)
        if row:
            return {"id": row[0], "nome": row[1], "cargo": row[2], "ativo": row[3]}
        return None

    def create(self, func: FuncionarioCreate):
        db = DataBase()
        sql = """
            INSERT INTO funcionario (nome, cargo, ativo) 
            VALUES (%s, %s, %s) 
            RETURNING id, nome, cargo, ativo
        """
        row = db.commit(sql, (func.nome, func.cargo, func.ativo))
        return {"id": row[0], "nome": row[1], "cargo": row[2], "ativo": row[3]}

    def update(self, id: int, func: FuncionarioUpdate):
        db = DataBase()
        sql = """
            UPDATE funcionario 
            SET nome = COALESCE(%s, nome), 
                cargo = COALESCE(%s, cargo),
                ativo = COALESCE(%s, ativo)
            WHERE id = %s
            RETURNING id, nome, cargo, ativo
        """
        row = db.commit(sql, (func.nome, func.cargo, func.ativo, id))
        if row:
            return {"id": row[0], "nome": row[1], "cargo": row[2], "ativo": row[3]}
        return None

    def desativar(self, id: int):
        db = DataBase()
        sql = "UPDATE funcionario SET ativo = false WHERE id = %s RETURNING id, ativo"
        row = db.commit(sql, (id,))
        if row:
            return {"id": row[0], "ativo": row[1]}
        return None