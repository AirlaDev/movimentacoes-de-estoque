from typing import List, Optional
from app.models.movimentacao import Movimentacao, MovimentacaoCreate, TipoMovimentacao
from app.repositories.movimentacao_repository import MovimentacaoRepository
from app.services.produto_service import ProdutoService

class MovimentacaoService:
    def __init__(self):
        self.repository = MovimentacaoRepository()
        self.produto_service = ProdutoService()
    
    def criar_movimentacao(self, movimentacao_data: MovimentacaoCreate) -> Movimentacao:
        produto = self.produto_service.buscar_produto(movimentacao_data.codigoProduto)
        if not produto:
            raise ValueError(f"Produto com código {movimentacao_data.codigoProduto} não encontrado")
        
        if movimentacao_data.tipo == TipoMovimentacao.ENTRADA:
            novo_estoque = produto.estoque + movimentacao_data.quantidade
        else:
            novo_estoque = produto.estoque - movimentacao_data.quantidade
            if novo_estoque < 0:
                raise ValueError("Estoque insuficiente para realizar a saída")
        
        self.produto_service.atualizar_estoque(movimentacao_data.codigoProduto, novo_estoque)
        
        movimentacao = Movimentacao(
            codigoProduto=movimentacao_data.codigoProduto,
            tipo=movimentacao_data.tipo,
            quantidade=movimentacao_data.quantidade,
            descricao=movimentacao_data.descricao,
            estoqueFinal=novo_estoque
        )
        
        return self.repository.criar(movimentacao)
    
    def listar_movimentacoes(self) -> List[Movimentacao]:
        return self.repository.listar_todas()
    
    def buscar_movimentacao(self, id: int) -> Optional[Movimentacao]:
        return self.repository.buscar_por_id(id)

