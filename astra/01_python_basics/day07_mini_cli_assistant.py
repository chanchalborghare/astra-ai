"""day07_mini_cli_assistant.py - tiny CLI assistant placeholder
"""

def cli_loop():
    print("Astra mini CLI. Type 'exit' to quit.")
    while True:
        cmd = input('> ').strip().lower()
        if cmd == 'exit':
            break
        print(f"You typed: {cmd}")


if __name__ == "__main__":
    cli_loop()
