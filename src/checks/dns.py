#DNS resolution check
#Input: URL in the form of e.g. github.com
#Output: Result object + list of IP addresses

import socket
from diagnostic_result import Result

class DNSCheck:
    def run(self, url):
        try:
            host_info = socket.gethostbyname_ex(url)
            return Result("DNS", "DNS check", True, "Website Address Found", host_info[2])

        except socket.gaierror:
            return Result("DNS", "DNS check", False, "The website name couldn't be found. Check the spelling or try another DNS server")


            

