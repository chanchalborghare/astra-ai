"""day13_threading_intro.py - threading intro (placeholder)
"""

import threading


def worker(n):
    print(f"worker {n} running")


if __name__ == "__main__":
    t = threading.Thread(target=worker, args=(1,))
    t.start()
    t.join()
