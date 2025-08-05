# -*- coding: utf-8 -*-

from socket import AF_INET, SOCK_STREAM, socket, gaierror
from threading import Thread
import tkinter as tk
from tkinter import simpledialog, messagebox as msgbox ,scrolledtext as scrt

from weatherapi import WeatherAPI
from catfactsapi import CatFactsAPI

class ChatClientGUI:
    """
    A class to represent a Client with GUI

    ...
    Attributes
    ----------
    __top
        Instance variable of Tkinter, create the application window
    __host
        The server's address
    __port
        The server's port to connect
    __client_sock
         The socket object
    __nickname
        Variable holding the clients nickname

    Methods
    -------
    __get_credentials
        A Dialog to enter the Nickname, Server address and Port
    __create_gui
        Method to build the GUI
    __connect
        Method to connect with the Chatserver
    __get_messages
        This method receives Messages from the other clients
    __display_messages
        This method format the message and display it on the GUI
    __display_api_messages
        This method format the api message and display it on the GUI
    __send_message
        This method sends the message to the Chatserver
    __choose_api
        Method for choosing the right API by a keyword
    __on_close
        This method disconnects the client on window close from the Chatserver
    """

    def __init__(self, root, host: str = '127.0.0.1', port: int = 8000):
        self.__top = root
        self.__host = host
        self.__port = port
        self.__client_sock = socket(AF_INET, SOCK_STREAM)
        self.__nickname = None
        self.__get_credentials()
        if not self.__nickname:
            msgbox.showinfo("Quit","No Nickname was entered. Chat was closed.")
            self.__top.destroy()
            return
        self.__top.title(self.__nickname)
        self.__create_gui()
        self.__top.protocol("WM_DELETE_WINDOW", self.__on_close)
        self.__connect()

    def __get_credentials(self) -> None:
        """
        This method shows a dialog to input the users nickname, server and port
        :return:
        """

        self.__top.withdraw() # Hides the main window

        while True:

            name = simpledialog.askstring("Nickname", "What's your name?\t\t\t\t ", parent=self.__top)

            if name is None:
                if msgbox.askyesno("Quit", "No Nickname input. Quit program?"):
                    return

            elif name.strip() != "":
                self.__nickname = name.strip()
                break

        self.__host = simpledialog.askstring("Server", "To which Server you want to connect? \t\t ", parent=self.__top, initialvalue=self.__host)

        while True:
            try:
                port = int(simpledialog.askstring("Port", "Select Port to connect: \t\t ", parent=self.__top, initialvalue=self.__port))
                self.__port = port
                break
            except:
                msgbox.showerror("Warning", "Only Integer allowed.")

        self.__top.deiconify() # Shows the main window again

    def __create_gui(self):
        """
        This method builds the GUI with input field and button
        :return:
        """
        # message window
        self.__message_window = scrt.ScrolledText(self.__top, wrap=tk.WORD, width=40, height=10, font=("Arial", 12), state='disabled')
        self.__message_window.pack(side="top", padx=10, pady=10)

        # input Frame
        self.__input_frame = tk.Frame(self.__top)
        self.__input_frame.pack(padx=10, pady=5)

        # input field
        self.__input_message = tk.Entry(self.__input_frame, width=40)
        self.__input_message.pack(side=tk.LEFT, padx=(0, 10))
        self.__input_message.bind("<Return>", lambda event: self.__send_message())

        # send button
        self.__send_button = tk.Button(self.__input_frame, text="Send", command=self.__send_message)
        self.__send_button.pack(side=tk.LEFT)

        # text alignment
        self.__message_window.tag_configure("left", justify="left")
        self.__message_window.tag_configure("right", justify="right")
        self.__message_window.tag_configure("bold", font=("Arial", 10, "bold"))
        self.__message_window.tag_configure("left_name", foreground="green", font=("Arial", 12, "bold"))

    def __connect(self) -> None:
        """
        This method connects the client with the server and creates a Thread object
        to handle multiple clients
        :return:
        """
        try:
            self.__client_sock.connect((self.__host,self.__port)) # connect client to remote socket address
        except gaierror:
            msgbox.showerror("Connection error", "Cannot connect with server.")
            self.__top.destroy()
            return
        self.__display_message(f'[Connected with server]: {self.__host, self.__port}')
        self.__client_sock.send(self.__nickname.encode()) # Send the Nickname as first message
        self.__display_api_message('Type:\n"Wetter" for weather forecast\n"Miau" for facts about cats\n">leave" to exit the chat', "green") # Showing hint
        Thread(target=self.__get_messages).start() # Start new Thread to handle received messages from the other clients

    def __get_messages(self) -> None:
        """
        This method receives the messages from the other clients and display it
        :return:
        """
        while True:
            try:
                received_message = self.__client_sock.recv(1025).decode('utf-8')
                if '$' == received_message[0] or '#' == received_message[0]:
                    self.__display_api_message(received_message[1:],"darkblue" if '$' == received_message[0] else "darkred")
                elif ':' in received_message:
                    nickname, message = received_message.split(':', 1)
                    self.__display_message(message.strip() + "\n", nickname.strip())
                else:
                    self.__display_message(received_message)

            except Exception as e:
                self.__display_message(f'Connection lost: {e}')
                break

    def __display_message(self, message: str, nickname: str = None, own_message: bool =False) -> None:
        """
        This method format the message and displays it on the GUI
        :param message: str - The Message
        :param nickname: str - The Nickname
        :param own_message: bool - is own message or not
        :return:
        """
        self.__message_window.config(state='normal')
        # Color other Chatclients name
        if nickname and not own_message:
            self.__message_window.insert(tk.END, nickname + ":\n", "left_name")
        # Align text on the right side in same window where message was send and on left side for receiving messages
        self.__message_window.insert(tk.END, message + "\n", "right" if own_message else "left")
        self.__message_window.yview(tk.END)
        self.__message_window.config(state='disabled')

    def __display_api_message(self, message, color: str):
        """
        This method format the message from the API and displays it on the GUI
        :param message: str - The Message
        :param color: str - The color
        :return:
        """
        self.__message_window.config(state='normal')
        # Color text
        self.__message_window.tag_configure(color, foreground=color, font=("Arial", 11, "bold"))
        self.__message_window.insert(tk.END, message + "\n",color)
        self.__message_window.yview(tk.END)
        self.__message_window.config(state='disabled')

    def __send_message(self) -> None:
        """
        This method sends the message to the server
        :return:
        """
        get_message = self.__input_message.get().strip()
        if get_message:

            try:
                message = f'{self.__nickname}: {get_message}'
                self.__client_sock.send(message.encode('utf-8'))
                self.__display_message(get_message, self.__nickname, True)
                if get_message.lower() == "wetter" or get_message.lower() == "miau":
                    self.__choose_api(get_message.lower())
                self.__input_message.delete(0, tk.END)
                if get_message.lower() == ">leave":
                    try:
                        self.__client_sock.close()
                    except ConnectionResetError as e:
                        msgbox.showwarning(f'Connection closed: {e}')
                    self.__top.destroy()
                    return
            except Exception as e:
                msgbox.showwarning("Error. Message cannot be sent!", e)

    def __choose_api(self, keyword):
        """
        This method chooses the right API by a keyword
        :param keyword: str - The keyword
        :return:
        """
        match keyword:
            case "wetter":
                get_weather = WeatherAPI.get_forecast()
                self.__display_api_message(get_weather[1:], "darkblue")
                self.__client_sock.send(get_weather.encode('utf-8'))
            case "miau":
                get_catfact = CatFactsAPI.get_cat_fact()
                self.__display_api_message(get_catfact[1:], "darkred")
                self.__client_sock.send(get_catfact.encode('utf-8'))

    def __on_close(self) -> None:
        """
        This method disconnect the connection when the window was closed
        :return:
        """
        try:
            self.__client_sock.close()
        except ConnectionResetError as e:
            msgbox.showwarning(f'Connection closed: {e}')
        self.__top.destroy()

