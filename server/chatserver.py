# -*- coding: utf-8 -*-

from socket import AF_INET, SOCK_STREAM, socket
from threading import Thread

from utilities import Color, Ui


class ChatServer:
    """
    A class to represent a ChatServer

    ...
    Attributes
    ----------
    __sock
        Variable holding the Socket Object
    __clients
        A list of all connected clients
    __Ui
        Instance of the Ui Class

    Methods
    -------
    __connect_to_server
        Method that listens for clients and provide a Thread object to handle
        multiple clients
    __broadcast_message
        Broadcasts the incoming message to all available clients
    __receive_message
        Checks for incoming messages and prints it to the screen
    __remove_client
        Remove client from the client list
    """

    def __init__(self, host='127.0.0.1', port=8000):
        self.__sock = socket(AF_INET, SOCK_STREAM)
        self.__clients = {}
        self.__Ui = Ui()
        self.__connect_to_server(host, port)

    def __connect_to_server(self, host: str, port: int) -> None:
        """
        This method is called upon start of the program and listens for clients,
        connecting to the ChatServer. It also creates a Thread object to handle multiple clients,
        chatting at the same time
        :param host: str - The server's host address
        :param port: int - The server's port to connect
        :return:
        """
        try:
            self.__sock.bind((host, port)) # Bind the socket to the address
            self.__sock.listen(5) # Listen for connected clients
            print(Color.cyan(f'[Listening at]: {host}:{port}'))
            print(Color.yellow("*** |||[ Welcome to the ChatRoom ]||| ***"))
            while True:
                client_socket, client_address = self.__sock.accept() # Accepting a connection
                print(Color.cyan(f'[Connected with client]: {client_address[0]}:{client_address[1]}'))
                Thread(target=self.__receive_message, args=(client_socket,), daemon=True).start() # start new Thread to handle the client
        except Exception as e:
            print(Color.red(f'Cannot connect with server: {e}'))
        finally:
            self.__sock.close()

    def __broadcast_message(self, message: str, exclude_client: str = None) -> None:
        """
        This method broadcasts the incoming message and displays at every connected clients window,
        except the one who send it
        :param message: str - The message to display
        :param exclude_client: str - The client to exclude from broadcast (the same who send the message)
        :return:
        """
        for client in list(self.__clients):
            if client != exclude_client:
                try:
                    client.send(message.encode())
                except Exception as e:
                    print(f'Connection is broken: {e}')
                    self.__remove_client(client)
                    client.close()

    def __receive_message(self, client_socket: object) -> None:
        """
        This method checks if a message from client is received, prints it to the screen and calls the __broadcast_message() method.
        It also handles Errors when clients connecting with the server or closing the connection to the server
        :param client_socket: object - The socket object
        :return:
        """
        try:
            clientname = client_socket.recv(1024).decode().strip() # The first message to receive from client is it's name
            self.__clients[client_socket] = clientname  # Append client to list of connected clients
            self.__broadcast_message(f'{clientname} has entered the chat.\n') # Show message on client side
            print(self.__Ui.colorize_output(clientname, f'{clientname} has entered the chat.')) # Show message on server side
            while True:
                try:
                    get_message = client_socket.recv(1024).decode() # Receive message from client
                    if not get_message:
                        break
                    if ':' in get_message:
                        nickname, message = get_message.split(':', 1) # Split message in two parts (nickname, text)
                        print(self.__Ui.colorize_output(nickname, get_message))
                    else:
                        print(self.__Ui.colorize_output("",get_message))
                    self.__broadcast_message(get_message, client_socket)
                except ConnectionResetError:
                    print(Color.red(f'{clientname if clientname else "Some Client"} has left the chat.'))
                    break
                except Exception as e:
                    print(Color.red(f'Message could not be received: {e}'))
        except Exception as e:
            print(Color.red(f'Error while client connection with server: {e}'))
        finally:
            self.__remove_client(client_socket)

    def __remove_client(self, client_socket: object) -> None:
        """
        This method removes a client from the connected client's list
        :param client_socket: object - The client socket object
        :return:
        """
        clientname = self.__clients.get(client_socket, "Some Client")
        self.__broadcast_message(f'{clientname} has left the chat.', client_socket)
        client_socket.close()
        if client_socket in self.__clients:
            del self.__clients[client_socket]







