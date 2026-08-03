#TCP connection check
#Input: list of IP addresses from DNSCheck, target TCP port
#Output: Result object

import socket
from models.diagnostic_result import Result

class TCPCheck:
    def run(self, ip_addresses):
        failed_count = 0
        success_ip = []
        for ip in ip_addresses:
            try:
                sock = socket.create_connection((ip, 443), timeout=3)
                success_ip.append(ip)

                sock.shutdown(socket.SHUT_RDWR)
                sock.close()

            except OSError:
                failed_count += 1

        if failed_count == len(ip_addresses):
            return Result("TCP check", False, "Failed to establish TCP connection on port 443")
        else:
            return Result("TCP check", True, "TCP connection successful on port 443", success_ip)
