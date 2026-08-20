import json
import os


class JSONStorage:
    def __init__(self, file_path):
        self.file_path = file_path

    def load(self):
        if not os.path.exists(self.file_path):
            return []

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def save(self, records):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        temp_path = self.file_path + ".tmp"

        with open(temp_path, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=4)

        os.replace(temp_path, self.file_path)
