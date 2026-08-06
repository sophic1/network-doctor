class Result:
    def __init__(self, type, name, success, message, details=None):
        self.type = type
        self.name = name
        self.success = success
        self.message = message
        self.details = details