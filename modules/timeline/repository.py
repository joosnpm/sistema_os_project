from core.db import DataBase
from .schemas import TimelineCreate

class TimelineRepository:
    def get_by_os(self, os_id: int):
        db = DataBase()
        sql = "SELECT id, ordem_servico_id, tipo, descricao, data_evento FROM timeline WHERE ordem_servico_id = %s ORDER BY data_evento DESC"
        rows = db.execute(sql, (os_id,))
        return [
            {"id": r[0], "ordem_servico_id": r[1], "tipo": r[2], "descricao": r[3], "data_evento": r[4]} 
            for r in rows
        ]

    def create(self, evento: TimelineCreate):
        db = DataBase()
        sql = """
            INSERT INTO timeline (ordem_servico_id, tipo, descricao) 
            VALUES (%s, %s, %s) 
            RETURNING id, ordem_servico_id, tipo, descricao, data_evento
        """
        row = db.commit(sql, (evento.ordem_servico_id, evento.tipo, evento.descricao))
        return {"id": row[0], "ordem_servico_id": row[1], "tipo": row[2], "descricao": row[3], "data_evento": row[4]}