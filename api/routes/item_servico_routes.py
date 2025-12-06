from fastapi import APIRouter, HTTPException
from typing import List, Optional
from modules.item_servico import schemas, service

router = APIRouter(prefix="/itens", tags=["Itens da OS"])
svc = service.ItemServicoService()

@router.post("/", response_model=schemas.ItemServico, status_code=201)
def adicionar_item(dados: schemas.ItemServicoCreate):
    try:
        return svc.adicionar_item(dados)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[schemas.ItemServico])
def listar_itens(
    ordem_servico_id: Optional[int] = None,
    ativo: Optional[bool] = None
):
    return svc.listar_itens(ordem_servico_id, ativo)

@router.get("/{id}", response_model=schemas.ItemServico)
def buscar_item(id: int):
    item = svc.buscar_por_id(id)
    if not item:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return item

@router.put("/{id}", response_model=schemas.ItemServico)
def atualizar_item(id: int, dados: schemas.ItemServicoUpdate):
    try:
        item = svc.atualizar_item(id, dados)
        if not item:
            raise HTTPException(status_code=404, detail="Item não encontrado")
        return item
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{id}/desativar")
def desativar_item(id: int):
    res = svc.desativar_item(id)
    if not res:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return res