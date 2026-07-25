Website Connectivity Diagnostic

Goal: Determine why a user cannot access a particular website

#Inputs
- Website URL

#Checks
- Internet available?
- Is the website down for everyone?
- Does DNS resolve correctly?
- Can network reach the server?
- Can a TCP connection be established?
- Can an HTTPS connection be negotiated?
- Is the certificate valid?
- What HTTP status code is returned?
- Browser-specific issue?
- Security software/proxy/VPN blocking?

#Possible Diagnoses
- Internet connectivity issues
- Server-side outage. Wait for website recovery
- DNS failure
- TLS error
- Certificate errors e.g. expiration, hostname mismatch, untrusted user
- Firewall blocking
- Proxy Error