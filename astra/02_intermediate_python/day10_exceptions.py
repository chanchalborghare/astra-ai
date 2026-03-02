"""day10_exceptions.py - exceptions examples (placeholder)
"""

def safe_div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


if __name__ == "__main__":
    print(safe_div(4, 0))
