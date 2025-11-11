**🇺🇸 EN:**

# FastAPI Example Project

This project is a simple FastAPI application template with some essentials for a quickstart.

## Features

- Example RESTful API endpoints
- SQLModel + SQLite for modeling and persistence
- Dependency injection via FastAPI
- Separated concerns: API, services, schemas, models

## Getting Started

1. **Install dependencies**

```
pip install -r requirements.txt
```

2. **Set environment variables**

Create a `.env` file and configure your `DATABASE_URL` (SQLite by default).

3. **Run the application**

```
uvicorn main:app --reload

or, if you have installed fastapi[standard]:

fastapi dev app/main.py
```

## API Endpoints

- `GET /api/v1/examples` — List all examples
- `POST /api/v1/examples` — Create a new example
- `GET /api/v1/examples/{example_id}` — Get single example
- `PUT /api/v1/examples/{example_id}` — Update an example
- `DELETE /api/v1/examples/{example_id}` — Delete an example
- `GET /api/v1/hello-world` — Health check

## Project Structure

```
app/
  api/         # API route definitions
  core/        # Config and database setup
  domain/      # Models, schemas, and services
main.py        # Application entrypoint
```


 **🇧🇷 PT-BR:**

# Projeto Exemplo FastAPI

Este projeto é um template simples de aplicação FastAPI com alguns recursos essenciais para um início rápido.

## Funcionalidades

- Endpoints RESTful de exemplo
- SQLModel + SQLite para modelagem e persistência
- Injeção de dependências via FastAPI
- Separação de responsabilidades: API, serviços, schemas, modelos

## Como Começar

1. **Instale as dependências**

```
pip install -r requirements.txt
```

2. **Configure as variáveis de ambiente**

Crie um arquivo `.env` e configure seu `DATABASE_URL` (SQLite por padrão).

3. **Execute a aplicação**

```
uvicorn main:app --reload

ou, se você instalou fastapi[standard]:

fastapi dev app/main.py
```

## Endpoints da API

- `GET /api/v1/examples` — Listar todos os exemplos
- `POST /api/v1/examples` — Criar um novo exemplo
- `GET /api/v1/examples/{example_id}` — Obter um exemplo pelo id
- `PUT /api/v1/examples/{example_id}` — Atualizar um exemplo
- `DELETE /api/v1/examples/{example_id}` — Deletar um exemplo
- `GET /api/v1/hello-world` — Verificação de saúde

## Estrutura do Projeto

```
app/
  api/         # Definições de rotas da API
  core/        # Configuração e setup do banco de dados
  domain/      # Modelos, schemas e serviços
main.py        # Ponto de entrada da aplicação
```

"""
