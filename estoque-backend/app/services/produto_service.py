from typing import List, Optional
from app.models.produto import Produto
from app.repositories.produto_repository import ProdutoRepository

class ProdutoService:
    def __init__(self):
        self.repository = ProdutoRepository()
    
    def listar_produtos(self) -> List[Produto]:
        return self.repository.listar_todos()
    
    def buscar_produto(self, codigo: int) -> Optional[Produto]:
        return self.repository.buscar_por_codigo(codigo)
    
    def atualizar_estoque(self, codigo: int, novo_estoque: int) -> bool:
        produto = self.repository.buscar_por_codigo(codigo)
        if not produto:
            return False
        return self.repository.atualizar_estoque(codigo, novo_estoque)

