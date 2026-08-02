#DNS resolution check
#Input: URL in the form of e.g. github.com
#Output: Result object + list of IP addresses

import socket
from models.diagnostic_result import Result

class DNSCheck:
    def run(self, url):
        try:
            host_info = socket.gethostbyname_ex(url)
            return Result("DNS check", True, "DNS resolution successful", host_info[2])

        except socket.gaierror:
            return Result("DNS check", False, "DNS could not resolve to the hostname " + url)


            

