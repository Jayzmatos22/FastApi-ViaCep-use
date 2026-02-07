from fastapi import APIRouter
import httpx

router = APIRouter()

# Função lógica (sem decorador)
async def search_cep_logic(cep: str):
    url = f"https://viacep.com.br/ws/{cep}/json/"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        if response.status_code == 200:
            return response.json()
        return {"error": "CEP não encontrado"}

# A Rota usando o ROUTER
@router.get("/endereco/{cep}")
async def search_route(cep: str):
    dados = await search_cep_logic(cep)
    print(f"\n--- DADOS RECEBIDOS: {dados} ---\n") 
    return dados