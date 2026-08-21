#Input: hostname
#Output: a list of Result Object

from checks.dns import DNSCheck
from checks.http import HTTPCheck
from checks.internet import InternetCheck
from checks.tcp import TCPCheck
from checks.tls import TLSCheck
from logger import Logger

def diagnose_website_connectivity(hostname):
    """
    Run website connectivity check.
    Stops as soon as a required check fails and returns all completed results.
    """

    results = []
    logger = Logger()

    internet_result = InternetCheck().run()
    results.append(internet_result)
    logger.log(internet_result)

    if not internet_result.success:
        return results
    
    dns_result = DNSCheck().run(hostname)
    results.append(dns_result)
    logger.log(dns_result)

    if not dns_result.success:
        return results
    
    tcp_result = TCPCheck().run(dns_result.details)
    results.append(tcp_result)
    logger.log(tcp_result)

    if not tcp_result.success:
        return results
    
    tls_result = TLSCheck().run(tcp_result.details, hostname)
    results.append(tls_result)
    logger.log(tls_result)

    if not tls_result.success:
        return results
    
    http_result = HTTPCheck().run(hostname)
    results.append(http_result)
    logger.log(http_result)
    
    return results

