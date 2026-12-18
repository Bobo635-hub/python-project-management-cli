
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


def serialize_data():
    """Convert all registered objects into dictionaries for JSON storage."""
    from models.user import User
    from models.project import Project
    from models.task import Task

    return {
        "users": [user.to_dict() for user in User.get_all_users()],
        "projects": [project.to_dict() for project in Project.get_all_projects()],
        "tasks": [task.to_dict() for task in Task.get_all_tasks()]
    }


def deserialize_data():
    """Rebuild all application objects from the JSON database."""
    from models.user import User
    from models.project import Project
    from models.task import Task

    data = load_data()

    # Clear existing collections to prevent duplicate objects.
    User.users.clear()
    Project.projects.clear()
    Task.tasks.clear()

    # Reset ID counters before rebuilding objects.
    User.next_id = 1
    Project.next_id = 1
    Task.next_id = 1

    # Rebuild users first.
    users = [
        User.from_dict(user_data)
        for user_data in data.get("users", [])
    ]

    # Rebuild projects and reconnect their owners.
    projects = [
        Project.from_dict(project_data, users)
        for project_data in data.get("projects", [])
    ]

    # Rebuild tasks and reconnect users and projects.
    tasks = [
        Task.from_dict(task_data, users, projects)
        for task_data in data.get("tasks", [])
    ]

    return {
        "users": users,
        "projects": projects,
        "tasks": tasks
    }
