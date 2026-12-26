import asyncio

from agno.tools.mcp import MCPTools

from backend.app.agents.accounts import create_accounts_agent
from backend.app.core.config import settings


async def main():
    async with MCPTools(
        transport="streamable-http",
        url=settings.accounts_mcp_url,
    ) as mcp_tools:
        agent = create_accounts_agent(mcp_tools)

        print("Banking AI Assistant")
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
