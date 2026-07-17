# Importações necessárias do FastAPI, manipulação de arquivos estáticos, CORS e sistema
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
import glob

# Inicializa o aplicativo FastAPI
app = FastAPI()

# Definição dos caminhos absolutos para a pasta base e a pasta de figurinhas
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")

# 1. Configura o middleware CORS para liberar requisições de qualquer origem (inclusive o frontend local)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configura o serviço de arquivos estáticos montando a pasta de figurinhas na rota "/imgs"
app.mount("/imgs", StaticFiles(directory=PASTA_IMAGENS), name="imgs")

# Rota raiz ("/") para servir o frontend index.html
@app.get("/")
def obter_home():
    """
    Serve a página principal (index.html) do álbum de figurinhas.
    """
    return FileResponse(os.path.join(PASTA_BASE, "index.html"))

# Rota para servir o style.css
@app.get("/style.css")
def obter_css():
    """
    Serve o arquivo de estilos CSS.
    """
    return FileResponse(os.path.join(PASTA_BASE, "style.css"))

# Rota para servir o app.js
@app.get("/app.js")
def obter_js():
    """
    Serve o arquivo de comportamento JavaScript.
    """
    return FileResponse(os.path.join(PASTA_BASE, "app.js"))

# 3. Lista contendo as 30 figurinhas oficiais do álbum.
# Apenas os ids de 1 a 29 possuem imagens físicas correspondentes no diretório figurinhas/, 
# portanto eles estão ativos. A figurinha 30 ("Você") foi comentada pois não possui imagem local.
figurinhas = [
    {"id": 1, "nome": "Alan Turing", "categoria": "IA", "imagem_url": "/figurinhas/1/imagem"},
    {"id": 2, "nome": "John McCarthy", "categoria": "IA", "imagem_url": "/figurinhas/2/imagem"},
    {"id": 3, "nome": "Sam Altman", "categoria": "IA", "imagem_url": "/figurinhas/3/imagem"},
    {"id": 4, "nome": "Geoffrey Hinton", "categoria": "IA", "imagem_url": "/figurinhas/4/imagem"},
    {"id": 5, "nome": "Yann LeCun", "categoria": "IA", "imagem_url": "/figurinhas/5/imagem"},
    {"id": 6, "nome": "Guido van Rossum", "categoria": "PYTHON", "imagem_url": "/figurinhas/6/imagem"},
    {"id": 7, "nome": "Tim Peters", "categoria": "PYTHON", "imagem_url": "/figurinhas/7/imagem"},
    {"id": 8, "nome": "Raymond Hettinger", "categoria": "PYTHON", "imagem_url": "/figurinhas/8/imagem"},
    {"id": 9, "nome": "Travis Oliphant", "categoria": "PYTHON", "imagem_url": "/figurinhas/9/imagem"},
    {"id": 10, "nome": "Wes McKinney", "categoria": "PYTHON", "imagem_url": "/figurinhas/10/imagem"},
    {"id": 11, "nome": "Edgar F. Codd", "categoria": "BANCO DE DADOS", "imagem_url": "/figurinhas/11/imagem"},
    {"id": 12, "nome": "Larry Ellison", "categoria": "BANCO DE DADOS", "imagem_url": "/figurinhas/12/imagem"},
    {"id": 13, "nome": "Michael Widenius", "categoria": "BANCO DE DADOS", "imagem_url": "/figurinhas/13/imagem"},
    {"id": 14, "nome": "Salvatore Sanfilippo", "categoria": "BANCO DE DADOS", "imagem_url": "/figurinhas/14/imagem"},
    {"id": 15, "nome": "Eliot Horowitz", "categoria": "BANCO DE DADOS", "imagem_url": "/figurinhas/15/imagem"},
    {"id": 16, "nome": "Linus Torvalds", "categoria": "SISTEMAS OPERACIONAIS", "imagem_url": "/figurinhas/16/imagem"},
    {"id": 17, "nome": "Dennis Ritchie", "categoria": "SISTEMAS OPERACIONAIS", "imagem_url": "/figurinhas/17/imagem"},
    {"id": 18, "nome": "Richard Stallman", "categoria": "SISTEMAS OPERACIONAIS", "imagem_url": "/figurinhas/18/imagem"},
    {"id": 19, "nome": "Bill Gates", "categoria": "SISTEMAS OPERACIONAIS", "imagem_url": "/figurinhas/19/imagem"},
    {"id": 20, "nome": "Steve Jobs", "categoria": "SISTEMAS OPERACIONAIS", "imagem_url": "/figurinhas/20/imagem"},
    {"id": 21, "nome": "Paulo Silveira", "categoria": "BRASIL", "imagem_url": "/figurinhas/21/imagem"},
    {"id": 22, "nome": "Guilherme Silveira", "categoria": "BRASIL", "imagem_url": "/figurinhas/22/imagem"},
    {"id": 23, "nome": "Gustavo Guanabara", "categoria": "BRASIL", "imagem_url": "/figurinhas/23/imagem"},
    {"id": 24, "nome": "Maurício Aniche", "categoria": "BRASIL", "imagem_url": "/figurinhas/24/imagem"},
    {"id": 25, "nome": "Andre David", "categoria": "BRASIL", "imagem_url": "/figurinhas/25/imagem"},
    {"id": 26, "nome": "Guilherme Lima", "categoria": "BRASIL", "imagem_url": "/figurinhas/26/imagem"},
    {"id": 27, "nome": "Gi Space Coding", "categoria": "BRASIL", "imagem_url": "/figurinhas/27/imagem"},
    {"id": 28, "nome": "Vinicius Neves", "categoria": "BRASIL", "imagem_url": "/figurinhas/28/imagem"},
    {"id": 29, "nome": "Rafaela Ballerini", "categoria": "BRASIL", "imagem_url": "/figurinhas/29/imagem"},
    {"id": 30, "nome": "Você", "categoria": "BRASIL", "imagem_url": "/figurinhas/30/imagem"}
]

# 4. Endpoint GET "/figurinhas" para retornar a lista de figurinhas ativas
@app.get("/figurinhas")
def listar_figurinhas():
    """
    Retorna a lista completa de dados das figurinhas ativas.
    """
    return figurinhas

# 5. Endpoint GET "/figurinhas/{id}/imagem" para buscar e servir a imagem correspondente de forma dinâmica
@app.get("/figurinhas/{id}/imagem")
def obter_imagem_figurinha(id: int):
    """
    Busca o arquivo de imagem na pasta 'figurinhas' cujo nome comece com o ID especificado.
    Usa glob para encontrar arquivos independente da extensão (.jpg, .png, .webp, .avif).
    Se não encontrar, retorna erro 404 HTTP.
    """
    # Define o padrão de busca com glob (ex: "01[!0-9]*" para buscar id 1)
    padrao_busca = os.path.join(PASTA_IMAGENS, f"{id:02d}[!0-9]*")
    arquivos_encontrados = glob.glob(padrao_busca)
    
    # Se nenhum arquivo corresponder ao padrão, lança erro 404
    if not arquivos_encontrados:
        raise HTTPException(status_code=404, detail="Imagem da figurinha não encontrada")
    
    # Retorna o primeiro arquivo correspondente encontrado usando FileResponse
    caminho_imagem = arquivos_encontrados[0]
    return FileResponse(caminho_imagem)
