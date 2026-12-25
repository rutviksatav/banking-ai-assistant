## Banking REST APIs

The backend provides read-only banking endpoints for retrieving customer accounts, balances and transaction history.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/accounts` | List customer accounts |
| GET | `/api/v1/accounts/{account_number}/balance` | Retrieve account balance |
| GET | `/api/v1/accounts/{account_number}/transactions` | Retrieve transaction history |

### Features

- SQLAlchemy repository pattern
- FastAPI dependency injection
- Pydantic response validation
- Account ownership filtering
- Transaction pagination
- Centralized exception handling
- Automated API testing

### API Documentation

Start the backend:

```bash
python -m uvicorn backend.app.main:app --reload
```

Swagger UI: http://127.0.0.1:8000/docs

### Security Notice

The current POC uses synthetic banking data and a simulated customer identity. Real authentication and authorization will be implemented in a later development phase. Do not expose this application publicly or use real customer data.
