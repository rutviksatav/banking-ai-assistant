# Contributing to Banking AI Assistant

Thank you for contributing to the Banking AI Assistant project.

This project is designed for collaborative learning and the development of an open-source agentic AI banking application.

## Development Setup

Follow the setup instructions in [README.md](README.md).

All contributors should:

- Use Python 3.12.
- Use pip for dependency management.
- Maintain an isolated virtual environment.
- Use their own development database or Neon branch.
- Use their own Groq API key.
- Keep credentials in `.env`.

Docker is not required.

## Development Workflow

### 1. Synchronize with main

```bash
git switch main
git pull origin main
```

### 2. Create a feature branch

```bash
git switch -c feature/your-feature-name
```

Branch naming conventions:

| Prefix | Purpose |
|---|---|
| feature/ | New functionality |
| fix/ | Bug fixes |
| refactor/ | Code improvements |
| docs/ | Documentation |
| test/ | Automated tests |

### 3. Implement your changes

Keep changes focused on a single feature or improvement.

Follow the existing project architecture and avoid unnecessary dependencies or architectural complexity.

### 4. Manage dependencies

Add runtime dependencies to `requirements.in`.

Add development dependencies to `requirements-dev.in`.

Regenerate dependency files when required:

```bash
python -m piptools compile requirements.in
python -m piptools compile requirements-dev.in
python -m pip install -r requirements-dev.txt
```

### 5. Database changes

Use Alembic for database schema changes.

```bash
alembic revision --autogenerate -m "describe changes"
alembic upgrade head
```

Review generated migrations before committing.

Do not manually modify shared database schemas or use real banking data.

### 6. Validate your changes

```bash
ruff check .
ruff format --check .
pytest -v
python -m pip check
```

All checks should pass before submitting a pull request.

### 7. Commit and push

```bash
git add .
git commit -m "feat: describe your changes"
git push -u origin feature/your-feature-name
```

### 8. Create a pull request

Create a pull request targeting `main`.

Include:

- Summary of changes.
- Reason for the changes.
- Testing performed.
- Database migration details, if applicable.
- Known limitations.

Wait for CI checks and code review before merging.

## Engineering Guidelines

- Keep the architecture simple and modular.
- Use meaningful names and Python type hints.
- Write tests for new functionality.
- Keep banking operations inside the appropriate service and MCP layers.
- Agents must not directly access banking databases.
- Enforce authorization at trusted application boundaries.
- Never trust customer identities supplied by an LLM.
- Do not introduce unnecessary infrastructure.
- Maintain compatibility with macOS, Windows and Linux.

## Security Guidelines

Never commit:

- API keys.
- Database credentials.
- Access tokens.
- `.env` files.
- Real customer information.
- Sensitive logs or database backups.

Use synthetic data for development and testing.

## Reporting Issues

Use GitHub Issues to report bugs, propose features or discuss architectural changes.

Provide sufficient information to reproduce the issue, but never include credentials or sensitive data.

## License

By contributing, you agree that your contributions are licensed under the project's Apache License 2.0.
