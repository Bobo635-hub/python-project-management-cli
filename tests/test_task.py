from models.user import User
from models.project import Project
from models.task import Task


def test_task_creation():
    """Test that a task is created with the correct details."""
    user = User("Rachel", "rachel@example.com")

    project = Project(
        "CLI Tool",
        "Project management application",
        "2027-01-30",
        user
    )

    task = Task("Implement CLI", user, project)

    assert task.title == "Implement CLI"
    assert task.status == "pending"
    assert task.assigned_to == user
    assert task.project == project

def test_project_can_have_multiple_tasks():
    """Test that a project can contain multiple tasks."""
    user = User("Alex", "alex@example.com")

    project = Project(
        "CLI Tool",
        "Project management application",
        "2027-01-30",
        user
    )

    task1 = Task("Create models", user, project)
    task2 = Task("Build CLI", user, project)

    assert task1 in project.tasks
    assert task2 in project.tasks
    assert len(project.tasks) == 2

def test_mark_task_as_completed():
    """Test that a task can be marked as completed."""
    user = User("Alex", "alex@example.com")

    project = Project(
        "CLI Tool",
        "Project management application",
        "2027-01-30",
        user
    )

    task = Task("Build CLI", user, project)

    task.mark_completed()

    assert task.status == "completed"

def test_task_rejects_empty_title():
    """Test that a task cannot have an empty title."""
    import pytest

    user = User("Alex", "alex@example.com")

    project = Project(
        "CLI Tool",
        "Project management application",
        "2027-01-30",
        user
    )

    with pytest.raises(ValueError):
        Task("", user, project)

def test_task_rejects_invalid_status():
    """Test that a task rejects an invalid status."""
    import pytest

    user = User("Alex", "alex@example.com")

    project = Project(
        "CLI Tool",
        "Project management application",
        "2027-01-30",
        user
    )

    with pytest.raises(ValueError):
        Task("Build CLI", user, project, status="invalid")