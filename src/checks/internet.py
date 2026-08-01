# Internet Connectivity Check
#Input: None
#Output: Result object

import socket
from models.diagnostic_result import Result

class InternetCheck:
    def run(self):
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=3)
            return Result("Internet check", True, "Internet connection available")
        except OSError:
            return Result("Internet check", False, "Unable to reach public Internet")