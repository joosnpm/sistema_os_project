from fastapi import APIRouter, HTTPException
from typing import List
from modules.funcionario import schemas, service

router = APIRouter(prefix="/funcionarios", tags=["Funcionários"])
svc = service.FuncionarioService()

@router.post("/", response_model=schemas.Funcionario, status_code=201)
def criar_funcionario(dados: schemas.FuncionarioCreate):
    return svc.criar_funcionario(dados)

@router.get("/", response_model=List[schemas.Funcionario])
def listar_funcionarios():
    return svc.listar_todos()

@router.get("/{id}", response_model=schemas.Funcionario)
def buscar_funcionario(id: int):
    item = svc.buscar_por_id(id)
    if not item:
        raise HTTPException(status_code=404, detail="Funcionário não encontrado")
    return item

@router.put("/{id}", response_model=schemas.Funcionario)
def atualizar_funcionario(id: int, dados: schemas.FuncionarioUpdate):
    item = svc.atualizar_funcionario(id, dados)
    if not item:
        raise HTTPException(status_code=404, detail="Funcionário não encontrado")
    return item

@router.post("/{id}/desativar")
def desativar_funcionario(id: int):
    res = svc.desativar_funcionario(id)
    if not res:
        raise HTTPException(status_code=404, detail="Funcionário não encontrado")
    return res