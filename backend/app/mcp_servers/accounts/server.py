from fastmcp import FastMCP

from backend.app.mcp_servers.accounts.tools import (
    get_account_balance,
    get_accounts,
)

mcp = FastMCP("Accounts MCP Server")

mcp.tool(get_accounts)
mcp.tool(get_account_balance)


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8001,
        path="/mcp",
    )
