from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from modules.ordem_servico import schemas, service
from modules.timeline import schemas as timeline_schemas

router = APIRouter(prefix="/ordens", tags=["Ordem de Serviço"])
svc = service.OrdemServicoService()

@router.post("/", response_model=schemas.OrdemServico, status_code=201)
def abrir_os(dados: schemas.OrdemServicoCreate):
    try:
        return svc.abrir_os(dados)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[schemas.OrdemServico])
def listar_ordens(
    cliente_id: Optional[int] = None,
    status: Optional[str] = None,
    ativo: Optional[bool] = None
):
    return svc.listar_todos(cliente_id, status, ativo)

@router.get("/{id}", response_model=schemas.OrdemServico)
def buscar_os(id: int):
    item = svc.buscar_por_id(id)
    if not item:
        raise HTTPException(status_code=404, detail="OS não encontrada")
    return item

@router.put("/{id}", response_model=schemas.OrdemServico)
def atualizar_os(id: int, dados: schemas.OrdemServicoUpdate):
    item = svc.atualizar_os(id, dados)
    if not item:
        raise HTTPException(status_code=404, detail="OS não encontrada")
    return item

@router.post("/{id}/desativar")
def desativar_os(id: int):
    res = svc.desativar_os(id)
    if not res:
        raise HTTPException(status_code=404, detail="OS não encontrada")
    return res

@router.patch("/{id}/status")
def alterar_status(id: int, dados: schemas.StatusUpdate):
    try:
        return svc.alterar_status(id, dados)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{id}/atribuir-funcionario")
def atribuir_funcionario(id: int, dados: schemas.AtribuirFuncionario):
    try:
        return svc.atribuir_funcionario(id, dados)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{id}/total", response_model=schemas.TotalOS)
def totalizar_os(id: int):
    try:
        return svc.calcular_total(id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/{id}/finalizar")
def finalizar_os(id: int, dados: schemas.FinalizarOS = None): 
    try:
        return svc.finalizar_os(id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{id}/reabrir")
def reabrir_os(id: int):
    try:
        return svc.reabrir_os(id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
    
@router.get("/{id}/timeline", response_model=List[timeline_schemas.Timeline])
def ver_timeline(id: int):
    try:
        return svc.get_timeline(id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))