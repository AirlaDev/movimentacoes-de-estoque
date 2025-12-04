from typing import List, Optional
from app.models.produto import Produto
import json
import os

class ProdutoRepository:
    def __init__(self):
        self.data_file = "app/data/estoque.json"
        self._ensure_data_file()
    
    def _ensure_data_file(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            initial_data = {
                "estoque": [
                    {"codigoProduto": 101, "descricaoProduto": "Caneta Azul", "estoque": 150},
                    {"codigoProduto": 102, "descricaoProduto": "Caderno Universitário", "estoque": 75},
                    {"codigoProduto": 103, "descricaoProduto": "Borracha Branca", "estoque": 200},
                    {"codigoProduto": 104, "descricaoProduto": "Lápis Preto HB", "estoque": 320},
                    {"codigoProduto": 105, "descricaoProduto": "Marcador de Texto Amarelo", "estoque": 90}
                ]
            }
            with open(self.data_file, "w", encoding="utf-8") as f:
                json.dump(initial_data, f, ensure_ascii=False, indent=2)
    
    def _load_data(self) -> dict:
        with open(self.data_file, "r", encoding="utf-8") as f:
            return json.load(f)
    
    def _save_data(self, data: dict):
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def listar_todos(self) -> List[Produto]:
        data = self._load_data()
        return [Produto(**produto) for produto in data["estoque"]]
    
    def buscar_por_codigo(self, codigo: int) -> Optional[Produto]:
        produtos = self.listar_todos()
        for produto in produtos:
            if produto.codigoProduto == codigo:
                return produto
        return None
    
    def atualizar_estoque(self, codigo: int, novo_estoque: int) -> bool:
        data = self._load_data()
        for produto in data["estoque"]:
            if produto["codigoProduto"] == codigo:
                produto["estoque"] = novo_estoque
                self._save_data(data)
                return True
        return False

