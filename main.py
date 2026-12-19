from app.gemini_client import GeminiClient
from app.prompt_manager import PromptManager


def main():

    bot = GeminiClient()
    prompt_manager = PromptManager()

    print("\n===== GEMINI PERFORMANCE BOT =====")
    print("Available modes:")
    print("normal | technical | concise | detailed | coding")
    print("Type exit to close\n")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            break

        mode = input("Select mode: ").strip().lower()

        try:

            final_prompt = prompt_manager.get_prompt(
                mode,
                question
            )

            print("\nGemini: ", end="", flush=True)

            for chunk in bot.generate_stream(final_prompt):
                print(chunk, end="", flush=True)

            print()

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()