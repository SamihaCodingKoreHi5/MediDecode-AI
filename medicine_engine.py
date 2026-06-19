import json


class MedicineEngine:

    def __init__(self, database_path):

        with open(database_path, "r", encoding="utf-8") as file:
            self.database = json.load(file)

    def search_medicine(self, medicine_name):

        medicine_name = medicine_name.lower().strip()

        if medicine_name not in self.database:
            return None

        return self.database[medicine_name]

    def calculate_safety_score(self, medicine):

        warning_count = len(medicine["warnings"])

        score = 10 - (warning_count * 0.5)

        return round(max(score, 5), 1)
