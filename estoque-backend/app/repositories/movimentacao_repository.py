from typing import List, Optional
from app.models.movimentacao import Movimentacao
from datetime import datetime
import json
import os

class MovimentacaoRepository:
    def __init__(self):
        self.data_file = "app/data/movimentacoes.json"
        self._ensure_data_file()
    
    def _ensure_data_file(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        if not os.path.exists(self.data_file):
            with open(self.data_file, "w", encoding="utf-8") as f:
                json.dump({"movimentacoes": []}, f, ensure_ascii=False, indent=2)
    
    def _load_data(self) -> dict:
        with open(self.data_file, "r", encoding="utf-8") as f:
            return json.load(f)
    
    def _save_data(self, data: dict):
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def _get_next_id(self) -> int:
        data = self._load_data()
        movimentacoes = data.get("movimentacoes", [])
        if not movimentacoes:
            return 1
        return max(mov["id"] for mov in movimentacoes) + 1
    
    def criar(self, movimentacao: Movimentacao) -> Movimentacao:
        data = self._load_data()
        movimentacao.id = self._get_next_id()
        movimentacao.dataMovimentacao = datetime.now()
        
        mov_dict = movimentacao.model_dump()
        mov_dict["dataMovimentacao"] = movimentacao.dataMovimentacao.isoformat()
        mov_dict["tipo"] = movimentacao.tipo.value
        
        data["movimentacoes"].append(mov_dict)
        self._save_data(data)
        return movimentacao
    
    def listar_todas(self) -> List[Movimentacao]:
        data = self._load_data()
        movimentacoes = []
        for mov_dict in data.get("movimentacoes", []):
            mov_dict["dataMovimentacao"] = datetime.fromisoformat(mov_dict["dataMovimentacao"])
            movimentacoes.append(Movimentacao(**mov_dict))
        return movimentacoes
    
    def buscar_por_id(self, id: int) -> Optional[Movimentacao]:
        movimentacoes = self.listar_todas()
        for mov in movimentacoes:
            if mov.id == id:
                return mov
        return None

