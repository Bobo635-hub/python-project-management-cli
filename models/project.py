
class Project:
    """Represent a project owned by a user."""

    projects = []
    next_id = 1

    def __init__(self, title, description, due_date, owner):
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
        if not value or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    @property
    def description(self):
        """Return the project description."""
        return self._description

    @description.setter
    def description(self, value):
        """Set the project description after validation."""
        if not value or not value.strip():
            raise ValueError("Project description cannot be empty.")
        self._description = value.strip()

    def add_task(self, task):
        """Add a task to the project."""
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
    def get_all_projects(cls):
        """Return all registered projects."""
        return cls.projects

    def __str__(self):
        """Return a readable project description."""
        return f"{self.title} - {self.description}"
