
class Task:
    """Represent a task belonging to a project."""

    tasks = []
    next_id = 1

    def __init__(self, title, assigned_to, project, status="pending"):
        self.id = Task.next_id
        Task.next_id += 1

        self.title = title
        self.status = status
        self.assigned_to = assigned_to
        self.project = project

        Task.tasks.append(self)
        project.add_task(self)

    @property
    def title(self):
        """Return the task title."""
        return self._title

    @title.setter
    def title(self, value):
        """Set the task title after validation."""
        if not value or not value.strip():
            raise ValueError("Task title cannot be empty.")
        self._title = value.strip()

    @property
    def status(self):
        """Return the task status."""
        return self._status

    @status.setter
    def status(self, value):
        """Set the task status after validation."""
        allowed_statuses = ["pending", "in progress", "completed"]

        if value not in allowed_statuses:
            raise ValueError("Invalid task status.")

        self._status = value

    def mark_completed(self):
        """Mark the task as completed."""
        self.status = "completed"

    def to_dict(self):
        """Convert the task object into a dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to_id": self.assigned_to.id,
            "project_id": self.project.id
        }

    @classmethod
    def get_all_tasks(cls):
        """Return all registered tasks."""
        return cls.tasks

    def __str__(self):
        """Return a readable representation of the task."""
        return f"{self.title} - {self.status}"
