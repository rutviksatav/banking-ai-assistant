import asyncio
import json
from unittest.mock import patch

import httpx
import pytest
from fastmcp import Client

from backend.app.mcp_servers.accounts.server import mcp


@pytest.fixture(autouse=True)
def authenticated_request():
    with patch(
        "backend.app.mcp_servers.accounts.tools.get_http_headers",
        return_value={"authorization": "Bearer test-token"},
    ) as mock_headers:
        yield mock_headers


async def discover_tools():
    async with Client(mcp) as client:
        return await client.list_tools()


async def execute_tool(name, arguments):
    async with Client(mcp) as client:
        result = await client.call_tool(name, arguments)
        return json.loads(result.content[0].text)


def test_tool_discovery():
    tools = asyncio.run(discover_tools())

    tool_names = {tool.name for tool in tools}

    assert tool_names == {
        "get_accounts",
        "get_account_balance",
    }


def test_get_accounts():
    accounts = [
        {
            "account_number": "ACC10001",
            "account_type": "savings",
            "balance": "54000.00",
        }
    ]

    response = httpx.Response(
        status_code=200,
        json=accounts,
        request=httpx.Request("GET", "http://localhost/accounts"),
    )

    with patch(
        "backend.app.mcp_servers.accounts.tools.httpx.get",
        return_value=response,
    ):
        result = asyncio.run(execute_tool("get_accounts", {}))

    assert result["success"] is True
    assert result["accounts"] == accounts


def test_get_account_balance():
    account = {
        "account_number": "ACC10001",
        "balance": "54000.00",
    }

    response = httpx.Response(
        status_code=200,
        json=account,
        request=httpx.Request("GET", "http://localhost/accounts/ACC10001/balance"),
    )

    with patch(
        "backend.app.mcp_servers.accounts.tools.httpx.get",
        return_value=response,
    ):
        result = asyncio.run(
            execute_tool(
                "get_account_balance",
                {"account_number": "ACC10001"},
            )
        )

    assert result["success"] is True
    assert result["account"]["balance"] == "54000.00"


def test_account_not_found():
    response = httpx.Response(
        status_code=404,
        json={"detail": "Account not found"},
    )

    with patch(
        "backend.app.mcp_servers.accounts.tools.httpx.get",
        return_value=response,
    ):
        result = asyncio.run(
            execute_tool(
                "get_account_balance",
                {"account_number": "ACC10003"},
            )
        )

    assert result["success"] is False
    assert result["error"] == "Account not found"


def test_banking_api_unavailable():
    with patch(
        "backend.app.mcp_servers.accounts.tools.httpx.get",
        side_effect=httpx.ConnectError("Connection refused"),
    ):
        result = asyncio.run(execute_tool("get_accounts", {}))

    assert result["success"] is False
    assert result["error"] == "Unable to retrieve accounts"


@pytest.mark.parametrize(
    "headers",
    [
        {},
        {"authorization": "Bearer "},
        {"authorization": "Basic test-token"},
    ],
)
def test_missing_or_invalid_credentials(authenticated_request, headers):
    authenticated_request.return_value = headers

    with patch("backend.app.mcp_servers.accounts.tools.httpx.get") as mock_get:
        result = asyncio.run(execute_tool("get_accounts", {}))

    assert result["success"] is False
    assert result["error"] == "Authentication required"
    mock_get.assert_not_called()


def test_token_forwarding():
    response = httpx.Response(
        status_code=200,
        json=[],
        request=httpx.Request("GET", "http://localhost/accounts"),
    )

    with patch(
        "backend.app.mcp_servers.accounts.tools.httpx.get",
        return_value=response,
    ) as mock_get:
        result = asyncio.run(execute_tool("get_accounts", {}))

    assert result["success"] is True
    assert mock_get.call_args.kwargs["headers"] == {
        "Authorization": "Bearer test-token"
    }


def test_expired_token():
    response = httpx.Response(
        status_code=401,
        json={"detail": "Invalid or expired access token"},
    )

    with patch(
        "backend.app.mcp_servers.accounts.tools.httpx.get",
        return_value=response,
    ):
        result = asyncio.run(execute_tool("get_accounts", {}))

    assert result["success"] is False
    assert result["error"] == "Please log in again"


@pytest.mark.parametrize(
    "account_number",
    [
        "",
        "../accounts",
        "ACC10001?customer_id=2",
        "ACC10001/balance",
        "A" * 21,
    ],
)
def test_invalid_account_number(account_number):
    with patch("backend.app.mcp_servers.accounts.tools.httpx.get") as mock_get:
        result = asyncio.run(
            execute_tool(
                "get_account_balance",
                {"account_number": account_number},
            )
        )

    assert result["success"] is False
    assert result["error"] == "Invalid account number"
    mock_get.assert_not_called()
