from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from typing import Optional

class TipoMovimentacao(str, Enum):
    ENTRADA = "ENTRADA"
    SAIDA = "SAIDA"

class Movimentacao(BaseModel):
    id: Optional[int] = None
    codigoProduto: int
    tipo: TipoMovimentacao
    quantidade: int
    descricao: str
    dataMovimentacao: Optional[datetime] = None
    estoqueFinal: Optional[int] = None

class MovimentacaoCreate(BaseModel):
    codigoProduto: int
    tipo: TipoMovimentacao
    quantidade: int
    descricao: str

