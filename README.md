Sistema completo para gerenciamento de movimentações de estoque com backend em Python/FastAPI e frontend em Next.js/React/TypeScript.


## Funcionalidades

- ✅ Listar produtos em estoque
- ✅ Criar movimentações de entrada e saída
- ✅ Visualizar histórico de movimentações
- ✅ Cada movimentação possui:
  - Número identificador único
  - Descrição da movimentação
  - Retorno da quantidade final do estoque

## Arquitetura

### Backend (MVC)

- **Routers** (Endpoints): Define as rotas da API (`app/routers/`)
- **Services** (Regras de Negócio): Contém a lógica de negócio (`app/services/`)
- **Repositories** (CRUD): Gerencia o acesso aos dados (`app/repositories/`)
- **Models**: Define os modelos de dados (`app/models/`)

### Frontend

- Next.js 14 com App Router
- React 18
- TypeScript
- Axios para requisições HTTP

## Produtos Iniciais

O sistema vem pré-configurado com os seguintes produtos:

- Caneta Azul (Código: 101) - Estoque: 150
- Caderno Universitário (Código: 102) - Estoque: 75
- Borracha Branca (Código: 103) - Estoque: 200
- Lápis Preto HB (Código: 104) - Estoque: 320
- Marcador de Texto Amarelo (Código: 105) - Estoque: 90

## Tecnologias Utilizadas

### Backend
- Python 3.x
- FastAPI
- Pydantic
- Uvicorn

### Frontend
- Next.js 14
- React 18
- TypeScript
- Axios

