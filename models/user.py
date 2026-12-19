
from models.person import Person


class User(Person):
    """Represent a user who can manage multiple projects."""

    users = []
    next_id = 1

    def __init__(self, name, email):
        """Initialize a user with a name, email, and unique ID."""
        super().__init__(name, email)
        self.id = User.next_id
        User.next_id += 1
        self.projects = []
        User.users.append(self)

    def add_project(self, project):
        """Add a project to the user's project collection."""
        if project is None:
            raise ValueError("Project cannot be empty.")

        if project not in self.projects:
            self.projects.append(project)

    def update_details(self, name=None, email=None):
        """Update the user's name or email address."""
        if name is not None:
            self.name = name

        if email is not None:
            self.email = email

    def to_dict(self):
        """Convert the user object into a dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    @classmethod
    def from_dict(cls, data):
        """Create a user object from a dictionary."""
        user = cls(data["name"], data["email"])
        user.id = data["id"]

        if user.id >= cls.next_id:
            cls.next_id = user.id + 1

        return user

    @classmethod
    def get_all_users(cls):
        """Return all registered users."""
        return cls.users

    def __str__(self):
        """Return a readable representation of the user."""
        return f"User: {self.name} ({self.email})"

    def __repr__(self):
        """Return an unambiguous representation of the user."""
        return (
            f"User(id={self.id!r}, "
            f"name={self.name!r}, email={self.email!r})"
        )
