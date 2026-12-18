
from main import create_parser, add_user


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
