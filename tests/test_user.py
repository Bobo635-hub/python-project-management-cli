from models.user import User


def test_user_creation():
    """Test that a user is created with the correct details."""
    user = User("Rachel", "rachel@example.com")

    assert user.name == "Rachel"
    assert user.email == "rachel@example.com"