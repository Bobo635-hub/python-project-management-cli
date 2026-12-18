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

def test_user_can_have_multiple_projects():
    """Test that a user can own multiple projects."""
    user = User("Alex", "alex@example.com")

    project1 = Project(
        "CLI Tool",
        "Project management application",
        "2027-01-30",
        user
    )

    project2 = Project(
        "Website",
        "Business website",
        "2027-02-15",
        user
    )

    assert project1 in user.projects
    assert project2 in user.projects
    assert len(user.projects) == 2

def test_project_rejects_empty_title():
    """Test that a project cannot have an empty title."""
    import pytest

    user = User("Alex", "alex@example.com")

    with pytest.raises(ValueError):
        Project("", "Project description", "2027-01-30", user)