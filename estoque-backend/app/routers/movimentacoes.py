from fastapi import APIRouter, HTTPException
from typing import List
from app.models.movimentacao import Movimentacao, MovimentacaoCreate
from app.services.movimentacao_service import MovimentacaoService

router = APIRouter()
service = MovimentacaoService()

@router.post("/", response_model=Movimentacao, status_code=201)
def criar_movimentacao(movimentacao: MovimentacaoCreate):
    try:
        return service.criar_movimentacao(movimentacao)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[Movimentacao])
def listar_movimentacoes():
    return service.listar_movimentacoes()

@router.get("/{id}", response_model=Movimentacao)
def buscar_movimentacao(id: int):
    movimentacao = service.buscar_movimentacao(id)
    if not movimentacao:
        raise HTTPException(status_code=404, detail="Movimentação não encontrada")
    return movimentacao

