from models.user import User


def test_user_creation():
    """Test that a user is created with the correct details."""
    user = User("Rachel", "rachel@example.com")

    assert user.name == "Rachel"
    assert user.email == "rachel@example.com"

def test_user_rejects_empty_name():
    """Test that a user cannot have an empty name."""
    import pytest

    with pytest.raises(ValueError):
        User("", "rachel@example.com")  

def test_user_rejects_empty_email():
    """Test that a user cannot have an empty email."""
    import pytest

    with pytest.raises(ValueError):
        User("Rachel", "")