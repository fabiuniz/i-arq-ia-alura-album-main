<!--
Label: 🏆 Alura Album: Copa do Mundo Tech - Plataforma Interativa de Figurinhas Virtuais
Description: 🌍 Descrição do projeto: Desenvolvimento de um álbum de figurinhas virtual e interativo focado em grandes personalidades da tecnologia nacional e internacional, conectando um frontend imersivo a uma API dinâmica em FastAPI.
technical_requirement: Lógica de Programação, Estrutura de Dados, Networking, Inglês Técnico, Resolução de Problemas.
skills: Aprendizado Contínuo, Design de Sistemas Escaláveis, Metodologias Ágeis (Scrum/Kanban), DevOps e CI/CD, Pensamento Crítico e Análise, Comunicação Interpessoal, Autogestão de Tempo, Liderança e Mentoria.
professions: Desenvolvedor(a) Full Stack, Engenheiro(a) de Dados, Cientista de Dados, Engenheiro(a) de DevOps, Especialista em Cibersegurança, Arquiteto(a) de Software, Gerente de Produto (PM).
Tags: Fund, Dev, Skils
path_hook: hookfigma.hook12, hookfigma.hook7, hookfigma.hook13
-->
# Alura Album - Copa do Mundo Tech

![Screenshot do Projeto](./images/screenshot.png)

Este projeto é um **álbum de figurinhas virtual e interativo** que homenageia grandes personalidades da tecnologia, tanto internacionais (pioneiros da IA, Python, Bancos de Dados e Sistemas Operacionais) quanto nacionais (educadores e criadores de conteúdo de tecnologia do Brasil).

## 🚀 Objetivo do Projeto
O objetivo principal é criar uma experiência rica e imersiva para o usuário colecionar figurinhas digitais. O projeto conecta um frontend web interativo (com efeito físico de virar páginas) a um backend (API) para carregar dinamicamente as imagens das figurinhas nos slots corretos do álbum.

---

## 📁 Estrutura e Funcionalidade dos Arquivos

O projeto é composto por três arquivos principais no frontend:

### 1. 📄 [index.html](index.html)
* **Função**: Define a estrutura semântica e o conteúdo do álbum.
* **Detalhes**:
  * Contém a marcação HTML de cada página do álbum (Capa, Páginas de categorias de tecnologia, Contracapa).
  * Define os "slots" (`.sticker-slot`) onde as figurinhas (imagens) serão coladas.
  * Importa a biblioteca externa `page-flip` via CDN para habilitar o efeito físico de virada de folha.
  * Importa os estilos ([style.css](style.css)) e a lógica ([app.js](app.js)).

### 2. 🎨 [style.css](style.css)
* **Função**: Responsável por toda a parte visual, design responsivo, animações e efeitos estéticos.
* **Detalhes**:
  * Utiliza variáveis CSS (`:root`) para gerenciar a paleta de cores (agora personalizada com tons de magenta).
  * Estiliza as páginas do livro com profundidade 3D, sombras realistas e transições.
  * Cria efeitos visuais modernos, como o efeito de "glitch" na capa, badges tecnológicos e slots vazios com design futurista.
  * Garante que o álbum seja responsivo em diferentes resoluções.

### 3. ⚙️ [app.js](app.js)
* **Função**: Controla a interatividade do álbum e a comunicação com o servidor de dados.
* **Detalhes**:
  * **Integração com API**: Faz requisições assíncronas (`fetch`) para a API backend (`http://localhost:8000/figurinhas`) para obter os dados das figurinhas e preencher os slots correspondentes dinamicamente.
  * **Efeito PageFlip**: Inicializa e configura a biblioteca `St.PageFlip`, gerenciando a navegação por setas, teclado (setas esquerda/direita) e gestos de arrastar páginas.
  * **Efeitos Sonoros**: Utiliza a *Web Audio API* para sintetizar em tempo real um som realista de folha de papel sendo virada (com controle de ativar/desativar som no cabeçalho).

---

## 🛠️ Tecnologias Utilizadas
* **HTML5** (Estrutura semântica)
* **CSS3** (Variáveis, Gradientes, Animações 3D)
* **JavaScript Moderno (ES6+)** (Consumo de API assíncrona, Web Audio API)
* **St.PageFlip Library** (Efeito de virada de página físico)

---

## ⚙️ Como Executar o Projeto

Siga os passos abaixo para rodar o backend e o frontend integrados localmente:

### 1. Criar e Ativar o Ambiente Virtual (venv)
No diretório raiz do projeto, crie e ative o ambiente virtual para gerenciar as dependências:

* **No Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  ```
* **No Windows (Prompt de Comando - cmd):**
  ```cmd
  python -m venv .venv
  .\.venv\Scripts\activate.bat
  ```
* **No Linux/macOS / Git Bash:**
  ```bash
  python -m venv .venv
  source .venv/Scripts/activate
  ```

### 2. Instalar as Dependências
Com o ambiente virtual ativado, instale as dependências necessárias do FastAPI e Uvicorn:
```bash
pip install fastapi uvicorn
```

### 3. Iniciar o Servidor FastAPI
Execute o comando abaixo para subir a API e servir o frontend:
```bash
uvicorn main:app --reload
```

### 4. Acessar o Álbum no Navegador
Com o servidor rodando, abra o endereço abaixo no seu navegador para interagir com o álbum em magenta:
👉 **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

* **API de Figurinhas:** [http://127.0.0.1:8000/figurinhas](http://127.0.0.1:8000/figurinhas)
* **Documentação Swagger:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)


### 💡 Os Principais Insights Chaves

| Pergunta | Resposta | Insights Acionáveis |
| :--- | :--- | :--- |
| O projeto utiliza arquivos estáticos fixos para renderizar as imagens das figurinhas? | **Não** | O uso de requisições assíncronas para a rota `/figurinhas` flexibiliza mudanças no banco ou dados sem alterar a interface. |
| Os efeitos sonoros exigem arquivos `.mp3` ou `.wav` hospedados? | **Não** | A *Web Audio API* sintetiza o áudio via código diretamente no browser do cliente, reduzindo tráfego e latência de rede. |
| A aplicação pode ser testada e expandida facilmente por outros programadores? | **Sim** | A inclusão automática da rota `/docs` (Swagger) pelo FastAPI simplifica a análise, depuração e simulação das rotas. |

---

### 📖 Jargões e Termos Relevantes

| Termo / Jargão | Explicação Concisa |
| :--- | :--- |
| **Ambiente Virtual (venv)** | Diretório isolado do Python que permite instalar pacotes e dependências específicos para um projeto sem afetar o sistema global. |
| **Efeito Glitch** | Distorção estética intencional em interfaces visuais para simular falhas tecnológicas charmosas de estilo "cyberpunk". |
| **Web Audio API** | Subsistema poderoso do navegador usado para controlar, processar e sintetizar áudio programaticamente em aplicações web. |
| **Uvicorn** | Servidor de rede ultrarrápido do tipo ASGI, essencial para executar e gerenciar projetos construídos sobre o framework FastAPI. |

🚀 Agradeço a todos os desenvolvedores e à comunidade Alura por impulsionarem o ecossistema tech nacional! Parabéns a todos os criadores de conteúdo envolvidos na criação e compartilhamento deste ecossistema imersivo!

Data de finalização do documento: 17/07/2026