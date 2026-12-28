import asyncio
from getpass import getpass

import httpx
from agno.tools.mcp import MCPTools

from backend.app.agents.accounts import create_accounts_agent
from backend.app.core.config import settings


async def login() -> str | None:
    email = input("Email: ").strip()
    password = getpass("Password: ")

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(
                f"{settings.banking_api_url}/auth/login",
                json={
                    "email": email,
                    "password": password,
                },
            )

        if response.status_code == 401:
            print("Invalid email or password.")
            return None

        response.raise_for_status()
        return response.json()["access_token"]

    except httpx.HTTPError:
        print("Unable to connect to authentication API.")
        return None


async def main():
    print("Banking AI Assistant\n")

    access_token = await login()

    if not access_token:
        return

    async with MCPTools(
        transport="streamable-http",
        url=settings.accounts_mcp_url,
        headers={
            "Authorization": f"Bearer {access_token}",
        },
    ) as mcp_tools:
        agent = create_accounts_agent(mcp_tools)

        print("\nLogin successful")
        print("Connected to Accounts MCP Server")
        print("Type 'exit' to quit.\n")

        while True:
            query = input("You: ").strip()

            if query.lower() == "exit":
                break

            if not query:
                continue

            response = await agent.arun(query)

            print("\nAssistant:")
            print(response.content)

            print("\n--- Execution Details ---")
            print(f"Run ID: {response.run_id}")
            print(f"Model: {response.model}")
            print(f"Status: {response.status}")

            print("\n--- Tool Calls ---")
            for tool in response.tools or []:
                print(f"Tool: {tool.tool_name}")

            if response.metrics:
                metrics = response.metrics

                print("\n--- Metrics ---")
                print(f"Input tokens: {metrics.input_tokens}")
                print(f"Output tokens: {metrics.output_tokens}")
                print(f"Total tokens: {metrics.total_tokens}")
                print(f"Duration: {metrics.duration} seconds")
                print(f"Cost: {metrics.cost}")

            print("-" * 50)


if __name__ == "__main__":
    asyncio.run(main())
