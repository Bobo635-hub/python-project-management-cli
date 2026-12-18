from main import add_task

from main import create_parser, add_user, add_project


def test_parser_has_all_commands():
    """Test that the CLI recognises registered commands."""
    parser = create_parser()

    args = parser.parse_args(["list-users"])

    assert args.command == "list-users"


def test_add_user(capsys, monkeypatch):
    """Test that a user is created and a success message is displayed."""
    from models.user import User

    User.users.clear()
    User.next_id = 1

    saved_data = {}

    def mock_save_application_data():
        saved_data["called"] = True

    monkeypatch.setattr(
        "main.save_application_data",
        mock_save_application_data
    )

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
    assert "Rachel" in captured.out
    assert "added successfully" in captured.out


def test_add_project(capsys, monkeypatch):
    """Test that a project is created and saved successfully."""
    from models.user import User
    from models.project import Project

    User.users.clear()
    Project.projects.clear()

    User.next_id = 1
    Project.next_id = 1

    user = User("Rachel", "rachel@example.com")

    saved_data = {}

    def mock_save_application_data():
        saved_data["called"] = True

    monkeypatch.setattr(
        "main.save_application_data",
        mock_save_application_data
    )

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
    """Test that a task is created, assigned, and saved successfully."""
    from models.user import User
    from models.project import Project
    from models.task import Task

    User.users.clear()
    Project.projects.clear()
    Task.tasks.clear()

    User.next_id = 1
    Project.next_id = 1
    Task.next_id = 1

    user = User("Rachel", "rachel@example.com")
    project = Project(
        "Portfolio Website",
        "Build a personal portfolio website",
        "2027-02-15",
        user
    )

    saved_data = {}

    def mock_save_application_data():
        saved_data["called"] = True

    monkeypatch.setattr(
        "main.save_application_data",
        mock_save_application_data
    )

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
