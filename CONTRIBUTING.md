# Contributing to Banking AI Assistant

Thank you for contributing.

Our goal is to learn AI engineering while building a clean,
maintainable and production-oriented application.

## Getting Started

Follow the setup instructions in [README.md](README.md).

Read [Architecture Documentation](docs/architecture.md)
before making architectural changes.

Use your own development database and API credentials.

## Development Workflow

### 1. Update your local main branch

```bash
git switch main
git pull origin main
```

### 2. Create a development branch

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

Follow the existing project structure and coding conventions.

### 4. Validate your changes

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

To automatically fix supported linting and formatting issues:

```bash
python -m ruff check . --fix
python -m ruff format .
```

### 5. Commit and push

```bash
git add .
git commit -m "feat: describe your changes"
git push -u origin feature/your-feature-name
```

Open a pull request targeting `main`.

Contributors without repository write access should fork the
repository and open a pull request from their fork.

## Coding Standards

- Keep code simple, readable and maintainable.
- Use object-oriented programming where appropriate.
- Follow single responsibility and separation of concerns.
- Prefer composition over unnecessary inheritance.
- Use Python type hints.
- Avoid premature abstractions and unused code.
- Use existing framework capabilities before building wrappers.
- Add tests for new functionality.
- Avoid introducing unnecessary dependencies.

## Architecture Guidelines

- Agents communicate with banking operations through MCP tools.
- MCP tools communicate with banking REST APIs.
- Repositories encapsulate database queries.
- Database models define persistence structures.
- Pydantic schemas validate application data.
- Business logic should remain independent of the LLM.
- Introduce service classes only when business logic requires them.

## Dependency Management

Add runtime dependencies to `requirements.in`.

Add development dependencies to `requirements-dev.in`.

Regenerate dependency files:

```bash
python -m piptools compile requirements.in
python -m piptools compile requirements-dev.in
python -m pip install -r requirements-dev.txt
```

Review and commit the updated dependency files.

## Database Changes

Create migrations when database models change:

```bash
alembic revision --autogenerate -m "describe changes"
```

Review the generated migration before applying it:

```bash
alembic upgrade head
```

Never modify another contributor's database without permission.

## Security Guidelines

- Never commit passwords, API keys or database credentials.
- Never use real banking customer data.
- Do not expose unauthenticated services publicly.
- Do not send authentication secrets to LLMs.
- Validate inputs and enforce resource ownership.
- Report security issues responsibly.

## Pull Request Guidelines

Every pull request should explain:

- What changed
- Why the change is required
- How the change was tested
- Any limitations or breaking changes

Keep pull requests focused and ensure CI checks pass.
