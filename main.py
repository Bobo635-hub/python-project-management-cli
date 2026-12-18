
import argparse

from models.user import User
from models.project import Project
from models.task import Task

from utils.file_handler import (
    initialize_database,
    serialize_data,
    save_data,
    deserialize_data
)


def save_application_data():
    """Save all application objects to the JSON database."""
    data = serialize_data()
    save_data(data)


def add_user(args):
    """Create and save a new user."""
    user = User(args.name, args.email)
    save_application_data()
    print(f"User '{user.name}' added successfully with ID {user.id}.")


def add_project(args):
    """Create and save a new project."""
    users = User.get_all_users()

    owner = next(
        (user for user in users if user.name == args.user),
        None
    )

    if owner is None:
        print(f"User '{args.user}' not found.")
        return

    project = Project(
        args.title,
        args.description,
        args.due_date,
        owner
    )

    save_application_data()
    print(f"Project '{project.title}' added successfully.")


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
        print(f"Project '{args.project}' not found.")
        return

    if assigned_user is None:
        print(f"User '{args.assigned_to}' not found.")
        return

    task = Task(args.title, assigned_user, project)

    save_application_data()
    print(f"Task '{task.title}' added successfully.")


def list_users(args):
    """Display all registered users."""
    users = User.get_all_users()

    if not users:
        print("No users found.")
        return

    for user in users:
        print(
            f"ID: {user.id} | "
            f"Name: {user.name} | "
            f"Email: {user.email}"
        )


def list_projects(args):
    """Display all registered projects."""
    projects = Project.get_all_projects()

    if not projects:
        print("No projects found.")
        return

    for project in projects:
        print(
            f"ID: {project.id} | "
            f"Title: {project.title} | "
            f"Owner: {project.owner.name} | "
            f"Due date: {project.due_date}"
        )


def list_tasks(args):
    """Display all registered tasks."""
    tasks = Task.get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        print(
            f"ID: {task.id} | "
            f"Title: {task.title} | "
            f"Status: {task.status} | "
            f"Project: {task.project.title} | "
            f"Assigned to: {task.assigned_to.name}"
        )


def complete_task(args):
    """Mark an existing task as completed."""
    tasks = Task.get_all_tasks()

    task = next(
        (task for task in tasks if task.id == args.task_id),
        None
    )

    if task is None:
        print(f"Task with ID {args.task_id} not found.")
        return

    task.mark_completed()
    save_application_data()

    print(f"Task '{task.title}' marked as completed.")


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

    # Add task command
    add_task_parser = subparsers.add_parser(
        "add-task",
        help="Add a new task"
    )
    add_task_parser.add_argument("--project", required=True)
    add_task_parser.add_argument("--title", required=True)
    add_task_parser.add_argument("--assigned-to", required=True)
    add_task_parser.set_defaults(func=add_task)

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
