from agno.agent import RunOutput

from backend.app.agents.accounts import create_accounts_agent


def main():
    agent = create_accounts_agent()

    print("Banking AI Assistant")
    print("Type 'exit' to quit.\n")

    while True:
        query = input("You: ").strip()

        if query.lower() == "exit":
            break

        if not query:
            continue

        response: RunOutput = agent.run(query)

        print("\nAssistant:")
        print(response.content)

        print("\n--- Execution Details ---")
        print(f"Run ID: {response.run_id}")
        print(f"Model: {response.model}")
        print(f"Status: {response.status}")

        print("\n--- Tool Calls ---")

        for tool in response.tools or []:
            print(f"Tool: {tool.tool_name}")

        print("\n--- Metrics ---")

        if response.metrics:
            metrics = response.metrics

            print(f"Input tokens: {metrics.input_tokens}")
            print(f"Output tokens: {metrics.output_tokens}")
            print(f"Total tokens: {metrics.total_tokens}")
            print(f"Duration: {metrics.duration} seconds")
            print(f"Cost: {metrics.cost}")

        print("-" * 50)


if __name__ == "__main__":
    main()
