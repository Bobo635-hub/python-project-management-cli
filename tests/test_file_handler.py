import json

from utils.file_handler import initialize_database, DATABASE_FILE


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