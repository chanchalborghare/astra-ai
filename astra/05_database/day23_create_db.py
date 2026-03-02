"""day23_create_db.py - create database placeholder"""

import sqlite3

if __name__ == "__main__":
    conn = sqlite3.connect('astra.db')
    print("Database created")
    conn.close()
