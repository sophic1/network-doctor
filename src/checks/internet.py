# Internet Connectivity Check
#Input: None
#Output: Result object

import socket
from diagnostic_result import Result

class InternetCheck:
    def run(self):
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=3)
            return Result("Internet", "Internet check", True, "Connected to the Internet")
        except OSError:
            return Result("Internet", "Internet check", False, "Your device doesn't appear to be connected to the Internet")