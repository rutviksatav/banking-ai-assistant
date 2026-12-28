# Banking AI Assistant

An open-source agentic AI banking assistant built with Python,
FastAPI, Agno, MCP and PostgreSQL.

The goal is to learn and implement production-oriented AI engineering
concepts by gradually building a banking customer support system.

## Architecture

```mermaid
flowchart LR
    CLI[Chat CLI] <--> Agent[Agno Agent]
    Agent <--> LLM[Groq LLM]
    Agent <--> MCP[Accounts MCP Server]
    MCP <--> API[FastAPI]
    API --> Repo[Repositories]
    Repo <--> DB[(PostgreSQL)]
```

See [Architecture Documentation](docs/architecture.md) for the
detailed architecture, request lifecycle and database design.

## Current Features

- AI-powered banking assistant
- Customer account retrieval
- Account balance enquiries
- Transaction history API
- MCP-based tool integration
- Persistent PostgreSQL database
- Database migrations and synthetic data
- Automated testing and continuous integration

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python 3.12 |
| Backend | FastAPI |
| Agent framework | Agno |
| LLM | Groq |
| MCP | FastMCP |
| Database | PostgreSQL / Neon |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Testing | Pytest |
| Code quality | Ruff |
| CI | GitHub Actions |

## Getting Started

### 1. Prerequisites

- Python 3.12
- Git
- PostgreSQL database or a Neon account
- Groq API key

Docker is not required.

### 2. Clone the repository

```bash
git clone https://github.com/rutviksatav/banking-ai-assistant.git
cd banking-ai-assistant
```

### 3. Create a virtual environment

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

### 4. Install dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### 5. Configure environment variables

macOS / Linux:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Configure the following values in `.env`:

| Variable | Description |
|---|---|
| DATABASE_URL | PostgreSQL connection string |
| GROQ_API_KEY | Your Groq API key |
| GROQ_MODEL_ID | Groq model identifier |
| DEMO_CUSTOMER_ID | Synthetic customer identity |

For a hosted PostgreSQL database, use [Neon](https://neon.tech/).

Use your own isolated development database and credentials.

Example Neon connection string:

```text
postgresql+psycopg://USER:PASSWORD@HOST/DBNAME?sslmode=require
```

Preserve any additional connection parameters provided by Neon.

Get a Groq API key from [Groq Console](https://console.groq.com/).

Never commit your `.env` file.

### 6. Initialize the database

```bash
python -m backend.scripts.setup_db
```

This applies database migrations and inserts synthetic banking data.

## Running the Application

Open three terminals from the repository root.
Activate the virtual environment in each terminal.

### Terminal 1 - Banking API

```bash
python -m uvicorn backend.app.main:app --reload
```

Swagger UI: http://127.0.0.1:8000/docs

### Terminal 2 - Accounts MCP Server

```bash
python -m backend.app.mcp_servers.accounts.server
```

MCP endpoint: http://127.0.0.1:8001/mcp

### Terminal 3 - AI Assistant

```bash
python -m backend.scripts.chat
```

Example questions:

- What bank accounts do I have?
- What is my savings account balance?
- What is my current account balance?

Type `exit` to close the assistant.

Stop the API and MCP servers using Ctrl+C.

## Project Structure

```text
banking-ai-assistant/
├── .github/             # GitHub Actions
├── backend/
│   ├── app/
│   │   ├── agents/      # AI agents
│   │   ├── api/         # REST APIs
│   │   ├── core/        # Shared configuration
│   │   ├── mcp_servers/ # MCP servers and tools
│   │   ├── models/      # Database models
│   │   ├── repositories/# Database queries
│   │   └── schemas/     # Data validation
│   ├── scripts/         # Developer utilities
│   └── tests/           # Automated tests
├── docs/                # Architecture documentation
├── migrations/          # Database migrations
├── .env.example
├── pyproject.toml
├── requirements.in
├── requirements.txt
└── README.md
```

## Testing

Run automated tests:

```bash
python -m pytest
```

Check code quality:

```bash
python -m ruff check .
python -m ruff format --check .
python -m pip check
```

Manually verify MCP connectivity while both servers are running:

```bash
python -m backend.scripts.check_mcp
```

Automated tests do not require live Groq or PostgreSQL credentials.

## Roadmap

- [x] Backend foundation
- [x] PostgreSQL database foundation
- [x] Banking REST APIs
- [x] Agno Accounts Agent
- [x] Accounts MCP Server
- [ ] Authentication and authorization
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] ML-based intent classification
- [ ] Multi-agent orchestration
- [ ] Agent memory and caching
- [ ] Frontend
- [ ] Observability and evaluation
- [ ] Security hardening
- [ ] Production deployment

## Security Notice

This is a development-only learning project.

It uses synthetic banking data and a simulated customer identity.
Real authentication is not yet implemented.

Do not use real customer information or expose the application
to the public internet.

## Contributing

Contributions are welcome.

See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines.

## License

Apache License 2.0.
See [LICENSE](LICENSE).

## Authentication and Authorization

The application uses simple JWT-based authentication.

- Password hashing with Argon2id.
- Short-lived JWT access tokens.
- Role-based authorization.
- Customer-level account ownership validation.
- Authenticated MCP communication.

### Create a demo user

After applying the database migrations, configure a strong,
unique JWT_SECRET_KEY in your local .env file.

Run:

    python -m backend.scripts.create_demo_user

Start FastAPI, the Accounts MCP Server, and the CLI chat.
The CLI prompts for credentials before connecting to the agent.

Authentication tokens are propagated through HTTP headers
and are not included in LLM prompts or tool arguments.

This authentication implementation is intended for local
development with synthetic banking data. Production identity
management, TLS, rate limiting and token revocation are deferred.
