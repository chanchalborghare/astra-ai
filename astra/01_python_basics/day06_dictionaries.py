"""day06_dictionaries.py - dictionaries examples (placeholder)
"""

def count_letters(s):
    d = {}
    for ch in s:
        d[ch] = d.get(ch, 0) + 1
    return d


if __name__ == "__main__":
    print(count_letters("astra"))
