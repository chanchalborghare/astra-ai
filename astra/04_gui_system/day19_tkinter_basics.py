"""day19_tkinter_basics.py - tkinter basics placeholder"""

try:
    import tkinter as tk
except ImportError:
    tk = None


def show_window():
    if tk:
        root = tk.Tk()
        root.title("Astra GUI")
        root.mainloop()
    else:
        print("tkinter not available")


if __name__ == "__main__":
    show_window()
