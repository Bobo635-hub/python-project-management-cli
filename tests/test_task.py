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