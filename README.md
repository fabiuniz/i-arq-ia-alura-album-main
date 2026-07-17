# Alura Album - Copa do Mundo Tech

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
