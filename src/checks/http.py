#HTTP Check
#Input: hostname
#Output: Result object

import http.client
from diagnostic_result import Result

class HTTPCheck:
    def run(self,hostname):
        conn = None
        try:
            conn = http.client.HTTPSConnection(hostname, port=443, timeout=3)
            conn.request("GET", "/", headers={"Host": hostname})
            response = conn.getresponse()

            return Result("HTTP", "HTTP check", True, "HTTP request successful", response.status)
        except http.client.NotConnected:
            return Result("HTTP", "HTTP check", False, "not connected")
        except http.client.InvalidURL:
            return Result("HTTP", "HTTP check", False, "invalid URL")
        except http.client.CannotSendRequest:
            return Result("HTTP", "HTTP check", False, "cannot send request")
        except TimeoutError:
            return Result("HTTP", "HTTP check", False, "timeout")
        finally:
            if conn is not None:
                conn.close()
            