# Importa a classe FastAPI do módulo fastapi
from fastapi import FastAPI

# Cria a instância principal da aplicação FastAPI
app = FastAPI()

# 1. Endpoint principal: retorna uma mensagem de boas-vindas simples
@app.get("/")
def hello_world():
    """
    Endpoint inicial da API.
    Retorna uma mensagem de saudação em formato JSON.
    """
    return {"mensagem": "Olá, mundo! 🌍"}

# 2. Endpoint de figurinhas: retorna uma lista com figurinhas de exemplo
@app.get("/figurinhas")
def listar_figurinhas():
    """
    Endpoint que retorna as figurinhas cadastradas.
    Atualmente retorna 2 figurinhas de exemplo na categoria 'IA'.
    """
    figurinhas_exemplo = [
        {"id": 1, "nome": "Alan Turing", "categoria": "IA"},
        {"id": 2, "nome": "John McCarthy", "categoria": "IA"}
    ]
    return figurinhas_exemplo
