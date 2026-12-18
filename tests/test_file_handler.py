
import json

from utils.file_handler import (
    initialize_database,
    save_data,
    load_data,
    serialize_data,
    deserialize_data
)


def test_initialize_database(tmp_path, monkeypatch):
    """Test that an empty database is created when needed."""
    test_file = tmp_path / "database.json"

    monkeypatch.setattr(
        "utils.file_handler.DATABASE_FILE",
        str(test_file)
    )

    initialize_database()

    assert test_file.exists()

    with open(test_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert data == {
        "users": [],
        "projects": [],
        "tasks": []
    }


def test_save_data(tmp_path, monkeypatch):
    """Test that application data is saved to the JSON file."""
    test_file = tmp_path / "database.json"

    monkeypatch.setattr(
        "utils.file_handler.DATABASE_FILE",
        str(test_file)
    )

    data = {
        "users": [{"id": 1, "name": "Alex"}],
        "projects": [],
        "tasks": []
    }

    save_data(data)

    with open(test_file, "r", encoding="utf-8") as file:
        saved_data = json.load(file)

    assert saved_data == data


def test_load_data(tmp_path, monkeypatch):
    """Test that application data is loaded from the JSON file."""
    test_file = tmp_path / "database.json"

    data = {
        "users": [{"id": 1, "name": "Alex"}],
        "projects": [],
        "tasks": []
    }

    with open(test_file, "w", encoding="utf-8") as file:
        json.dump(data, file)

    monkeypatch.setattr(
        "utils.file_handler.DATABASE_FILE",
        str(test_file)
    )

    loaded_data = load_data()

    assert loaded_data == data


def test_load_data_when_file_is_missing(tmp_path, monkeypatch):
    """Test that an empty structure is returned when the file is missing."""
    test_file = tmp_path / "missing.json"

    monkeypatch.setattr(
        "utils.file_handler.DATABASE_FILE",
        str(test_file)
    )

    data = load_data()

    assert data == {
        "users": [],
        "projects": [],
        "tasks": []
    }


def test_load_data_when_json_is_invalid(tmp_path, monkeypatch):
    """Test that an empty structure is returned for invalid JSON."""
    test_file = tmp_path / "invalid.json"

    with open(test_file, "w", encoding="utf-8") as file:
        file.write("invalid json content")

    monkeypatch.setattr(
        "utils.file_handler.DATABASE_FILE",
        str(test_file)
    )

    data = load_data()

    assert data == {
        "users": [],
        "projects": [],
        "tasks": []
    }


def test_serialize_data():
    """Test that application objects are converted into dictionaries."""
    from models.user import User
    from models.project import Project
    from models.task import Task

    User.users.clear()
    Project.projects.clear()
    Task.tasks.clear()

    User.next_id = 1
    Project.next_id = 1
    Task.next_id = 1

    user = User("Alex", "alex@example.com")

    project = Project(
        "CLI Tool",
        "Project management application",
        "2027-01-30",
        user
    )

    task = Task("Build CLI", user, project)

    data = serialize_data()

    assert len(data["users"]) == 1
    assert len(data["projects"]) == 1
    assert len(data["tasks"]) == 1

    assert data["users"][0]["name"] == "Alex"
    assert data["projects"][0]["title"] == "CLI Tool"
    assert data["tasks"][0]["title"] == "Build CLI"


def test_deserialize_data(tmp_path, monkeypatch):
    """Test that objects are rebuilt from the JSON database."""
    test_file = tmp_path / "database.json"

    data = {
        "users": [
            {
                "id": 1,
                "name": "Alex",
                "email": "alex@example.com"
            }
        ],
        "projects": [
            {
                "id": 1,
                "title": "CLI Tool",
                "description": "Project management application",
                "due_date": "2027-01-30",
                "owner_id": 1
            }
        ],
        "tasks": [
            {
                "id": 1,
                "title": "Build CLI",
                "status": "pending",
                "assigned_to_id": 1,
                "project_id": 1
            }
        ]
    }

    with open(test_file, "w", encoding="utf-8") as file:
        json.dump(data, file)

    monkeypatch.setattr(
        "utils.file_handler.DATABASE_FILE",
        str(test_file)
    )

    result = deserialize_data()

    assert len(result["users"]) == 1
    assert len(result["projects"]) == 1
    assert len(result["tasks"]) == 1

    user = result["users"][0]
    project = result["projects"][0]
    task = result["tasks"][0]

    assert user.name == "Alex"
    assert project.title == "CLI Tool"
    assert project.owner == user
    assert task.title == "Build CLI"
    assert task.assigned_to == user
    assert task.project == project
    assert task.status == "pending"
