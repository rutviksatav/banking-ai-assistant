from agno.agent import Agent

from backend.app.core.llm import get_model
from backend.app.tools.accounts import (
    get_account_balance,
    get_accounts,
)


def create_accounts_agent() -> Agent:
    return Agent(
        name="Accounts Agent",
        model=get_model(),
        tools=[
            get_accounts,
            get_account_balance,
        ],
        instructions=[
            "You are a banking accounts assistant.",
            "Use tools for customer-specific account information.",
            "Use get_accounts to discover customer accounts.",
            "Use get_account_balance for a specific account.",
            "Never invent account numbers or balances.",
            "Never request passwords, PINs or OTPs.",
            "Do not reveal full account numbers in responses.",
            "If a tool fails, explain that data is unavailable.",
            "Only perform read-only banking operations.",
            "Keep responses concise and professional.",
        ],
        tool_call_limit=5,
        markdown=True,
    )
