
from main import (
    create_parser,
    add_user,
    update_user,
    add_project,
    update_project,
    add_task,
    update_task
)


def reset_models():
    """Reset model collections and ID counters before each test."""
    from models.user import User
    from models.project import Project
    from models.task import Task

    User.users.clear()
    Project.projects.clear()
    Task.tasks.clear()

    User.next_id = 1
    Project.next_id = 1
    Task.next_id = 1


def mock_save(monkeypatch):
    """Mock the database save function."""
    saved_data = {"called": False}

    def save():
        saved_data["called"] = True

    monkeypatch.setattr("main.save_application_data", save)

    return saved_data


def test_parser_has_all_commands():
    """Test that the CLI recognises registered commands."""
    parser = create_parser()

    args = parser.parse_args(["list-users"])

    assert args.command == "list-users"


def test_add_user(capsys, monkeypatch):
    """Test that a user is created successfully."""
    from models.user import User

    reset_models()
    saved_data = mock_save(monkeypatch)

    parser = create_parser()

    args = parser.parse_args([
        "add-user",
        "--name", "Rachel",
        "--email", "rachel@example.com"
    ])

    add_user(args)

    captured = capsys.readouterr()

    assert len(User.users) == 1
    assert User.users[0].name == "Rachel"
    assert User.users[0].email == "rachel@example.com"
    assert saved_data["called"] is True
    assert "added successfully" in captured.out


def test_add_project(capsys, monkeypatch):
    """Test that a project is created successfully."""
    from models.user import User
    from models.project import Project

    reset_models()

    user = User("Rachel", "rachel@example.com")
    saved_data = mock_save(monkeypatch)

    parser = create_parser()

    args = parser.parse_args([
        "add-project",
        "--user", "Rachel",
        "--title", "Portfolio Website",
        "--description", "Build a personal portfolio website",
        "--due-date", "2027-02-15"
    ])

    add_project(args)

    captured = capsys.readouterr()

    assert len(Project.projects) == 1
    assert Project.projects[0].title == "Portfolio Website"
    assert Project.projects[0].owner == user
    assert Project.projects[0] in user.projects
    assert saved_data["called"] is True
    assert "added successfully" in captured.out


def test_add_task(capsys, monkeypatch):
    """Test that a task is created successfully."""
    from models.user import User
    from models.project import Project
    from models.task import Task

    reset_models()

    user = User("Rachel", "rachel@example.com")

    project = Project(
        "Portfolio Website",
        "Build a personal portfolio website",
        "2027-02-15",
        user
    )

    saved_data = mock_save(monkeypatch)

    parser = create_parser()

    args = parser.parse_args([
        "add-task",
        "--project", "Portfolio Website",
        "--title", "Design homepage",
        "--assigned-to", "Rachel"
    ])

    add_task(args)

    captured = capsys.readouterr()

    assert len(Task.tasks) == 1
    assert Task.tasks[0].title == "Design homepage"
    assert Task.tasks[0].project == project
    assert Task.tasks[0].assigned_to == user
    assert saved_data["called"] is True
    assert "added successfully" in captured.out


def test_update_user(capsys, monkeypatch):
    """Test that an existing user's details are updated."""
    from models.user import User

    reset_models()

    user = User("Rachel", "rachel@example.com")
    saved_data = mock_save(monkeypatch)

    parser = create_parser()

    args = parser.parse_args([
        "update-user",
        "--id", "1",
        "--name", "Rachel Wanjohi"
    ])

    update_user(args)

    captured = capsys.readouterr()

    assert user.name == "Rachel Wanjohi"
    assert saved_data["called"] is True
    assert "updated successfully" in captured.out


def test_update_project(capsys, monkeypatch):
    """Test that an existing project's details are updated."""
    from models.user import User
    from models.project import Project

    reset_models()

    user = User("Rachel", "rachel@example.com")

    project = Project(
        "Old Project",
        "Project description",
        "2027-02-15",
        user
    )

    saved_data = mock_save(monkeypatch)

    parser = create_parser()

    args = parser.parse_args([
        "update-project",
        "--id", "1",
        "--title", "New Project"
    ])

    update_project(args)

    captured = capsys.readouterr()

    assert project.title == "New Project"
    assert saved_data["called"] is True
    assert "updated successfully" in captured.out


def test_update_task(capsys, monkeypatch):
    """Test that an existing task's details are updated."""
    from models.user import User
    from models.project import Project
    from models.task import Task

    reset_models()

    user = User("Rachel", "rachel@example.com")

    project = Project(
        "Portfolio Website",
        "Build a portfolio website",
        "2027-02-15",
        user
    )

    task = Task("Old task", user, project)

    saved_data = mock_save(monkeypatch)

    parser = create_parser()

    args = parser.parse_args([
        "update-task",
        "--task-id", "1",
        "--status", "in progress"
    ])

    update_task(args)

    captured = capsys.readouterr()

    assert task.status == "in progress"
    assert saved_data["called"] is True
    assert "updated successfully" in captured.out


def test_update_user_rejects_missing_id(capsys, monkeypatch):
    """Test that updating a nonexistent user is rejected."""
    reset_models()
    mock_save(monkeypatch)

    parser = create_parser()

    args = parser.parse_args([
        "update-user",
        "--id", "99",
        "--name", "New Name"
    ])

    update_user(args)

    captured = capsys.readouterr()

    assert "not found" in captured.out


def test_update_project_rejects_invalid_due_date(capsys, monkeypatch):
    """Test that an invalid project due date is rejected."""
    from models.user import User
    from models.project import Project

    reset_models()

    user = User("Rachel", "rachel@example.com")

    project = Project(
        "Portfolio Website",
        "Build a portfolio website",
        "2027-02-15",
        user
    )

    saved_data = mock_save(monkeypatch)

    parser = create_parser()

    args = parser.parse_args([
        "update-project",
        "--id", "1",
        "--due-date", "not-a-date"
    ])

    update_project(args)

    captured = capsys.readouterr()

    assert project.due_date == "2027-02-15"
    assert saved_data["called"] is False
    assert "Invalid due date" in captured.out


def test_update_task_rejects_invalid_status():
    """Test that argparse rejects an invalid task status."""
    import pytest
    from models.user import User
    from models.project import Project
    from models.task import Task

    reset_models()

    user = User("Rachel", "rachel@example.com")

    project = Project(
        "Portfolio Website",
        "Build a portfolio website",
        "2027-02-15",
        user
    )

    task = Task("Design homepage", user, project)

    parser = create_parser()

    with pytest.raises(SystemExit):
        parser.parse_args([
            "update-task",
            "--task-id", "1",
            "--status", "invalid"
        ])

    assert task.status == "pending"
