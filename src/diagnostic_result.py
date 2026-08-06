class Result:
    def __init__(self, name, success, message, details=None):
        self.name = name
        self.success = success
        self.message = message
        self.details = details