from fastapi import FastAPI

from backend.app.api.v1.accounts import router as accounts_router
from backend.app.api.v1.auth import router as auth_router
from backend.app.api.v1.health import router as health_router
from backend.app.core.config import settings
from backend.app.core.exceptions import register_exception_handlers


def create_app() -> FastAPI:
    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="Open-source Agentic AI Banking Assistant",
    )

    register_exception_handlers(application)

    application.include_router(
        health_router,
        prefix=settings.api_v1_prefix,
    )

    application.include_router(
        accounts_router,
        prefix=settings.api_v1_prefix,
    )

    application.include_router(
        auth_router,
        prefix=settings.api_v1_prefix,
    )

    return application


app = create_app()
