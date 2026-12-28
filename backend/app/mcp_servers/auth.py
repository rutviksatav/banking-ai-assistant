import jwt
from fastmcp.server.auth import AccessToken, TokenVerifier

from backend.app.core.tokens import decode_access_token


class JWTTokenVerifier(TokenVerifier):
    async def verify_token(self, token: str) -> AccessToken | None:
        try:
            payload = decode_access_token(token)
            user_id = int(payload["sub"])

            if user_id <= 0:
                return None

        except (jwt.InvalidTokenError, ValueError, TypeError):
            return None

        return AccessToken(
            token=token,
            client_id=str(user_id),
            subject=str(user_id),
            scopes=[],
            expires_at=payload["exp"],
        )
