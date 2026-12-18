
from main import create_parser


def test_parser_has_all_commands():
    """Test that all CLI commands are registered."""
    parser = create_parser()

    args = parser.parse_args(["list-users"])

    assert args.command == "list-users"

