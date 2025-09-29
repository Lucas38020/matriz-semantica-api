from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI()


class InputMatriz(BaseModel):
    keyword: str
    referencia: Optional[str] = None


@app.post("/api/matriz-semantica")
def gerar_matriz_semantica(dados: InputMatriz):
    keyword = dados.keyword.lower()

    # MOCK: exemplo de resposta (você pode substituir depois com LLM real)
    return {
        "entidades_nucleo": [
            {"entidade": keyword, "tipo": "Thing", "papel": "Tema central", "prioridade": "A"},
            {"entidade": "direito de família", "tipo": "Role", "papel": "Área de atuação", "prioridade": "A"},
        ],
        "entidades_suporte": [
            {"entidade": "divórcio", "tipo": "Action", "associacoes": ["advogado", "família"]},
            {"entidade": "guarda", "tipo": "Action", "associacoes": ["filhos", "pensão"]},
        ],
        "relacoes": [
            {"sujeito": keyword, "predicado": "atua em", "objeto": "direito de família"},
            {"sujeito": "advogado", "predicado": "atua com", "objeto": "divórcios"}
        ],
        "variacoes_lexicais": [
            "especialista", "referência", "profissional", "atuação", "área", "advogado", "jurídico"
        ],
        "ngrams": {
            "2gram": ["direito de", "advogado especialista"],
            "3gram": ["advogado de família", "direito de família em"]
        },
        "quadro_consistencia": {
            "canonicos": ["advogado de família", "direito de família"],
            "evitar": ["advogado familiar", "jurista"]
        }
    }
