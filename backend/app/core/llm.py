from agno.models.groq import Groq

from backend.app.core.config import settings


def get_model() -> Groq:
    if not settings.groq_api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not configured. Please configure it in your .env file."
        )

    return Groq(
        id=settings.groq_model_id,
        api_key=settings.groq_api_key,
        temperature=0.1,
        timeout=30,
        max_retries=1,
    )
