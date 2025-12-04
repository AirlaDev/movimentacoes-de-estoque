from pydantic import BaseModel

class Produto(BaseModel):
    codigoProduto: int
    descricaoProduto: str
    estoque: int

