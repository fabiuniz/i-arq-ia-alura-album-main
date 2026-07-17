# Importações necessárias do FastAPI, do módulo de arquivos estáticos e do sistema operacional (os)
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os

# Cria a instância principal da aplicação FastAPI
app = FastAPI()

# Define o caminho base onde o arquivo main.py está localizado
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))

# Define o caminho absoluto para a pasta onde as imagens das figurinhas estão armazenadas
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")

# Configura o FastAPI para servir arquivos estáticos da pasta de figurinhas
# Monta a pasta no caminho "/imgs", permitindo acessar as imagens através de URLs como "/imgs/nome-da-imagem.jpg"
app.mount("/imgs", StaticFiles(directory=PASTA_IMAGENS), name="imgs")

# Lista contendo os dados das figurinhas de exemplo com suas respectivas URLs de imagem
figurinhas = [
    {
        "id": 1,
        "nome": "Alan Turing",
        "categoria": "IA",
        "imagem_url": "/imgs/01-alan-turing.jpg"
    },
    {
        "id": 2,
        "nome": "John McCarthy",
        "categoria": "IA",
        "imagem_url": "/imgs/02-john-mccarthy.jpg"
    }
]

# Endpoint GET "/figurinhas" para listar as figurinhas cadastradas
@app.get("/figurinhas")
def listar_figurinhas():
    """
    Retorna a lista de figurinhas cadastradas, incluindo as informações básicas
    e a URL estática de acesso à imagem de cada uma.
    """
    return figurinhas
