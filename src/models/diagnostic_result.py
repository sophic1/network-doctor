class Result:
    def __init__(self, name, success, message, ip_address=None):
        self.name = name
        self.success = success
        self.message = message
        self.ip = ip_address