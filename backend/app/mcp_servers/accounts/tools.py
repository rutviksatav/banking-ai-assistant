import re

import httpx
from fastmcp.server.dependencies import get_http_headers

from backend.app.core.config import settings


def get_auth_headers() -> dict[str, str]:
    headers = get_http_headers(include={"authorization"})
    authorization = headers.get("authorization", "")

    scheme, _, token = authorization.partition(" ")

    if scheme.lower() != "bearer" or not token.strip():
        return {}

    return {"Authorization": authorization}


def get_accounts() -> dict:
    """Retrieve all bank accounts belonging to the current customer."""
    headers = get_auth_headers()

    if not headers:
        return {"success": False, "error": "Authentication required"}

    try:
        response = httpx.get(
            f"{settings.banking_api_url}/accounts",
            headers=headers,
            timeout=10.0,
        )

        if response.status_code == 401:
            return {"success": False, "error": "Please log in again"}

        response.raise_for_status()

        return {
            "success": True,
            "accounts": response.json(),
        }

    except httpx.HTTPError:
        return {
            "success": False,
            "error": "Unable to retrieve accounts",
        }


def get_account_balance(account_number: str) -> dict:
    """Retrieve the balance of a specific bank account."""

    if not re.fullmatch(r"[A-Za-z0-9]{1,20}", account_number):
        return {
            "success": False,
            "error": "Invalid account number",
        }

    headers = get_auth_headers()

    if not headers:
        return {"success": False, "error": "Authentication required"}

    try:
        response = httpx.get(
            f"{settings.banking_api_url}/accounts/{account_number}/balance",
            headers=headers,
            timeout=10.0,
        )

        if response.status_code == 401:
            return {"success": False, "error": "Please log in again"}

        if response.status_code == 404:
            return {"success": False, "error": "Account not found"}

        response.raise_for_status()

        return {
            "success": True,
            "account": response.json(),
        }

    except httpx.HTTPError:
        return {
            "success": False,
            "error": "Unable to retrieve account balance",
        }
