# Banking AI Assistant

An open-source agentic AI banking assistant built with Python, FastAPI, Agno, MCP and PostgreSQL.

The project aims to demonstrate how an AI-powered banking assistant can evolve from a simple proof of concept into a secure, scalable, production-ready application.

## Project Objectives

- Build a modular agentic AI application.
- Implement domain-specific agents and MCP servers.
- Integrate banking APIs with large language models.
- Implement Retrieval-Augmented Generation (RAG).
- Support persistent agent memory and conversation history.
- Learn authentication, authorization, security, testing and observability.
- Enable open-source collaboration.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.12 |
| Backend | FastAPI |
| Agent framework | Agno |
| LLM provider | Groq |
| MCP framework | FastMCP |
| Database | PostgreSQL / Neon |
| ORM | SQLAlchemy |
| Database migrations | Alembic |
| Database driver | Psycopg |
| Validation | Pydantic |
| Testing | Pytest |
| Linting and formatting | Ruff |
| CI/CD | GitHub Actions |
| Dependency management | pip and pip-tools |

## Current Architecture

```mermaid
flowchart TD
    U[Customer CLI] --> A[Accounts Agent - Agno]
    A <--> L[Groq LLM]
    A --> M[MCP Client]
    M --> S[Accounts MCP Server]
    S --> T[Banking Tools]
    T --> F[FastAPI Banking APIs]
    F --> R[SQLAlchemy Repositories]
    R --> D[(PostgreSQL / Neon)]
```

## Current Features

- Customer and account data management.
- Account balance enquiries.
- Transaction history and pagination.
- Account ownership filtering.
- Read-only banking APIs.
- Agno agent integration.
- MCP tool discovery and execution.
- Persistent PostgreSQL storage.
- Centralized exception handling.
- Automated testing and CI checks.

## Prerequisites

- Python 3.12
- Git
- A PostgreSQL database or free Neon account
- A Groq API key

Docker is not required.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/rutviksatav/banking-ai-assistant.git
cd banking-ai-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

### 4. Configure the environment

macOS / Linux:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Configure the following variables in `.env`:

```dotenv
DATABASE_URL=postgresql+psycopg://username:password@hostname/database
GROQ_API_KEY=your_api_key
GROQ_MODEL_ID=openai/gpt-oss-20b
BANKING_API_URL=http://127.0.0.1:8000/api/v1
ACCOUNTS_MCP_URL=http://127.0.0.1:8001/mcp
```

Never commit `.env` or real credentials.

### 5. Configure PostgreSQL

Choose one of the following options.

**Option A: Neon PostgreSQL (recommended for easy onboarding)**

1. Create a free account at https://console.neon.tech/.
2. Create a PostgreSQL project.
3. Create an isolated development branch or database.
4. Copy the direct database connection string.
5. Replace `postgresql://` with `postgresql+psycopg://`.
6. Preserve the supplied SSL connection parameters.
7. Set the connection string as `DATABASE_URL` in `.env`.

**Option B: Native PostgreSQL**

Install PostgreSQL on your operating system, create a dedicated database and user, and configure the corresponding connection string.

Each developer should use an isolated development database.

### 6. Configure Groq

Create an API key at https://console.groq.com/keys and configure `GROQ_API_KEY` in `.env`.

### 7. Run database migrations

```bash
alembic upgrade head
```

### 8. Seed synthetic banking data

```bash
python -m backend.scripts.seed_data
```

## Running the Application

Open three terminals in the project root and activate the virtual environment in each.

### Terminal 1 — FastAPI backend

```bash
python -m uvicorn backend.app.main:app --reload
```

Swagger UI: http://127.0.0.1:8000/docs

### Terminal 2 — Accounts MCP server

```bash
python -m backend.app.mcp_servers.accounts.server
```

MCP endpoint: http://127.0.0.1:8001/mcp

### Terminal 3 — Banking AI agent

```bash
python -m backend.scripts.test_agent
```

Example queries:

- What is my savings account balance?
- What is my total account balance?
- What accounts do I have?

## Banking REST APIs

The backend provides read-only banking endpoints for retrieving customer accounts, balances and transaction history.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/accounts` | List customer accounts |
| GET | `/api/v1/accounts/{account_number}/balance` | Retrieve account balance |
| GET | `/api/v1/accounts/{account_number}/transactions` | Retrieve transaction history |

### API Features

- SQLAlchemy repository pattern.
- FastAPI dependency injection.
- Pydantic response validation.
- Account ownership filtering.
- Transaction pagination.
- Centralized exception handling.
- Automated API testing.

## Testing

Run all automated tests:

```bash
pytest -v
```

Test the running MCP server:

```bash
python -m backend.scripts.test_mcp
```

Run code quality checks:

```bash
ruff check .
ruff format --check .
python -m pip check
```

## Development Roadmap

- [x] Backend and repository foundation
- [x] PostgreSQL database foundation
- [x] Banking REST APIs
- [x] Agno agent foundation
- [x] Accounts MCP server integration
- [x] Docker-independent development
- [ ] Authentication and authorization
- [ ] RAG and pgvector integration
- [ ] ML-based query classification
- [ ] Multi-agent orchestration
- [ ] Persistent agent memory and sessions
- [ ] Banking service workflows and frontend
- [ ] Observability and agent evaluation
- [ ] Security hardening

## Planned Persistence Architecture

PostgreSQL will serve as the primary persistence layer for:

- Structured banking records.
- Semi-structured JSONB data.
- Agent sessions and conversation history.
- Agent memory and shared state.
- Document metadata and extracted text.
- Vector embeddings using pgvector.

These additional persistence capabilities will be implemented in future development phases.

## Security Notice

The current proof of concept uses synthetic banking data and a simulated customer identity.

Real authentication and authorization are not yet implemented. Do not expose this application publicly or use real customer data.

## Contributing

Contributions are welcome. Please refer to [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines.

## License

This project is licensed under the Apache License 2.0. See [LICENSE](LICENSE) for details.
