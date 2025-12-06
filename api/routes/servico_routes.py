from fastapi import APIRouter, HTTPException
from typing import List
from modules.servico import schemas, service

router = APIRouter(prefix="/servicos", tags=["Serviços"])
svc = service.ServicoService()

@router.post("/", response_model=schemas.Servico, status_code=201)
def criar_servico(dados: schemas.ServicoCreate):
    try:
        return svc.criar_servico(dados)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[schemas.Servico])
def listar_servicos():
    return svc.listar_todos()

@router.get("/{id}", response_model=schemas.Servico)
def buscar_servico(id: int):
    item = svc.buscar_por_id(id)
    if not item:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
    return item

@router.put("/{id}", response_model=schemas.Servico)
def atualizar_servico(id: int, dados: schemas.ServicoUpdate):
    item = svc.atualizar_servico(id, dados)
    if not item:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
    return item

@router.post("/{id}/desativar")
def desativar_servico(id: int):
    res = svc.desativar_servico(id)
    if not res:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
    return res