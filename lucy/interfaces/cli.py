
from lucy.app import create_assistant
from lucy.core.contracts import SkillRequest


def main() -> None:
    """Run Lucy through an interactive terminal interface."""

    assistant = create_assistant()

    print("\nLucy - Your Open-Source Life Assistant")
    print("Type 'help' to see available commands.\n")

    while True:
        try:
            command = input("You > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nLucy session ended.")
            break

        if not command:
            continue

        if command.lower() in {"exit", "quit"}:
            print("Lucy session ended.")
            break

        if command.lower() == "help":
            print("\nAvailable commands:")
            print("  log <amount_ml>  - Record water consumption")
            print("  summary          - Show today's water consumption")
            print("  exit             - Close Lucy\n")
            continue

        if command.lower() == "summary":
            request = SkillRequest(
                user_id="local-user",
                skill_name="water_tracker",
                action="summary",
            )

        elif command.lower().startswith("log "):
            value = command[4:].strip()

            try:
                amount_ml = int(value)
            except ValueError:
                print("Lucy > Please enter a valid amount in milliliters.")
                continue

            request = SkillRequest(
                user_id="local-user",
                skill_name="water_tracker",
                action="log",
                parameters={"amount_ml": amount_ml},
            )

        else:
            print("Lucy > Unknown command. Type 'help' for available commands.")
            continue

        response = assistant.handle(request)
        print(f"Lucy > {response.message}")


if __name__ == "__main__":
    main()
