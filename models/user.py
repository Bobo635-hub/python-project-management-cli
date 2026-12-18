from models.person import Person


class User(Person):
    """Represent a user who can manage multiple projects."""

    users = []

    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []
        User.users.append(self)

    def add_project(self, project):
        """Add a project to the user's project collection."""
        if project not in self.projects:
            self.projects.append(project)

    @classmethod
    def get_all_users(cls):
        """Return all registered users."""
        return cls.users

    def __str__(self):
        """Return a readable representation of the user."""
        return f"User: {self.name} ({self.email})"