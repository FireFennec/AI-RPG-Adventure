import openai
from storage.history import load_history, save_history
from ai.ai_service import generate_response


def main() -> None:
    client = openai.OpenAI()
    history = load_history()

    while True:
        question = input("Ask AI: ")

        if question.strip().lower() == "quit":
            break

        history.append(
            {
                "role": "user",
                "content": question
            }
        )

        try:
            answer = generate_response(client, history)

            history.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            print("AI: " + answer)
            print()

            save_history(history)

        except openai.AuthenticationError:
            print("Neplatný API klíč.")
            history.pop()
            continue

        except openai.RateLimitError:
            print("Překročen limit API nebo nedostatek kreditu!")
            history.pop()
            continue

    print("Goodbye!")


if __name__ == "__main__":
    main()