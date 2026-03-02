"""day08_oops.py - OOP examples (placeholder)
"""

class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hi, I'm {self.name}" 


if __name__ == "__main__":
    p = Person('Astra')
    print(p.greet())
