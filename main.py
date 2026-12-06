import openai
from storage.history import load_history, save_history
from ai.ai_service import generate_response


def main() -> None:
    client = openai.OpenAI()

    try:
        history = load_history()

    except (ValueError, OSError) as error:
        print(f"Chyba při načítání historie: {error}")
        return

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

        except (ValueError, OSError) as error:
            print(f"Chyba při zpracování dat: {error}")
            print("Aplikace bude ukončena.")
            break

    print("Goodbye!")


if __name__ == "__main__":
    main()