#TCP connection check
#Input: list of IP addresses from DNSCheck, target TCP port
#Output: Result object

import socket
from diagnostic_result import Result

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
            return Result("TCP", "TCP check", False, "The website exists but your computer couldn't reach its server")
        else:
            return Result("TCP", "TCP check", True, "Connected to the website", success_ip)

