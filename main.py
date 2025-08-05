"""

*** Project Chatprogram with GUI ***
*** 22.07.2025 Denny Placzek ***
*** With this program, multiple clients can connect to a chatserver and exchange messages through a GUI. ***
"""

from server import ChatServer


def main():
    ChatServer('127.0.0.1', 8000)



if __name__ == "__main__":
    main()