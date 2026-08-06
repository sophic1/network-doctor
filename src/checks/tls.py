#TLS connection check
#Input: List of successful IP addresses from TCP check + hostname
#Output: Result object

import socket
import ssl
from diagnostic_result import Result

class TLSCheck:
    def run(self, ip_addresses, hostname):
        context = ssl.create_default_context()
        success_ip = []
        for ip in ip_addresses:
            try:
                sock = socket.create_connection((ip, 443), timeout=3)
                ssl_sock = context.wrap_socket(sock, do_handshake_on_connect=True, server_hostname=hostname)

                success_ip.append(ip)
                ssl_sock.close()
            except ssl.SSLError:
                pass

        if not success_ip:
            return Result("TLS", "TLS check", False, "A secure connection couldn't be established with your website")
        else:
            return Result("TLS", "TLS check", True, "Secure connection established", success_ip)


