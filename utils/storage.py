import json
import os
from models.user import User

DATA_FILE = "data/database.json"

def load_data():
    """Load users from JSON file."""
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            return [User.from_dict(user) for user in data]
    except (json.JSONDecodeError, IOError):
        return []

def save_data(users):
    try:
        with open(DATA_FILE, "w") as f:
            json.dump([u.to_dict() for u in users], f, indent=4)
    except IOError:
        print("Error saving data.")