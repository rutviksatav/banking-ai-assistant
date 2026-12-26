import asyncio

from fastmcp import Client


async def main():
    async with Client("http://127.0.0.1:8001/mcp") as client:
        tools = await client.list_tools()

        print("\n--- Available Tools ---")

        for tool in tools:
            print(f"Name: {tool.name}")
            print(f"Description: {tool.description}")
            print(f"Schema: {tool.input_schema}")

        print("\n--- Customer Accounts ---")

        result = await client.call_tool("get_accounts", {})
        print(result.content)

        print("\n--- Account Balance ---")

        result = await client.call_tool(
            "get_account_balance",
            {"account_number": "ACC10001"},
        )
        print(result.content)

        print("\n--- Unauthorized Account ---")

        result = await client.call_tool(
            "get_account_balance",
            {"account_number": "ACC10003"},
        )
        print(result.content)


if __name__ == "__main__":
    asyncio.run(main())
