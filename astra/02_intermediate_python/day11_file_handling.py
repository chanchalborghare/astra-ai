"""day11_file_handling.py - file handling examples (placeholder)
"""

def write_read_demo(path):
    with open(path, 'w', encoding='utf-8') as f:
        f.write('hello')
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()


if __name__ == "__main__":
    print(write_read_demo('demo.txt'))
