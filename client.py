import tkinter as tk
from client import ChatClientGUI


def main():
    root = tk.Tk()
    ChatClientGUI(root,'127.0.0.1', 8000)
    root.mainloop()


if __name__ == "__main__":
    main()