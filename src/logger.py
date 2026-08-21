import json
from datetime import datetime

class Logger:
    def __init__(self, filename="diagnosis.jsonl"):
        self.filename = filename

    def log(self, result):
        data = {
            "time": datetime.now().astimezone().isoformat(),
            "type": result.type,
            "name": result.name,
            "success": result.success,
            "message": result.message,
            "details": result.details
        }
        with open(self.filename, "a") as f:
            json.dump(data, f)
            f.write("\n")