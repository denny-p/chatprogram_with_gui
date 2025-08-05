from colorama import Fore

class Color:

	@staticmethod
	def green(msg):
		"""
		Colors the msg green. Casts object to string
		:param msg: str
		:return:
		"""
		if type(msg) is not str:
			msg = str(msg)
		return Fore.GREEN + msg + Fore.RESET

	@staticmethod
	def yellow(msg):
		"""
		Colors the msg yellow. Casts object to string
		:param msg: str
		:return:
		"""
		if type(msg) is not str:
			msg = str(msg)
		return Fore.LIGHTYELLOW_EX + msg + Fore.RESET

	@staticmethod
	def red(msg):
		"""
		Colors the msg red. Casts object to string
		:param msg: str
		:return:
		"""
		if type(msg) is not str:
			msg = str(msg)
		return Fore.RED + msg + Fore.RESET

	@staticmethod
	def white(msg):
		"""
        Colors the msg white. Casts object to string
        :param msg: str
        :return:
        """
		if type(msg) is not str:
			msg = str(msg)
		return Fore.WHITE + msg + Fore.RESET

	@staticmethod
	def cyan(msg):
		"""
        Colors the msg cyan. Casts object to string
        :param msg: str
        :return:
        """
		if type(msg) is not str:
			msg = str(msg)
		return Fore.CYAN + msg + Fore.RESET

	@staticmethod
	def lightmagenta(msg):
		"""
        Colors the msg lightmagenta. Casts object to string
        :param msg: str
        :return:
        """
		if type(msg) is not str:
			msg = str(msg)
		return Fore.LIGHTMAGENTA_EX + msg + Fore.RESET



