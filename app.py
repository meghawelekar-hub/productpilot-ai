from agent import run_agent
from dotenv import load_dotenv
import os
import traceback

load_dotenv()

print("ProductPilot AI CLI Agent Starting...\n")

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ API key missing. Check .env file.")
    exit()


def main():
    print("ProductPilot AI is ready. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye 👋")
            break

        try:
            response = run_agent(user_input)
            print("\nAgent:", response, "\n")

        except Exception:
            traceback.print_exc()


if __name__ == "__main__":
    main()