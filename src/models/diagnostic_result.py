class Result:
    def __init__(self, name, success, message, ip=None):
        self.name = name
        self.success = success
        self.message = message
        self.ip = ip