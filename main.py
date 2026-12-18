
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
        print(f"ID: {user.id} | Name: {user.name} | Email: {user.email}")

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