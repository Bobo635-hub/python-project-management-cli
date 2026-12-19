
from datetime import datetime


class Project:
    """Represent a project owned by a user."""

    projects = []
    next_id = 1

    def __init__(self, title, description, due_date, owner):
        """Initialize a project and connect it to its owner."""
        self.id = Project.next_id
        Project.next_id += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner = owner
        self.tasks = []

        Project.projects.append(self)
        owner.add_project(self)

    @property
    def title(self):
        """Return the project title."""
        return self._title

    @title.setter
    def title(self, value):
        """Set the project title after validation."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    @property
    def description(self):
        """Return the project description."""
        return self._description

    @description.setter
    def description(self, value):
        """Set the project description after validation."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Project description cannot be empty.")
        self._description = value.strip()

    @property
    def due_date(self):
        """Return the project due date."""
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        """Set the due date after validating its format and value."""
        if not isinstance(value, str):
            raise ValueError("Due date must be in YYYY-MM-DD format.")

        try:
            datetime.strptime(value, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Invalid due date. Use YYYY-MM-DD format.")

        self._due_date = value

    @property
    def owner(self):
        """Return the project owner."""
        return self._owner

    @owner.setter
    def owner(self, value):
        """Set the project owner after validation."""
        if value is None or not callable(getattr(value, "add_project", None)):
            raise ValueError("Project must have a valid owner.")
        self._owner = value

    def add_task(self, task):
        """Add a task to the project."""
        if task is None:
            raise ValueError("Task cannot be empty.")

        if task not in self.tasks:
            self.tasks.append(task)

    def to_dict(self):
        """Convert the project object into a dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner_id": self.owner.id
        }

    @classmethod
    def from_dict(cls, data, users):
        """Create a project object and reconnect it to its owner."""
        owner = next(
            (user for user in users if user.id == data["owner_id"]),
            None
        )

        if owner is None:
            raise ValueError("Project owner not found.")

        project = cls(
            data["title"],
            data["description"],
            data["due_date"],
            owner
        )

        project.id = data["id"]

        if project.id >= cls.next_id:
            cls.next_id = project.id + 1

        return project

    @classmethod
    def get_all_projects(cls):
        """Return all registered projects."""
        return cls.projects

    def __str__(self):
        """Return a readable project description."""
        return f"{self.title} - {self.description}"

    def __repr__(self):
        """Return an unambiguous representation of the project."""
        return (
            f"Project(id={self.id!r}, "
            f"title={self.title!r}, "
            f"description={self.description!r}, "
            f"due_date={self.due_date!r})"
        )
