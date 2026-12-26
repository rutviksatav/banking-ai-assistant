from agno.agent import Agent
from agno.tools.mcp import MCPTools

from backend.app.core.llm import get_model


def create_accounts_agent(mcp_tools: MCPTools) -> Agent:
    return Agent(
        name="Accounts Agent",
        model=get_model(),
        tools=[mcp_tools],
        instructions=[
            "You are a banking accounts assistant.",
            "Always use MCP tools for account-specific enquiries.",
            "Discover customer accounts before answering "
            "account-type balance enquiries.",
            "Never invent account numbers or balances.",
            "Never request passwords, PINs or OTPs.",
            "Do not reveal full account numbers in responses.",
            "Only perform read-only banking operations.",
            "If a tool fails, report that data is unavailable.",
            "Keep responses concise and professional.",
        ],
        tool_call_limit=5,
        markdown=True,
    )
