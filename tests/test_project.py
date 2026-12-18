from models.user import User
from models.project import Project


def test_project_creation():
    """Test that a project is created with the correct details."""
    user = User("Rachel", "rachel@example.com")

    project = Project(
        "CLI Tool",
        "Project management application",
        "2027-01-30",
        user
    )

    assert project.title == "CLI Tool"
    assert project.description == "Project management application"
    assert project.due_date == "2027-01-30"
    assert project.owner == user