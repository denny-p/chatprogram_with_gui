# -*- coding: utf-8 -*-

from colorama import Fore, Style


class Ui:
    """
    A class to represent a Styling

    ...
    Attributes
    ----------
    USER_COLORS
        List of available colors
    __client_color
        A dict for assigning unique text color to each client

    Methods
    -------
    __get_color_for_user
       Assign a unique text color for each client
    __colorize_output
        Outputs the formatted message
    """
    USER_COLORS = [
        Fore.LIGHTBLUE_EX, Fore.LIGHTMAGENTA_EX, Fore.RED,
        Fore.BLUE, Fore.MAGENTA, Fore.LIGHTGREEN_EX, Fore.WHITE
    ]


    def __init__(self):
        self.__client_color = {}

    def __get_color_for_user(self, username: str) -> dict:
        """
        This method assign a unique color for each client
        :param username: str - Chatname from User
        :return: List with assigned color
        """
        if username not in self.__client_color:
            color = self.USER_COLORS[len(self.__client_color) % len(self.USER_COLORS)]
            self.__client_color[username] = color
        return self.__client_color[username]

    def colorize_output(self, username: str, message: str):
        """
        This method outputs the colorizes text to the server window
        :param username: The name of the user
        :param message: The message
        :return: str - returns the formatted text
        """
        color = self.__get_color_for_user(username.strip())
        return f"{color}>> {message}{Style.RESET_ALL}"