"""day14_cli_assistant_v2.py - improved CLI assistant placeholder
"""

def handle_command(cmd):
    cmd = cmd.strip().lower()
    if cmd == 'hello':
        return 'Hi there!'
    return f'Unknown: {cmd}'


if __name__ == "__main__":
    print(handle_command('hello'))
