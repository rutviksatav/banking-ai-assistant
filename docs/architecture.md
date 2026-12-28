# Banking AI Assistant - Architecture

## Overview

Banking AI Assistant is an open-source learning project
for building an agentic banking customer support system.

The project follows a modular, layered architecture
with simple object-oriented Python components.

## Current System Architecture

```mermaid
flowchart TD
    User[Customer] <--> CLI[Python Chat CLI]
    CLI <--> Agent[Agno Accounts Agent]
    Agent <--> LLM[Groq LLM]
    Agent <--> MCPClient[MCP Client]
    MCPClient <-->|Streamable HTTP| MCP[Accounts MCP Server]

    subgraph MCPTools[Banking Tools]
        Accounts[get_accounts]
        Balance[get_account_balance]
    end

    MCP --> MCPTools
    MCPTools <-->|REST API| API[FastAPI Backend]
    API --> Identity[Demo Customer Identity]
    API --> Repo[Repository Layer]
    Repo --> ORM[SQLAlchemy Models]
    ORM <--> DB[(PostgreSQL / Neon)]
    Alembic[Alembic Migrations] --> DB
```

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python 3.12 |
| Backend | FastAPI |
| Agent framework | Agno |
| LLM provider | Groq |
| MCP framework | FastMCP |
| Database | PostgreSQL / Neon |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Configuration | Pydantic Settings |
| Testing | Pytest |
| Code quality | Ruff |
| CI | GitHub Actions |

## Component Responsibilities

### CLI

Provides an interactive interface for communicating
with the Accounts Agent.

Location: backend/scripts/chat.py

### Agent Layer

Interprets customer questions and selects appropriate
MCP tools.

Agents do not directly access the database.

Location: backend/app/agents/

### MCP Layer

Exposes domain-specific banking operations as tools.

The Accounts MCP Server currently provides:

- Retrieve customer accounts
- Retrieve account balance

MCP tools communicate with the banking REST APIs.

Location: backend/app/mcp_servers/

### API Layer

Handles HTTP requests, validation, dependency injection,
response schemas and exception handling.

Location: backend/app/api/

### Repository Layer

Encapsulates database queries using SQLAlchemy.

Repositories are implemented as focused Python classes.

Location: backend/app/repositories/

### Persistence Layer

Stores banking records in PostgreSQL.

SQLAlchemy defines the database models, while Alembic
manages schema migrations.

Location: backend/app/models/

### Core Layer

Contains application configuration, database connection
management, LLM configuration and exception handling.

Location: backend/app/core/

## Request Lifecycle

Example: What is my savings account balance?

```mermaid
sequenceDiagram
    participant U as Customer
    participant A as Accounts Agent
    participant L as Groq LLM
    participant M as Accounts MCP
    participant F as FastAPI
    participant D as PostgreSQL

    U->>A: What is my savings balance?
    A->>L: Interpret question
    L-->>A: Request account discovery
    A->>M: get_accounts()
    M->>F: GET /api/v1/accounts
    F->>D: Query customer accounts
    D-->>F: Account records
    F-->>M: JSON response
    M-->>A: Account information
    A->>L: Generate response using tool result
    L-->>A: Natural language answer
    A-->>U: Savings account balance
```

## Database Design

```mermaid
erDiagram
    CUSTOMERS ||--o{ ACCOUNTS : owns
    ACCOUNTS ||--o{ TRANSACTIONS : contains

    CUSTOMERS {
        int id PK
        string full_name
        string email UK
        datetime created_at
    }

    ACCOUNTS {
        int id PK
        int customer_id FK
        string account_number UK
        string account_type
        decimal balance
        datetime created_at
    }

    TRANSACTIONS {
        int id PK
        int account_id FK
        decimal amount
        string transaction_type
        string description
        datetime created_at
    }
```

## Current API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/v1/health | Application health |
| GET | /api/v1/accounts | Customer accounts |
| GET | /api/v1/accounts/{account_number}/balance | Account balance |
| GET | /api/v1/accounts/{account_number}/transactions | Transaction history |

## Development Architecture

| Service | Default address |
|---|---|
| FastAPI | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| Accounts MCP | http://127.0.0.1:8001/mcp |
| PostgreSQL | Configured through DATABASE_URL |

Each contributor should use an isolated development
database and their own LLM API credentials.

Docker is not required.

## Engineering Principles

- Keep implementations simple and readable.
- Use object-oriented design where appropriate.
- Prefer composition over unnecessary inheritance.
- Keep components focused on their responsibilities.
- Avoid premature abstractions.
- Use existing framework capabilities.
- Keep credentials outside source code.
- Add automated tests for new functionality.

## Current Security Limitations

This application is a development-only learning project.

- Only synthetic banking data is supported.
- Customer identity is selected using DEMO_CUSTOMER_ID.
- Real authentication has not been implemented.
- Banking operations are read-only.
- MCP endpoints are not authenticated.
- The application must not be exposed publicly.

The demo identity is not a security boundary.

## Testing and Continuous Integration

GitHub Actions validates:

- Dependency installation
- Dependency compatibility
- Ruff linting
- Ruff formatting
- Automated Pytest tests

Existing automated tests use mocked dependencies and
in-memory MCP testing.

Live database and LLM integration require separate
manual smoke tests.

## Development Roadmap

| Phase | Status |
|---|---|
| Backend foundation | Completed |
| Database foundation | Completed |
| Banking REST APIs | Completed |
| Accounts Agent | Completed |
| Accounts MCP Server | Completed |
| Contributor readiness | In progress |
| Authentication and authorization | Planned |
| Retrieval-Augmented Generation | Planned |
| Intent classification | Planned |
| Multi-agent orchestration | Planned |
| Agent memory and caching | Planned |
| Frontend | Planned |
| Observability and evaluation | Planned |
| Security hardening | Planned |
| Production deployment | Planned |

## Authentication Architecture

The application uses stateless JWT authentication.

Credential flow:

    CLI Login
        -> FastAPI Authentication API
        -> AuthenticationService
        -> UserRepository
        -> PostgreSQL

Authenticated request flow:

    CLI Chat
        -> Agno Accounts Agent / MCPTools
        -> Authenticated Accounts MCP Server
        -> Protected Banking REST APIs
        -> Repositories
        -> PostgreSQL

The MCP transport validates JWT signatures and claims.
FastAPI independently validates the token, active user,
customer role and account ownership.

Credentials remain outside the LLM context.

Authentication dependencies:

- PyJWT
- pwdlib with Argon2id

No external identity provider, refresh token tables,
or authentication session tables are required for the MVP.
