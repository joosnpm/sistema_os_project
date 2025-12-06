from fastapi import APIRouter, HTTPException
from typing import List
from modules.cliente import schemas, service

router = APIRouter(prefix="/clientes", tags=["Clientes"])
service_cliente = service.ClienteService()

@router.post("/", response_model=schemas.Cliente, status_code=201)
def criar_cliente(cliente: schemas.ClienteCreate):
    try:
        return service_cliente.criar_cliente(cliente)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[schemas.Cliente])
def listar_clientes():
    return service_cliente.listar_todos()

@router.get("/{id}", response_model=schemas.Cliente)
def buscar_cliente(id: int):
    cliente = service_cliente.buscar_por_id(id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return cliente

@router.put("/{id}", response_model=schemas.Cliente)
def atualizar_cliente(id: int, dados: schemas.ClienteUpdate):
    cliente = service_cliente.atualizar_cliente(id, dados)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return cliente

@router.post("/{id}/desativar")
def desativar_cliente(id: int):
    resultado = service_cliente.desativar_cliente(id)
    if not resultado:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return resultado