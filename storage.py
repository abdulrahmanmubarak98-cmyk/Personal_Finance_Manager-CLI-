import json


def save_data(incomes, expenses):
    data = {"incomes": incomes, "expenses": expenses}
    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)


def load_data():
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
            return data["incomes"], data["expenses"]
    except (FileNotFoundError, json.JSONDecodeError):
        return [], []
