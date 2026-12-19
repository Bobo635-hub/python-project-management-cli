
import argparse

from rich.console import Console
from rich.table import Table

from models.user import User
from models.project import Project
from models.task import Task

from utils.file_handler import (
    initialize_database,
    serialize_data,
    save_data,
    deserialize_data
)


console = Console()


def save_application_data():
    """Save all application objects to the JSON database."""
    data = serialize_data()
    save_data(data)


def add_user(args):
    """Create and save a new user."""
    user = User(args.name, args.email)
    save_application_data()

    console.print(
        f"User '[bold green]{user.name}[/bold green]' "
        f"added successfully with ID {user.id}."
    )


def update_user(args):
    """Update an existing user's name or email."""
    users = User.get_all_users()

    user = next(
        (user for user in users if user.id == args.id),
        None
    )

    if user is None:
        console.print(
            f"[bold red]User with ID {args.id} not found.[/bold red]"
        )
        return

    if args.name is None and args.email is None:
        console.print("[yellow]Provide a new name or email.[/yellow]")
        return

    try:
        user.update_details(
            name=args.name,
            email=args.email
        )
    except ValueError as error:
        console.print(f"[bold red]{error}[/bold red]")
        return

    save_application_data()

    console.print(
        f"[bold green]User with ID {user.id} updated successfully.[/bold green]"
    )


def add_project(args):
    """Create and save a new project."""
    users = User.get_all_users()

    owner = next(
        (user for user in users if user.name == args.user),
        None
    )

    if owner is None:
        console.print(
            f"[bold red]User '{args.user}' not found.[/bold red]"
        )
        return

    try:
        project = Project(
            args.title,
            args.description,
            args.due_date,
            owner
        )
    except ValueError as error:
        console.print(f"[bold red]{error}[/bold red]")
        return

    save_application_data()

    console.print(
        f"Project '[bold green]{project.title}[/bold green]' "
        "added successfully."
    )


def update_project(args):
    """Update an existing project's details."""
    projects = Project.get_all_projects()

    project = next(
        (project for project in projects if project.id == args.id),
        None
    )

    if project is None:
        console.print(
            f"[bold red]Project with ID {args.id} not found.[/bold red]"
        )
        return

    if (
        args.title is None
        and args.description is None
        and args.due_date is None
    ):
        console.print(
            "[yellow]Provide a new title, description or due date.[/yellow]"
        )
        return

    try:
        if args.title is not None:
            project.title = args.title

        if args.description is not None:
            project.description = args.description

        if args.due_date is not None:
            project.due_date = args.due_date

    except ValueError as error:
        console.print(f"[bold red]{error}[/bold red]")
        return

    save_application_data()

    console.print(
        f"[bold green]Project with ID {project.id} updated successfully.[/bold green]"
    )


def add_task(args):
    """Create and save a new task."""
    projects = Project.get_all_projects()
    users = User.get_all_users()

    project = next(
        (project for project in projects if project.title == args.project),
        None
    )

    assigned_user = next(
        (user for user in users if user.name == args.assigned_to),
        None
    )

    if project is None:
        console.print(
            f"[bold red]Project '{args.project}' not found.[/bold red]"
        )
        return

    if assigned_user is None:
        console.print(
            f"[bold red]User '{args.assigned_to}' not found.[/bold red]"
        )
        return

    try:
        task = Task(args.title, assigned_user, project)
    except ValueError as error:
        console.print(f"[bold red]{error}[/bold red]")
        return

    save_application_data()

    console.print(
        f"Task '[bold green]{task.title}[/bold green]' "
        "added successfully."
    )


def update_task(args):
    """Update an existing task's title or status."""
    tasks = Task.get_all_tasks()

    task = next(
        (task for task in tasks if task.id == args.task_id),
        None
    )

    if task is None:
        console.print(
            f"[bold red]Task with ID {args.task_id} not found.[/bold red]"
        )
        return

    if args.title is None and args.status is None:
        console.print(
            "[yellow]Provide a new title or status.[/yellow]"
        )
        return

    try:
        if args.title is not None:
            task.title = args.title

        if args.status is not None:
            task.status = args.status

    except ValueError as error:
        console.print(f"[bold red]{error}[/bold red]")
        return

    save_application_data()

    console.print(
        f"[bold green]Task with ID {task.id} updated successfully.[/bold green]"
    )


def list_users(args):
    """Display all registered users in a Rich table."""
    users = User.get_all_users()

    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return

    table = Table(title="Registered Users", show_lines=True)

    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Name", style="green")
    table.add_column("Email", style="magenta")

    for user in users:
        table.add_row(
            str(user.id),
            user.name,
            user.email
        )

    console.print(table)


def list_projects(args):
    """Display all registered projects in a Rich table."""
    projects = Project.get_all_projects()

    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    table = Table(title="Registered Projects", show_lines=True)

    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Title", style="green")
    table.add_column("Owner", style="magenta")
    table.add_column("Due Date", style="yellow")

    for project in projects:
        table.add_row(
            str(project.id),
            project.title,
            project.owner.name,
            str(project.due_date)
        )

    console.print(table)


def list_tasks(args):
    """Display all registered tasks in a Rich table."""
    tasks = Task.get_all_tasks()

    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    table = Table(title="Registered Tasks", show_lines=True)

    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Title", style="green")
    table.add_column("Status", style="yellow")
    table.add_column("Project", style="blue")
    table.add_column("Assigned To", style="magenta")

    for task in tasks:
        table.add_row(
            str(task.id),
            task.title,
            task.status,
            task.project.title,
            task.assigned_to.name
        )

    console.print(table)


def complete_task(args):
    """Mark an existing task as completed."""
    tasks = Task.get_all_tasks()

    task = next(
        (task for task in tasks if task.id == args.task_id),
        None
    )

    if task is None:
        console.print(
            f"[bold red]Task with ID {args.task_id} not found.[/bold red]"
        )
        return

    task.mark_completed()
    save_application_data()

    console.print(
        f"Task '[bold green]{task.title}[/bold green]' "
        "marked as completed."
    )


def create_parser():
    """Create and configure the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add user command
    add_user_parser = subparsers.add_parser(
        "add-user",
        help="Add a new user"
    )
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)
    add_user_parser.set_defaults(func=add_user)

    # Update user command
    update_user_parser = subparsers.add_parser(
        "update-user",
        help="Update an existing user's details"
    )
    update_user_parser.add_argument("--id", type=int, required=True)
    update_user_parser.add_argument("--name")
    update_user_parser.add_argument("--email")
    update_user_parser.set_defaults(func=update_user)

    # Add project command
    add_project_parser = subparsers.add_parser(
        "add-project",
        help="Add a new project"
    )
    add_project_parser.add_argument("--user", required=True)
    add_project_parser.add_argument("--title", required=True)
    add_project_parser.add_argument("--description", required=True)
    add_project_parser.add_argument("--due-date", required=True)
    add_project_parser.set_defaults(func=add_project)

    # Update project command
    update_project_parser = subparsers.add_parser(
        "update-project",
        help="Update an existing project's details"
    )
    update_project_parser.add_argument("--id", type=int, required=True)
    update_project_parser.add_argument("--title")
    update_project_parser.add_argument("--description")
    update_project_parser.add_argument("--due-date")
    update_project_parser.set_defaults(func=update_project)

    # Add task command
    add_task_parser = subparsers.add_parser(
        "add-task",
        help="Add a new task"
    )
    add_task_parser.add_argument("--project", required=True)
    add_task_parser.add_argument("--title", required=True)
    add_task_parser.add_argument("--assigned-to", required=True)
    add_task_parser.set_defaults(func=add_task)

    # Update task command
    update_task_parser = subparsers.add_parser(
        "update-task",
        help="Update an existing task's details"
    )
    update_task_parser.add_argument("--task-id", type=int, required=True)
    update_task_parser.add_argument("--title")
    update_task_parser.add_argument(
        "--status",
        choices=["pending", "in progress", "completed"]
    )
    update_task_parser.set_defaults(func=update_task)

    # List users command
    list_users_parser = subparsers.add_parser(
        "list-users",
        help="Display all users"
    )
    list_users_parser.set_defaults(func=list_users)

    # List projects command
    list_projects_parser = subparsers.add_parser(
        "list-projects",
        help="Display all projects"
    )
    list_projects_parser.set_defaults(func=list_projects)

    # List tasks command
    list_tasks_parser = subparsers.add_parser(
        "list-tasks",
        help="Display all tasks"
    )
    list_tasks_parser.set_defaults(func=list_tasks)

    # Complete task command
    complete_task_parser = subparsers.add_parser(
        "complete-task",
        help="Mark a task as completed"
    )
    complete_task_parser.add_argument(
        "--task-id",
        type=int,
        required=True,
        help="ID of the task to complete"
    )
    complete_task_parser.set_defaults(func=complete_task)

    return parser


def main():
    """Load saved data and execute the requested CLI command."""
    initialize_database()
    deserialize_data()

    parser = create_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
