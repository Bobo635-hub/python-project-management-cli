
import json
import os

DATABASE_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "database.json"
)


def initialize_database():
    """Create the database file with an empty structure if it does not exist."""
    if not os.path.exists(DATABASE_FILE) or os.path.getsize(DATABASE_FILE) == 0:
        data = {
            "users": [],
            "projects": [],
            "tasks": []
        }

        with open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)


def save_data(data):
    """Save application data to the JSON database."""
    with open(DATABASE_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_data():
    """Load application data from the JSON database."""
    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }

    except json.JSONDecodeError:
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }

