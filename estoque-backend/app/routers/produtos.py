from fastapi import APIRouter, HTTPException
from typing import List
from app.models.produto import Produto
from app.services.produto_service import ProdutoService

router = APIRouter()
service = ProdutoService()

@router.get("/", response_model=List[Produto])
def listar_produtos():
    return service.listar_produtos()

@router.get("/{codigo}", response_model=Produto)
def buscar_produto(codigo: int):
    produto = service.buscar_produto(codigo)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return produto

