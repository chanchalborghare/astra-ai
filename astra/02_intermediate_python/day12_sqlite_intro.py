"""day12_sqlite_intro.py - sqlite examples (placeholder)
"""

import sqlite3


def create_in_memory():
    conn = sqlite3.connect(':memory:')
    c = conn.cursor()
    c.execute('CREATE TABLE demo (id INTEGER PRIMARY KEY, name TEXT)')
    c.execute("INSERT INTO demo (name) VALUES ('astra')")
    conn.commit()
    c.execute('SELECT * FROM demo')
    return c.fetchall()


if __name__ == "__main__":
    print(create_in_memory())
