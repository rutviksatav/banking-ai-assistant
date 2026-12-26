import httpx

from backend.app.core.config import settings


def get_accounts() -> dict:
    """Retrieve all bank accounts belonging to the current customer.

    Use this tool to discover available account numbers,
    account types and balances.
    """
    try:
        response = httpx.get(
            f"{settings.banking_api_url}/accounts",
            timeout=10.0,
        )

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
    """Retrieve the balance of a specific bank account.

    Args:
        account_number: The customer's bank account number.
    """
    try:
        response = httpx.get(
            f"{settings.banking_api_url}/accounts/{account_number}/balance",
            timeout=10.0,
        )

        if response.status_code == 404:
            return {
                "success": False,
                "error": "Account not found",
            }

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
