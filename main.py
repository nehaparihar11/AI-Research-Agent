import json
from agent import run_agent
from tools import tools, tool_functions


def main():
    print("Welcome to My Research AI Agent!")
    print("Type 'quit' to exit.\n")

    while True:
        question = input("Ask a research question: ").strip()

        if question.lower() == "quit":
            print("Goodbye!")
            break

        if not question:
            continue

        answer = run_agent(
            question,
            tools,
            tool_functions
        )

        print("\n=== AI Agent Answer ===")
        print(answer)
        print()


if __name__ == "__main__":
    main()
